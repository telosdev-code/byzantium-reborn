"""Run with python3 tests/test_settlement.py. No game files required."""
import itertools
import re
import struct
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def clean(text):
    return re.sub(r'"[^"\n]*"|#[^\n]*', '', text)


def block(text, name):
    """Return a named block without swallowing its siblings."""
    start = re.search(rf'(?m)^\s*{re.escape(name)}\s*=\s*\{{', text).end()
    depth = 1
    for i in range(start, len(text)):
        depth += (text[i] == '{') - (text[i] == '}')
        if not depth:
            return text[start:i]
    raise ValueError(name)


def conditions(text, flags=(), ideas=(), provinces=0, ankara=False, capitulated=False):
    """Evaluate only the trigger subset used by the tested selectors."""
    tokens = iter(re.findall(r'[\w.]+|[{}=]', text))

    def group():
        results = []
        for key in tokens:
            if key == '}':
                break
            assert next(tokens) == '='
            value = next(tokens)
            if value == '{':
                nested = group()
                results.append({'OR': any(nested), 'AND': all(nested),
                                'GRE': all(nested), 'NOT': not any(nested),
                                'check_variable': all(nested)}[key])
            elif key == 'has_country_flag':
                results.append(value in flags)
            elif key == 'has_idea':
                results.append(value in ideas)
            elif key == 'controls_state' and value == '49':
                results.append(ankara)
            elif key == 'has_capitulated' and value == 'yes':
                results.append(capitulated)
            elif key == 'TUR_anatolia_states_held':
                results.append(provinces == int(value))
            else:
                raise ValueError((key, value))
        return results
    return all(group())


FX = clean(read('common/scripted_effects/byz_settlement_effects.txt'))
EVENTS = read('events/byz_settlement.txt')
SCRIPTS = {p: clean(read(p)) for folder in ('common', 'events', 'history')
           for p in (ROOT / folder).rglob('*.txt')}
ALL = '\n'.join(SCRIPTS.values())
NEW = '\n'.join(v for p, v in SCRIPTS.items() if 'settlement' in p.name)


class SettlementTests(unittest.TestCase):
    def test_structure(self):
        for path, text in SCRIPTS.items():
            depth = 0
            for brace in re.findall('[{}]', text):
                depth += 1 if brace == '{' else -1
                self.assertGreaterEqual(depth, 0, path)
            self.assertEqual(depth, 0, path)

    def test_unique_script_definitions(self):
        # Categories have both a definition and a container for decisions.
        for folder in ('scripted_effects', 'scripted_triggers', 'categories'):
            names = Counter()
            for path, text in SCRIPTS.items():
                if path.parent.name == folder:
                    names.update(re.findall(r'(?m)^(BYZ_\w+) = \{', text))
            for name, count in names.items():
                if name in NEW:
                    self.assertEqual(count, 1, name)

    def test_emto_quorum(self):
        treaty = block(FX, 'BYZ_sync_treaty')
        self.assertIn('has_country_flag = BYZ_ratified is_subject = no', treaty)
        self.assertIn('check_variable = { BYZ_ratifiers > 2 }', treaty)
        for idea in ('BYZ_market', 'BYZ_staff', 'BYZ_federal'):
            self.assertEqual(treaty.count('remove_ideas = ' + idea), 2)
            self.assertIn('remove_ideas = ' + idea, block(FX, 'BYZ_leave_emto'))

    def test_event_links(self):
        ids = re.findall(r'(?m)^\tid = (byz_settlement\.\d+)$', EVENTS)
        self.assertEqual(len(ids), len(set(ids)))
        refs = Counter(re.findall(r'\bid = (byz_settlement\.\d+)\b', ALL))
        self.assertEqual(set(ids), set(refs))
        for key in ids:
            self.assertGreater(refs[key], 1, key)
        for part in EVENTS.split('\ncountry_event = {')[1:]:
            options = part.split('\n\toption = {')[1:]
            self.assertTrue(any('\n\t\ttrigger =' not in o for o in options), part[:80])
        self.assertEqual(ALL.count('id = byz_tur.15 '), 1)
        self.assertNotIn('byz_tur.15', read('common/decisions/BYZ_rework_decisions.txt'))

    def test_localisation(self):
        keys = Counter()
        for p in (ROOT / 'localisation/english').glob('*.yml'):
            keys.update(re.findall(r'(?m)^\s*([\w.]+):\d* "', read(p)))
        path = ROOT / 'localisation/english/byz_settlement_l_english.yml'
        self.assertTrue(path.read_bytes().startswith(b'\xef\xbb\xbf'))
        for line in read(path).splitlines()[1:]:
            self.assertRegex(line, r'^ [\w.]+:0 "[^"]+"$')
            self.assertEqual(keys[line.strip().split(':')[0]], 1, line)
        refs = re.findall(r'\b(?:title|desc|name|tooltip|custom_effect_tooltip|localization_key) = ((?:byz_settlement\.|BYZ_)[\w.]+)', NEW)
        refs += re.findall(r'\b(?:name|custom_effect_tooltip) = (byz_reborn\.112\.c|byz_reborn\.235\.[bc]|BYZ_moratorium_tt)', ALL)
        for ref in refs:
            if not ref.startswith('BYZ_Get'):
                self.assertEqual(keys[ref], 1, ref)
        for p, text in SCRIPTS.items():
            if 'settlement' not in p.name:
                continue
            depth = 2 if p.parent.name == 'ideas' else 1 if p.parent.name == 'decisions' else 0
            if p.parent.name in ('ideas', 'decisions', 'categories'):
                for name in re.findall(rf'(?m)^\t{{{depth}}}(BYZ_\w+) = \{{', text):
                    self.assertIn(name, keys)
                    self.assertIn(name + '_desc', keys)

    def test_scripted_references(self):
        calls = set(re.findall(r'\b(BYZ_\w+)\s*=\s*(?:yes|no)\b', NEW))
        definitions = set(re.findall(r'(?m)^(BYZ_\w+) = \{', ALL))
        self.assertFalse(calls - definitions, calls - definitions)
        for idea in set(re.findall(r'\b(?:has_idea|add_ideas|remove_ideas|idea) = ((?:BYZ|TUR)_\w+)', NEW)):
            self.assertIn(idea + ' = {', ALL)
        for focus in set(re.findall(r'has_completed_focus = (BYZ_\w+)', NEW)):
            self.assertIn('id = ' + focus + '\n', ALL)

    def test_winning_platform_only(self):
        debt = block(clean(read('common/scripted_effects/byz_factions_effects.txt')),
                     'BYZ_start_government_debt_effect')
        limits = re.findall(r'limit = \{ ([^{}]+) \}', debt)
        self.assertEqual(len(limits), 2)
        condition = block(block(FX, 'BYZ_record_mandate'), 'limit')
        for winner, backed in itertools.product(('democrats', 'royalists'), repeat=2):
            flags = {'BYZ_election_won_' + winner, 'BYZ_backing_' + backed,
                     'BYZ_pledge_' + ('honour_debt' if backed == 'royalists' else 'renegotiate_debt')}
            self.assertEqual(conditions(condition, flags), winner == backed)
            self.assertEqual(sum(conditions(c, flags) for c in limits), int(winner == backed))

    def test_mandate_reversal(self):
        law = block(FX, 'BYZ_enact_settlement')
        limit = block(law.split('else = {', 1)[1], 'limit')
        for mandate, policy in itertools.product(('charter', 'schools'),
                ('imperial_charter', 'anatolian_reconciliation', 'workers_councils',
                 'royal_police', 'hellenic_schools', 'peoples_commissariat')):
            flags = {'BYZ_mandate_' + mandate}
            expected = policy != 'hellenic_schools' if mandate == 'schools' else (
                policy in ('royal_police', 'hellenic_schools', 'peoples_commissariat'))
            self.assertEqual(conditions(limit, flags, {'BYZ_' + policy}), expected)
            self.assertFalse(conditions(limit, flags | {'BYZ_mandate_broken'}, {'BYZ_' + policy}))

    def test_deadline(self):
        body = block(FX, 'BYZ_TUR_resolve_deadline')
        parts = re.split(r'(?m)^\t(?:if|else_if|else) = \{', body)[1:]
        for count, capital, capitulated in itertools.product(range(4), (False, True), (False, True)):
            winner = next(p for p in parts if 'limit' not in p or
                          conditions(block(p, 'limit'), provinces=count, ankara=capital,
                                     capitulated=capitulated))
            expected = ('BYZ_TUR_ankara_lost' if capital else 'BYZ_TUR_victory' if capitulated else
                        ['BYZ_TUR_trigger_collapse', 'TUR_front_stalled',
                         'TUR_partial_offensive', 'BYZ_TUR_victory'][count])
            self.assertIn(expected, winner)

    def test_charters(self):
        rules = read('common/scripted_triggers/byz_settlement_triggers.txt')
        gates = set(re.findall(r'(?m)^BYZ_charter_region_(\w+) =', rules))
        self.assertEqual(len(gates), 6)
        for region in gates:
            self.assertIn('BYZ_chartered_' + region, block(rules, 'BYZ_charters_ready'))
            self.assertEqual(EVENTS.count('set_country_flag = BYZ_chartered_' + region + '\n'), 2)
        core = block(read('common/scripted_effects/byz_rework_effects.txt'), 'BYZ_auto_core_compliant_states_effect')
        for check in ['BYZ_state_eligible_for_core', 'BYZ_charters_ready', 'BYZ_state_meets_integration_compliance']:
            self.assertIn(check + ' = yes', core)

    def test_sprites(self):
        sprites = read('interface/byz_settlement.gfx')
        for file in set(re.findall('texturefile = "(gfx/[^"]+)"', sprites)):
            if 'shine_overlay' in file:
                continue
            data = (ROOT / file).read_bytes()
            self.assertEqual(data[:4], b'DDS ')
            self.assertEqual(struct.unpack_from('<II', data, 12),
                             (77, 94) if 'goals' in file else (210, 156))


if __name__ == '__main__':
    unittest.main(verbosity=2)
