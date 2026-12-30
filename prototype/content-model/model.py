# SPDX-FileCopyrightText: 2026 Mythotheca contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""The candidate content model of R-003 as plain functions, to be thrown away.

It holds the rules of docs/specs/content-model.md and nothing of any rules
system: what a field is called or means comes from the schema of a record.
"""
import copy
import hashlib
import json
import re


def digest(version):
    """The digest of a published version: SHA-256 of its canonical JSON."""
    raw = json.dumps(version, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(raw.encode()).hexdigest()


def walk(parts, parent=None):
    """Every part of a tree, in order, with the part that contains it."""
    for part in parts:
        yield part, parent
        yield from walk(part.get('parts', []), part)


def find(version, part_id):
    return next((p for p, _ in walk(version['parts']) if p['id'] == part_id), None)


class Library:
    """The contents an instance holds, by identifier and version."""

    def __init__(self, contents=()):
        self.contents = {c['id']: copy.deepcopy(c) for c in contents}

    def version(self, ref):
        """The version a reference names, or None. A digest that differs is an error."""
        content = self.contents.get(ref['content'])
        found = next((v for v in content['versions'] if v['number'] == ref['version']), None) if content else None
        if found and ref.get('digest', digest(found)) != digest(found):
            raise ValueError(f"version {ref['version']} of {ref['content']} is not the one published")
        return found

    def schema(self, record):
        version = self.version(record['schema'])
        part = find(version, record['schema']['part']) if version else None
        return part['schema'] if part else None


# --- Records: read through their schema ---------------------------------------

def problems(schema, data, path=''):
    """Warnings, each naming a field. They never stop a save."""
    found = []
    for name, field in schema.items():
        here = f'{path}{name}'
        if name not in data:
            if field.get('required'):
                found.append(f'{here}: missing')
            continue
        value, kind = data[name], field['type']
        if kind == 'number' and (isinstance(value, bool) or not isinstance(value, (int, float))):
            found.append(f'{here}: not a number')
        elif kind == 'text' and not isinstance(value, str):
            found.append(f'{here}: not a text')
        elif kind == 'group':
            found += problems(field['fields'], value, here + '.') if isinstance(value, dict) else [f'{here}: not a group']
        elif kind == 'list':
            for item in value if isinstance(value, list) else []:
                found += problems(field['fields'], item, f"{here}.{item.get('id', '?')}.")
            if not isinstance(value, list):
                found.append(f'{here}: not a list')
    return found + [f'{path}{name}: unknown' for name in data if name not in schema and name != 'id']


def lines(schema, data, indent=''):
    """A sheet: the label and the value of each field, by the schema alone."""
    for name, field in schema.items():
        if name not in data:
            continue
        if field['type'] == 'group':
            yield f"{indent}{field['label']}: " + ', '.join(s.strip() for s in lines(field['fields'], data[name]))
        elif field['type'] == 'list':
            yield f"{indent}{field['label']}:"
            for item in data[name]:
                yield f'{indent}  ' + '; '.join(s.strip() for s in lines(field['fields'], item))
        else:
            yield f"{indent}{field['label']}: {data[name]}"


def said(record):
    """The text of a record, with each {field.path} filled from its data."""
    return re.sub(r'\{([^}]+)\}', lambda m: str(get(record['data'], m[1].split('.'))), record.get('text', ''))


def step(value, key):
    """One step of a path: a field by name, or an item of a list by identifier."""
    if isinstance(value, list):
        return next((i for i in value if i['id'] == key), None)
    return value.get(key) if isinstance(value, dict) else None


def get(value, path):
    for key in path:
        value = step(value, key)
    return value


def put(value, path, new):
    get(value, path[:-1])[path[-1]] = new


# --- The campaign instance: one version and a list of changes ------------------

def siblings(version, part_id):
    parent = next(up for p, up in walk(version['parts']) if p['id'] == part_id)
    return parent['parts'] if parent else version['parts']


def apply(version, changes):
    """The version as the campaign sees it. The version given is not touched."""
    seen = copy.deepcopy(version)
    for change in changes:
        do = change['do']
        if do == 'add':
            find(seen, change['into'])['parts'].append(copy.deepcopy(change['part']))
            continue
        part = find(seen, change['target'])
        if do == 'replace':
            part['text'] = change['text']
        elif do == 'set':
            put(part['data'], change['path'], change['value'])
        elif do == 'hide':
            siblings(seen, part['id']).remove(part)
        elif do == 'move':
            siblings(seen, part['id']).remove(part)
            find(seen, change['into'])['parts'].append(part)
    return seen


def touched(version, change):
    """What a change stands on, to see if a newer version altered it too."""
    part = find(version, change.get('target') or change['into'])
    if part is None:
        return None
    if change['do'] == 'set':
        return get(part['data'], change['path'])
    if change['do'] == 'replace':
        return part['text']
    return part['id']


def clashes(old, new, changes):
    """Each change whose ground moved, with the three texts a person compares."""
    return [{'change': c, 'before': touched(old, c), 'theirs': touched(new, c)}
            for c in changes if touched(old, c) != touched(new, c)]


def resolve(library, campaign, ref):
    """A reference inside a campaign: the campaign's own instance comes first."""
    for instance in campaign['instances']:
        if instance['uses']['content'] == ref['content']:
            return apply(library.version(instance['uses']), instance['changes'])
    return library.version(ref)


# --- The session state ---------------------------------------------------------

def occurrence(library, campaign, ref, name, own=None):
    """One appearance of a record. `own` fixes values this one has for itself."""
    record = find(resolve(library, campaign, ref), ref['part'])
    schema = library.schema(record)
    own = own or {}
    current = {f: own.get(f, get(record['data'], s['tracked'])) for f, s in schema.items() if 'tracked' in s}
    return {'name': name, 'record': ref, 'own': own, 'current': current}


# --- Reading and moving --------------------------------------------------------

def read(library, version, rights=None, revealed=None, player=False, resolver=None):
    """The page as text. A player gets only what is for everyone or was revealed."""
    resolver = resolver or library.version
    rights = rights or version['rights']

    def one(part, inherited, audience, depth):
        own = part.get('rights', inherited)
        audience = 'everyone' if part['id'] in (revealed or ()) else part.get('audience', audience)
        if not (player and audience == 'gm'):
            yield from shown(part, own, own is not inherited, depth)
        for inside in part.get('parts', []):
            yield from one(inside, own, audience, depth + 1)

    def shown(part, own, new_rights, depth):
        pad = '  ' * depth
        if part.get('title'):
            yield f"{pad}# {part['title']}"
        if part['kind'] == 'reference':
            target = resolver(part['target'])
            hit = target and find(target, part['target']['part'])
            yield f"{pad}[{part['label']}]" + ('' if hit else ' (missing: this content is not here)')
        elif part['kind'] == 'record':
            yield f'{pad}{said(part)}'
            for line in lines(library.schema(part) or {}, part['data']):
                yield f'{pad}{line}'
        elif part.get('text'):
            yield f"{pad}{part['text']}"
        if new_rights:
            yield f"{pad}({own['licence']}: {'; '.join(own['credits'])})"

    return '\n'.join(line for part in version['parts'] for line in one(part, rights, 'everyone', 0))


def needed(library, campaign):
    """The versions a campaign cannot open without, found by following references."""
    queue = [i['uses'] for i in campaign['instances']]
    found = {}
    while queue:
        ref = queue.pop()
        key = (ref['content'], ref['version'])
        version = library.version(ref)
        if key in found or version is None:
            continue
        found[key] = version
        for part, _ in walk(version['parts']):
            queue += [part[k] for k in ('target', 'schema') if isinstance(part.get(k), dict) and 'content' in part[k]]
    return found


def export(library, campaign, session):
    """One text with all a campaign needs to open somewhere else."""
    contents = {}
    for (content_id, _), version in sorted(needed(library, campaign).items()):
        source = library.contents[content_id]
        contents.setdefault(content_id, {**source, 'versions': []})['versions'].append(version)
    return json.dumps({'format': 'prototype-1', 'contents': list(contents.values()),
                       'campaign': campaign, 'session': session}, ensure_ascii=False)


def load(text):
    bundle = json.loads(text)
    return Library(bundle['contents']), bundle['campaign'], bundle['session']
