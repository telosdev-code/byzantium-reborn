"""Evaluate the actual company triggers without a game installation."""
from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def parse(text):
    """Retain duplicate keys such as has_country_flag. Only used on the CI subset."""
    stream = iter(re.findall(r'"[^"]*"|[{}=]|[^\s{}=]+', re.sub(r'#[^\n]*', '', text)))

    def group():
        pairs = []
        for token in stream:
            if token == '}':
                break
            assert next(stream) == '=', token
            value = next(stream)
            pairs.append((token, group() if value == '{' else value.strip('"')))
        return pairs
    return group()


TRIGGERS = dict(parse(read("common/scripted_triggers/byz_captains.txt")))
GATES = {k.removeprefix("BYZ_ci_allow_"): v for k, v in TRIGGERS.items()
         if k.startswith("BYZ_ci_allow_")}
IDEAS = read("common/ideas/greece.txt")
MIO = read("common/military_industrial_organization/organizations/GRE_organization.txt")
EFFECTS = read("common/scripted_effects/byz_captains.txt")
DECISIONS = dict(dict(parse(read("common/decisions/BYZ_captains.txt")))["BYZ_ci_office"])
LOC = read("localisation/english/byz_captains_l_english.yml")
AAT = "Arms Against Tyranny"
BFTB = "Battle for the Bosporus"
REGIMES = {
    "L": ("democratic", "branch_democratic route_democracy route_dem_alexander"),
    "D": ("democratic", "branch_socdem route_democracy route_socdem"),
    "C": ("neutrality", "branch_monarchy route_monarchy route_const_george"),
    "A": ("neutrality", "branch_monarchy route_monarchy route_auth_george"),
    "X": ("neutrality", "branch_metaxas route_metaxas"),
    "S": ("communism", "branch_socialist route_soc_autonomous"),
    "R": ("neutrality", "branch_military_republic route_military_republic"),
}
# Expected union of all possible contracts for each regime, including alternative
# Bursa lines. Full progress deliberately includes charters earned by past regimes.
EXPECTED = {
    "L": "pyrkal salonika plate vickers petro bursa_armour kea raab demirag anglo neorion basileiades onassis titan national pitsos phone electric capital smyrna rail chem polytech bursa_civil",
    "D": "pyrkal salonika plate petro coop bursa kea demirag neorion agrarian development housing farm pitsos phone grid rail chem merinos polytech bursa_civil",
    "C": "pyrkal salonika plate petro bursa bursa_armour phaliron demirag royal_air horn royal basileiades onassis titan pitsos phone capital smyrna rail chem imperial crown anatolia polytech bursa_civil",
    "A": "pyrkal imperial_arms salonika plate motor bursa bursa_armour kea phaliron horn basileiades onassis phone capital chem concession heavy mines paper polytech",
    "X": "pyrkal salonika armour man fiat petro bursa bursa_armour kea phaliron basileiades pitsos chem corporation siemens paper merinos radio",
    "S": "public_powder piraeus metal tractor bursa red_air neorion paper merinos state soviet radio bursa_civil",
    "R": "pyrkal defence salonika plate army bursa bursa_armour kea staff_air neorion basileiades phone bureau milrail radio",
}
PROGRESS = set(re.findall(r'has_country_flag = (BYZ_(?:nr|ci)_\w+)',
                          read("common/scripted_triggers/byz_captains.txt")))


class Country:
    def __init__(self, route, full=True):
        self.party, branches = REGIMES[route]
        self.flags = {"BYZ_" + f for f in branches.split()} | {"BYZ_1936_crisis_resolved"}
        self.focuses = set()
        if full:
            self.flags |= PROGRESS
            self.focuses.update(["BYZ_nr_bank", "BYZ_nr_tractors", "BYZ_nr_plan"])
        self.dlc = {BFTB}
        self.enemies = set()
        self.gone = set()
        self.tag = 'GRE'

    def test(self, k, v):
        if k in TRIGGERS:
            return self.all(TRIGGERS[k]) == (v == 'yes')
        if k in ('AND', 'FROM', 'ROOT', 'custom_trigger_tooltip'):
            return self.all(v)
        if k == 'tooltip':
            return True
        if k == 'OR':
            return any(self.test(*term) for term in v)
        if k == 'NOT':
            return not self.all(v)
        if k in ('tag', 'original_tag'):
            return v == self.tag
        if k == 'has_country_flag':
            return v in self.flags
        if k == 'has_completed_focus':
            return v in self.focuses
        if k == 'has_government':
            return v == self.party
        if k == 'has_dlc':
            return v in self.dlc
        if k == 'has_war_with':
            return v in self.enemies
        if k in ('GER', 'ITA', 'ENG') and v == [('exists', 'yes')]:
            return k not in self.gone
        raise AssertionError((k, v))

    def all(self, conditions):
        return all(self.test(*term) for term in conditions)

    def available(self):
        return {k for k, conditions in GATES.items() if self.all(conditions)}


def companies(text, depth, suffix):
    # Stop before traits and modifiers, which have different Clausewitz grammar.
    result = {}
    prefix = "^" + "\t" * depth + r"BYZ_ci_(\w+)" + suffix + r" = \{"
    for match in re.finditer(prefix + r"(.*?\n\t+available = [^\n]+)", text, re.S | re.M):
        k = match[1]
        assert k not in result
        result[k] = dict(parse(match[2]))
    return result


LEGACY = companies(IDEAS, 2, "")
ORGS = companies(MIO, 0, "_organization")


class Captains(unittest.TestCase):
    def test_actual_routes_and_both_dlc_modes(self):
        self.assertEqual(set(GATES), set(LEGACY))
        self.assertEqual(len(GATES), 63)
        self.assertEqual(len(ORGS), 32)
        for r, expected in EXPECTED.items():
            c = Country(r)
            self.assertEqual(c.available(), set(expected.split()), r)
            self.assertEqual(1, sum(c.all(dict(d)["visible"]) for k, d in DECISIONS.items()
                                    if k.endswith('_charter')))
            for aat in (False, True):
                if aat:
                    c.dlc.add(AAT)
                offered = []
                for entries in (LEGACY, ORGS):
                    for k, company in entries.items():
                        if all(c.all(company[p]) for p in ("allowed", "visible", "available")):
                            offered.append(k)
                self.assertCountEqual(offered, expected.split(), r)
            # A party conversion alone cannot keep the old firms.
            c.party = 'communism' if r != 'S' else 'democratic'
            self.assertFalse(c.available(), r)

    def test_ambiguous_and_transitional_cases(self):
        c = Country('R')
        c.flags.remove('BYZ_route_military_republic')
        c.flags.update(['BYZ_route_democracy', 'BYZ_route_dem_republic'])
        c.party = 'democratic'
        self.assertEqual(c.available(), set(EXPECTED['L'].split()))
        c = Country('X')
        c.party = 'fascism'
        self.assertEqual(c.available(), set(EXPECTED['X'].split()))
        c = Country('C')
        c.flags.remove('BYZ_route_const_george')
        self.assertFalse(c.available())
        for r in REGIMES:
            c = Country(r)
            c.flags.add('BYZ_subordinated_regime')
            self.assertFalse(c.available())
            c = Country(r)
            c.flags.remove("BYZ_1936_crisis_resolved")
            self.assertFalse(c.available())
            c = Country(r)
            c.tag = 'D01'
            self.assertFalse(c.available())

    def test_projects_and_sponsors(self):
        c = Country('S', False)
        self.assertFalse({'pyrkal', 'public_powder', 'red_air'} & c.available())
        c.flags.add('BYZ_ci_workers_charter')
        self.assertTrue({'public_powder', 'red_air'} <= c.available())
        c = Country('X')
        c.enemies.add('GER')
        self.assertFalse({'siemens', 'man'} & c.available())
        self.assertIn('fiat', c.available())
        c.gone.add('ITA')
        self.assertNotIn('fiat', c.available())
        c = Country('L')
        c.enemies.add("ENG")
        c.dlc.clear()
        self.assertFalse({'onassis', 'anglo', 'electric', 'vickers'} & c.available())
        for r in REGIMES:
            c = Country(r, False)
            self.assertTrue(c.available() - ORGS.keys(), r)
            self.assertFalse({'plate', 'salonika', 'grid', 'demirag', 'bursa'} & c.available())

    def test_bursa_exclusion_and_industrialists(self):
        for r in REGIMES:
            c = Country(r)
            c.flags -= {'BYZ_ci_' + p + '_contract' for p in ('civilian', 'military', 'armoured')}
            options = [dict(d) for k, d in DECISIONS.items() if k.endswith('_contract')]
            bids = [d for d in options if c.all(d['visible'])]
            self.assertGreaterEqual(len(bids), 2, r)
            c.flags.update(v for k, v in bids[0]['complete_effect'] if k == 'set_country_flag')
            self.assertFalse(any(c.all(d['visible']) for d in options))
            self.assertEqual(len({'bursa', 'bursa_civil', 'bursa_armour'} & c.available()), 1)
            for a, rs in dict(bodosakis="LCAX", demirag="LDC", kanellopoulos="LDCAX",
                              onassis="LCA").items():
                self.assertEqual(c.test("BYZ_ci_patron_" + a, "yes"), r in rs)
        self.assertEqual(read('events/byz_captains.txt').count('country_event = {'), 4)

    def test_grants_and_art(self):
        text = read('common/national_focus/byz_reborn_focus.txt')
        self.assertNotIn("mio:GRE_", text)
        self.assertEqual(text.count("BYZ_ci_pay_"), 13)
        for line in re.finditer(r'mio:BYZ_ci_(\w+)_organization', EFFECTS):
            self.assertIn(line[1], ORGS)
            self.assertIn('BYZ_ci_allow_' + line[1] + ' = yes', EFFECTS[:line.start()].splitlines()[-2])
        graphics = read('interface/byz_captains.gfx')
        sprites = dict(re.findall(r'name = "(\w+)" texturefile = "([^"]+)"', graphics))
        self.assertEqual(len(sprites), 48 * 2 + 63)
        self.assertEqual(len(set(sprites.values())), len(sprites))
        for name, file in sprites.items():
            raw = (ROOT / file).read_bytes()
            w, h = ((156, 210) if 'Portrait' in name else
                    (64, 64) if 'CI_mark' in file else (65, 67))
            self.assertEqual(raw[:4], b'DDS ')
            self.assertEqual(struct.unpack_from('<II', raw, 12), (h, w))
            self.assertEqual(len(raw), 128 + w*h*4)
        chars = read("common/characters/BYZ_reborn_characters.txt") + read("common/characters/GRE.txt")
        self.assertNotRegex(chars.lower(), 'generic_|adolfos')
        self.assertEqual(set(re.findall(r'GFX_(?:idea|Portrait)_CI_\w+', chars)),
                         {k for k in sprites if '_CI_' in k})
        for k in GATES:
            self.assertIn('GFX_idea_BYZ_ci_' + k, sprites)
            self.assertIn(' BYZ_ci_' + k + ':0 "', LOC)
        keys = re.findall(r'^ (\S+):0 "[^"]*"$', LOC, re.M)
        self.assertEqual(len(set(keys)), len(LOC.splitlines()) - 1)


if __name__ == '__main__':
    unittest.main()
