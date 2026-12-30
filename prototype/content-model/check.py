# SPDX-FileCopyrightText: 2026 Mythotheca contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Checks the acceptance criteria of R-003 on both systems, with the same code.

    python3 data.py && python3 check.py          one line per criterion and system
    python3 check.py --show                      also prints the pages
"""
import copy
import json
import pathlib
import re
import sys

import model
from model import (Library, apply, clashes, digest, export, find, load, needed, occurrence,
                   problems, read, resolve, walk)

HERE = pathlib.Path(__file__).parent
DATA = {p.stem: json.loads(p.read_text()) for p in sorted((HERE / 'data').glob('*.json'))}

# What differs between the two runs: the files, and one field to change of each record.
RUNS = {
    'SRD 5.1': {'system': 'system-5e', 'beasts': 'beasts-5e', 'mill': 'mill-5e',
                'check': (['dc'], 15), 'bite': (['attacks', 'bite', 'to_hit'], 17), 'health': 'hit_points', 'rolled': {}},
    'Basic Roleplaying': {'system': 'system-brp', 'beasts': 'beasts-brp', 'mill': 'mill-brp',
                          'check': (['difficulty'], 'Easy'), 'bite': (['weapons', 'bite', 'chance'], 45), 'health': 'hit_points_now',
                          'rolled': {'hit_points_now': 10, 'power_points_now': 11}},
}


def pin(content, number=1):
    return {'content': content['id'], 'version': number, 'digest': digest(content['versions'][number - 1])}


def by(change, number):
    return {'id': f'change-{number}', 'who': 'game master', 'when': '2026-12-30T20:00:00Z', **change}


def run(name, use):
    results = {}
    mill, beasts, system = DATA[use['mill']], DATA[use['beasts']], DATA[use['system']]
    library = Library(DATA.values())
    v1, v2 = mill['versions']
    changes = [by(c, n) for n, c in enumerate([
        {'do': 'replace', 'target': 'secret', 'text': 'Odo is innocent. His sister let the wolves in.'},
        {'do': 'set', 'target': 'tracks', 'path': use['check'][0], 'value': use['check'][1]},
        {'do': 'add', 'into': 'mill', 'part': {'id': 'own-1', 'kind': 'text', 'audience': 'gm', 'text': 'Mara owes Odo money.'}},
        {'do': 'hide', 'target': 'opening'},
        {'do': 'move', 'target': 'fight', 'into': 'mill'}])]
    campaign = {'id': 'campaign', 'title': 'Our table', 'instances': [
        {'uses': pin(mill), 'changes': changes},
        {'uses': pin(beasts), 'changes': [by({'do': 'set', 'target': 'wolf', 'path': use['bite'][0], 'value': use['bite'][1]}, 9)]}]}
    before = json.dumps([DATA, campaign], sort_keys=True)
    wolf = find(v1, 'wolves')['target']

    # AC-1: both versions open, and a version edited after publishing is caught.
    edited = Library(DATA.values())
    find(edited.contents[mill['id']]['versions'][0], 'opening')['text'] = 'changed'
    try:
        edited.version(pin(mill))
        caught = False
    except ValueError:
        caught = True
    results['AC-1'] = caught and library.version(pin(mill, 1)) == v1 and library.version(pin(mill, 2)) == v2

    ids1, ids2 = ([p['id'] for p, _ in walk(v['parts'])] for v in (v1, v2))
    results['AC-2'] = set(ids1) <= set(ids2) and len(ids2) == len(set(ids2))

    # AC-3: only the conversion derives from another content.
    if v1['derives_from']:
        origin = v1['derives_from'][0]
        source = library.version(origin)
        results['AC-3'] = origin['how'] == 'conversion' and bool(source['rights']['credits']) and all(
            find(source, p['from']['part']) for p, _ in walk(v1['parts']) if 'from' in p)
    else:
        results['AC-3'] = None

    seen = apply(library.version(campaign['instances'][0]['uses']), changes)
    results['AC-4'] = (find(seen, 'secret')['text'].startswith('Odo is innocent') and find(seen, 'opening') is None
                       and find(seen, 'after') is None and find(seen, 'own-1') is not None)
    taken = apply(library.version(pin(mill, 2)), changes)
    results['AC-4'] &= find(taken, 'secret')['text'].startswith('Odo is innocent') and find(taken, 'own-1') is not None

    # AC-5: the two edits that clash are listed, each with both sides.
    found = clashes(v1, v2, changes)
    results['AC-5'] = [c['change']['target'] for c in found] == ['secret', 'tracks'] and all(
        c['theirs'] is not None and c['theirs'] != c['change'].get('text', c['change'].get('value')) for c in found)
    gone = copy.deepcopy(v2)
    model.siblings(gone, 'secret').remove(find(gone, 'secret'))
    results['AC-5'] &= clashes(v1, gone, changes)[0]['theirs'] is None

    undone = list(changes)
    while undone:
        undone.pop()
        apply(v1, undone)
    results['AC-6'] = digest(apply(v1, undone)) == campaign['instances'][0]['uses']['digest'] and digest(seen) != digest(v1)

    # AC-7 and AC-8: three wolves, one of them hurt.
    pack = [occurrence(library, campaign, wolf, f'wolf {n}', use['rolled']) for n in (1, 2, 3)]
    full = pack[0]['current'][use['health']]
    pack[0]['current'][use['health']] -= 4
    session = {'occurrences': pack, 'turns': ['wolf 1', 'Mara', 'wolf 2', 'wolf 3'], 'revealed': ['tracks']}
    results['AC-7'] = json.dumps([DATA, campaign], sort_keys=True) == before
    results['AC-8'] = [w['current'][use['health']] for w in pack] == [full - 4, full, full]

    # AC-9: no word of a schema, beyond plain ones, is in the code of the model.
    words = set()

    def collect(fields):
        for key, field in fields.items():
            words.add(key)
            collect(field.get('fields', {}))
    for part, _ in walk(system['versions'][0]['parts']):
        collect(part['schema'])
    code = set(re.findall(r'[a-z_]+', (HERE / 'model.py').read_text().lower()))
    results['AC-9'] = not (words & code) - {'name', 'type', 'size', 'str', 'int', 'dice', 'notes'}

    # AC-10: without the system, the text is shown and the data survives.
    bare = Library(c for c in DATA.values() if c['id'] != system['id'])
    page = read(bare, beasts['versions'][0])
    again, _, _ = load(export(bare, campaign, session))
    results['AC-10'] = model.said(find(beasts['versions'][0], 'wolf')) in page and (
        find(again.version(pin(beasts)), 'wolf')['data'] == find(beasts['versions'][0], 'wolf')['data'])

    # AC-11: the published data is clean, and a wrong value is named and still kept.
    clean = [w for c in (mill, beasts) for v in c['versions'] for p, _ in walk(v['parts']) if p['kind'] == 'record'
             for w in problems(library.schema(p), p['data'])]
    wrong = apply(beasts['versions'][0], [{'do': 'set', 'target': 'wolf', 'path': use['bite'][0], 'value': 'many'}])
    record = find(wrong, 'wolf')
    warned = problems(library.schema(record), record['data'])
    results['AC-11'] = clean == [] and warned == ['.'.join(use['bite'][0]) + ': not a number']

    # A changed field shows in the text too, with and without the schema.
    results['field in text'] = all(str(use['bite'][1]) in read(lib, resolve(lib, campaign, wolf)).split('\n')[1] for lib in (library, bare))

    alone = Library([mill, system])
    page = read(alone, v1)
    results['AC-12'] = '[Wolf] (missing' in page and 'Three wolves attack' in page

    rights = find(v1, 'tracks')['rights']
    page = read(library, v1)
    results['AC-13'] = rights['licence'] != v1['rights']['licence'] and all(c in page for c in rights['credits'])

    # AC-14: the export opens in an empty library and reads the same.
    text = export(library, campaign, session)
    there, campaign2, session2 = load(text)

    def table(where, game):
        shown = resolve(where, game, pin(mill))
        beast = resolve(where, game, wolf)
        return read(where, shown, resolver=lambda r: resolve(where, game, r)) + read(where, beast)
    results['AC-14'] = (campaign2, session2) == (campaign, session) and table(there, campaign2) == table(library, campaign) and (
        str(use['bite'][1]) in table(there, campaign2)) and len(needed(there, {'instances': campaign['instances'][:1]})) == 3

    # AC-15, in the page only: nothing for the game master, except what was revealed.
    page = read(library, v1, player=True, revealed=session['revealed'])
    results['AC-15 (page)'] = 'wheel turns' in page and 'Odo' not in page and 'Wolf' not in page and 'Tracks in the mud' in page and (
        '[Wolf]' in read(library, v1, player=True, revealed=['wolves']) and 'Three wolves' not in read(library, v1, player=True, revealed=['wolves']))

    if '--show' in sys.argv:
        print(f'\n===== {name}: the chapter, as published\n{read(library, v1)}')
        print(f"\n===== {name}: the monster\n{read(library, beasts['versions'][0])}")
        print(f'\n===== {name}: the clashes with version 2')
        for clash in found:
            print(f"{clash['change']['target']}: before {clash['before']!r}, theirs {clash['theirs']!r}, "
                  f"ours {clash['change'].get('text', clash['change'].get('value'))!r}")
        print(f'\n===== {name}: the session\n' + '\n'.join(f"{w['name']}: {w['current']}" for w in pack))
    return results


def main():
    table = {name: run(name, use) for name, use in RUNS.items()}
    print()
    for criterion in next(iter(table.values())):
        cells = [{True: 'pass', False: 'FAIL', None: 'n/a'}[r[criterion]] for r in table.values()]
        print(f'{criterion:14}' + ''.join(f'{n}: {c:6}' for n, c in zip(table, cells)))
    return any(False in r.values() for r in table.values())


if __name__ == '__main__':
    sys.exit(main())
