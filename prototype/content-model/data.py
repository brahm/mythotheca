# SPDX-FileCopyrightText: 2026 Mythotheca contributors
# SPDX-License-Identifier: AGPL-3.0-or-later AND CC-BY-4.0 AND LicenseRef-ORC
"""Writes the example contents into data/. The rules text it holds keeps its own
licence, named in each part and in README.md."""
import json
import pathlib
import uuid

from model import digest

HERE = pathlib.Path(__file__).parent / 'data'
STORY = {'licence': 'AGPL-3.0-or-later', 'credits': ['Mythotheca contributors']}
SRD = {'licence': 'CC-BY-4.0', 'credits': [
    'This work includes material taken from the System Reference Document 5.1 (“SRD 5.1”) by Wizards of the Coast LLC '
    'and available at https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 is licensed under the '
    'Creative Commons Attribution 4.0 International License available at '
    'https://creativecommons.org/licenses/by/4.0/legalcode.']}
ORC = {'licence': 'ORC', 'credits': [
    'This product is licensed under the ORC License held in the Library of Congress at TX 9-307-067 and available '
    'online at various locations including www.chaosium.com/orclicense. All warranties are disclaimed as set forth therein.',
    'Based on Basic Roleplaying: Universal Game Engine, copyright © Chaosium Inc., by Jason Durall and Steve Perrin.']}


def ident(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'https://example.invalid/' + name))


def content(name, title, *versions):
    return {'id': ident(name), 'title': title, 'holders': ['Mythotheca contributors'], 'versions': list(versions)}


def version(number, rights, parts, derives=None, label=''):
    return {'number': number, 'label': label, 'date': '2026-12-30', 'rights': rights,
            'authors': [{'name': 'Mythotheca contributors', 'role': 'author'}],
            'derives_from': derives or [], 'parts': parts}


def ref(source, number=1, part=None):
    found = {'content': source['id'], 'version': number, 'digest': digest(source['versions'][number - 1])}
    return {**found, 'part': part} if part else found


def number(label, **more):
    return {'type': 'number', 'label': label, **more}


def text(label, **more):
    return {'type': 'text', 'label': label, **more}


def group(label, **fields):
    return {'type': 'group', 'label': label, 'fields': fields}


def items(label, **fields):
    return {'type': 'list', 'label': label, 'fields': fields}


# --- The two systems: only their schemas know these words ---------------------

ability = {'score': number('score'), 'modifier': number('modifier')}
fifth = content('system-5e', 'Fifth edition, from the SRD 5.1', version(1, SRD, [
    {'id': 'creature', 'kind': 'schema', 'title': 'Creature', 'schema': {
        'size': text('Size'), 'type': text('Type'), 'alignment': text('Alignment'),
        'armor_class': number('Armor Class', required=True), 'armor_note': text('Armor'),
        'hit_points': number('Hit Points', required=True, tracked=['hit_points']), 'hit_dice': text('Hit Dice'),
        'speed_ft': number('Speed (ft.)'),
        'abilities': group('Abilities', **{a: group(a.upper(), **ability) for a in ('str', 'dex', 'con', 'int', 'wis', 'cha')}),
        'saves_and_skills': items('Skills', name=text('Skill'), bonus=number('Bonus')),
        'passive_perception': number('Passive Perception'), 'challenge': text('Challenge'), 'xp': number('XP'),
        'traits': items('Traits', name=text('Trait'), rule=text('Rule')),
        'attacks': items('Actions', name=text('Action'), to_hit=number('To hit'), reach_ft=number('Reach (ft.)'),
                         damage=text('Damage'), effect=text('Effect'))}},
    {'id': 'check', 'kind': 'schema', 'title': 'Check', 'schema': {
        'ability': text('Ability', required=True), 'skill': text('Skill'), 'dc': number('DC', required=True)}}]))

rolled = {'dice': text('dice'), 'average': text('average')}
percent = content('system-brp', 'Basic Roleplaying', version(1, ORC, [
    {'id': 'creature', 'kind': 'schema', 'title': 'Creature', 'schema': {
        'characteristics': group('Characteristics', **{c: group(c.upper(), **rolled) for c in ('str', 'con', 'siz', 'pow', 'dex')}),
        'mov': number('MOV', required=True), 'armor_points': number('Armor points'), 'armor_kind': text('Armor'),
        'hit_point_range': text('HP, average'),
        'hit_points_now': number('HP', tracked=['hit_points_now']),
        'power_points_now': number('Power points', tracked=['power_points_now']),
        'damage_modifier': text('Damage modifier'),
        'weapons': items('Attacks', name=text('Attack'), chance=number('Chance (%)'), damage=text('Damage')),
        'skills': items('Skills', name=text('Skill'), chance=number('Chance (%)')),
        'notes': text('Notes')}},
    {'id': 'roll', 'kind': 'schema', 'title': 'Skill roll', 'schema': {
        'skill': text('Skill', required=True), 'difficulty': text('Difficulty', required=True)}}]))

# --- One monster in each -------------------------------------------------------

wolf_5e = {
    'size': 'Medium', 'type': 'beast', 'alignment': 'unaligned', 'armor_class': 13, 'armor_note': 'natural armor',
    'hit_points': 11, 'hit_dice': '2d8 + 2', 'speed_ft': 40,
    'abilities': {k: {'score': s, 'modifier': m} for k, s, m in (
        ('str', 12, 1), ('dex', 15, 2), ('con', 12, 1), ('int', 3, -4), ('wis', 12, 1), ('cha', 6, -2))},
    'saves_and_skills': [{'id': 'perception', 'name': 'Perception', 'bonus': 3}, {'id': 'stealth', 'name': 'Stealth', 'bonus': 4}],
    'passive_perception': 13, 'challenge': '1/4', 'xp': 50,
    'traits': [
        {'id': 'keen', 'name': 'Keen Hearing and Smell', 'rule': 'The wolf has advantage on Wisdom (Perception) checks that rely on hearing or smell.'},
        {'id': 'pack', 'name': 'Pack Tactics', 'rule': 'The wolf has advantage on attack rolls against a creature if at least one of the '
         'wolf’s allies is within 5 feet of the creature and the ally isn’t incapacitated.'}],
    'attacks': [{'id': 'bite', 'name': 'Bite', 'to_hit': 4, 'reach_ft': 5, 'damage': '7 (2d4 + 2) piercing',
                 'effect': 'A creature must succeed on a DC 11 Strength saving throw or be knocked prone.'}]}
wolf_brp = {
    'characteristics': {k: {'dice': d, 'average': a} for k, d, a in (
        ('str', '2D6+6', '13'), ('con', '3D6', '10–11'), ('siz', '2D6+1', '8'), ('pow', '3D6', '10–11'), ('dex', '2D6+6', '13'))},
    'mov': 10, 'armor_points': 2, 'armor_kind': 'fur', 'hit_point_range': '9–10', 'damage_modifier': '—',
    'weapons': [{'id': 'bite', 'name': 'Bite', 'chance': 30, 'damage': '1D8+½dm'}],
    'skills': [{'id': n.lower(), 'name': n, 'chance': c} for n, c in (
        ('Dodge', 35), ('Listen', 75), ('Sense', 90), ('Spot', 60), ('Track', 80))],
    'notes': 'Several wolves may attack one target. Large ones may try to knock it down.'}


def bestiary(name, title, rights, system, data, fallback):
    return content(name, title, version(1, rights, [
        {'id': 'wolf', 'kind': 'record', 'title': 'Wolf', 'text': fallback, 'data': data, 'schema': ref(system, 1, 'creature')}]))


beasts_5e = bestiary('beasts-5e', 'Beasts of the ford (5e)', SRD, fifth, wolf_5e,
                     'Wolf. AC {armor_class}, {hit_points} hit points, speed {speed_ft} ft. Bite +{attacks.bite.to_hit}, 7 piercing damage, DC 11 Strength or prone.')
beasts_brp = bestiary('beasts-brp', 'Beasts of the ford (Basic Roleplaying)', ORC, percent, wolf_brp,
                      'Wolf. MOV {mov}, {armor_points}-point {armor_kind}, {hit_point_range} hit points. '
                       'Bite {weapons.bite.chance}%, {weapons.bite.damage}. Dodge {skills.dodge.chance}%, Track {skills.track.chance}%.')

# --- One chapter, its next version and its conversion --------------------------

OPENING = 'The mill of Cold Ford stands dark. Its wheel turns with no grain to grind, and wolves pace the yard.'
SECRET = 'The miller Odo Marrick hides in the loft. He sold the grain and let the wolves in to blame them.'


def chapter(secret, tracks, beasts, extra=(), origin=None):
    def came(part):
        if origin and part['kind'] != 'section':
            part['from'] = {**ref(origin, 1, part['id'])}
        return part
    return [{'id': 'mill', 'kind': 'section', 'title': 'The mill at Cold Ford', 'parts': [
        came({'id': 'opening', 'kind': 'text', 'text': OPENING}),
        came({'id': 'secret', 'kind': 'text', 'audience': 'gm', 'text': secret}),
        came(tracks),
        {'id': 'yard', 'kind': 'section', 'title': 'Wolves in the yard', 'audience': 'gm', 'parts': [
            came({'id': 'fight', 'kind': 'text', 'text': 'Three wolves attack whoever crosses the yard. They flee when two have fallen.'}),
            came({'id': 'wolves', 'kind': 'reference', 'label': 'Wolf', 'target': ref(beasts, 1, 'wolf')})]},
        *extra]}]


def tracks(system, schema, rights, data, fallback):
    return {'id': 'tracks', 'kind': 'record', 'audience': 'gm', 'title': 'Tracks in the mud', 'text': fallback,
            'rights': rights, 'data': data, 'schema': ref(system, 1, schema)}


def tracks_5e(dc):
    return tracks(fifth, 'check', SRD, {'ability': 'Wisdom', 'skill': 'Survival', 'dc': dc},
                  'A DC {dc} {ability} ({skill}) check shows that someone opened the gate from inside.')


mill = content('mill', 'The mill at Cold Ford', version(1, STORY, chapter(SECRET, tracks_5e(12), beasts_5e)))
mill['versions'].append(version(2, STORY, chapter(
    SECRET.replace('He sold', 'In autumn he sold'), tracks_5e(13), beasts_5e,
    [{'id': 'after', 'kind': 'text', 'audience': 'gm', 'text': 'If Odo is caught, the village asks the party to judge him.'}]),
    label='second printing'))
mill_brp = content('mill-brp', 'The mill at Cold Ford (Basic Roleplaying)', version(1, STORY, chapter(
    SECRET, tracks(percent, 'roll', ORC, {'skill': 'Track', 'difficulty': 'Average'},
                   'A roll of {skill} ({difficulty}) shows that someone opened the gate from inside.'), beasts_brp, origin=mill),
    derives=[{**ref(mill), 'how': 'conversion'}]))
mill_brp['versions'].append(version(2, STORY, chapter(
    SECRET.replace('He sold', 'In autumn he sold'), tracks(percent, 'roll', ORC, {'skill': 'Track', 'difficulty': 'Difficult'},
                   'A roll of {skill} ({difficulty}) shows that someone opened the gate from inside.'), beasts_brp, origin=mill),
    derives=[{**ref(mill), 'how': 'conversion'}]))

if __name__ == '__main__':
    HERE.mkdir(exist_ok=True)
    for name, thing in {'system-5e': fifth, 'system-brp': percent, 'beasts-5e': beasts_5e, 'beasts-brp': beasts_brp,
                        'mill-5e': mill, 'mill-brp': mill_brp}.items():
        (HERE / f'{name}.json').write_text(json.dumps(thing, ensure_ascii=False, indent=2) + '\n')
