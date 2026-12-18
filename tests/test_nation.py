"""Static checks for A Nation of Romans. Run with Python 3, no game files needed."""
from collections import Counter
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def blocks(text, key):
    """Extract named Clausewitz blocks, ignoring comments and quoted braces."""
    cleaned = re.sub(r'"[^"]*"|#[^\n]*', lambda m: " " * len(m[0]), text)
    for match in re.finditer(r"(?<!\w)" + re.escape(key) + r"\s*=\s*\{", cleaned):
        level = 1
        for item in re.finditer("[{}]", cleaned[match.end():]):
            level += 1 if item[0] == "{" else -1
            if not level:
                yield text[match.end():match.end() + item.start()]
                break
        else:
            raise ValueError(f"Unclosed {key}")


def block(text, key):
    result, = blocks(text, key)
    return result


def by_id(text, kind):
    entries = [b for b in blocks(text, kind) if kind != "country_event" or "is_triggered_only" in b]
    mapping = {re.search(r"\bid = ([\w.]+)", b)[1]: b for b in entries}
    if len(mapping) != len(entries):
        raise ValueError(f"Duplicate {kind} id")
    return mapping


TREE = read("common/national_focus/byz_reborn_focus.txt")
FOCUSES = by_id(TREE, "focus")
NATION = {k: v for k, v in FOCUSES.items() if k.startswith("BYZ_nr_")}
EVENTS = by_id(read("events/byz_nation.txt"), "country_event")
DECISIONS = read("common/decisions/BYZ_nation.txt")
EFFECTS = read("common/scripted_effects/byz_nation.txt")
TRIGGERS = read("common/scripted_triggers/byz_nation.txt")
IDEAS = read("common/ideas/byz_nation.txt")
TUR = read("events/byz_turkey_events.txt")


class CampaignChecks(unittest.TestCase):
    def test_files_and_localisation(self):
        files = [p for folder in ["common", "events", "interface"] for p in
                 (ROOT / folder).rglob("*") if p.suffix in (".txt", ".gui")]
        text = "\n".join(read(p) for p in files)
        for p in files:
            depth = 0
            for brace in re.findall(r"[{}]", re.sub(r'"[^"]*"|#[^\n]*', "", read(p))):
                depth += 1 if brace == "{" else -1
                self.assertGreaterEqual(depth, 0, p)
            self.assertEqual(depth, 0, p)
        loc = ROOT / "localisation/english/byz_nation_l_english.yml"
        self.assertTrue(loc.read_bytes().startswith(b"\xef\xbb\xbf"))
        lines = read(loc).splitlines()[1:]
        keys = Counter(re.fullmatch(r' (\S+):0 "[^"]*"', line)[1] for line in lines if line.strip())
        all_keys = Counter(re.findall(r"^\s*([\w.]+):\d*", "\n".join(
            read(p) for p in loc.parent.glob("*.yml")), re.M))
        for key in keys:
            self.assertEqual(all_keys[key], 1, key)
        names = set(NATION) | set(re.findall(r"^\t(BYZ_nr_\w+) = \{", DECISIONS, re.M))
        names.update(re.findall(r"^\t\t(BYZ_nr_\w+) = \{", IDEAS, re.M))
        names.update(re.findall(r"^(BYZ_nr_\w+) = \{", read("common/decisions/categories/BYZ_nation.txt"), re.M))
        for name in names:
            self.assertIn(name, keys)
            self.assertIn(name + "_desc", keys)
        for key in re.findall(r"(?:tooltip|name|title|text|desc) = ((?:BYZ_nr_|byz_nation\.)[\w.]+|byz_tur\.20\.c)", text):
            self.assertIn(key, keys)
        self.assertEqual(set(EVENTS), set(re.findall(r"country_event = \{\s*id = (byz_nation\.\d+)\s*(?:(?:days = \d+)?\s*\})", text)))

    def test_tree(self):
        self.assertEqual(len(NATION), 31)
        occupied = Counter()
        for body in FOCUSES.values():
            xy = tuple(int(re.search(r"^\s*"+axis+r" = (-?\d+)", body, re.M)[1]) for axis in "xy")
            occupied[xy] += 1
            if "id = BYZ_nr_" in body:
                self.assertEqual(occupied[xy], 1, xy)
                self.assertIn("BYZ_nr_governing = yes", block(body, "available"))
                self.assertIn(re.search(r"icon = (\w+)", body)[1], TREE.split("# A Nation of Romans")[0])
        def visit(name, path):
            self.assertNotIn(name, path)
            if name in NATION:
                for parent in re.findall(r"(?:focus|has_completed_focus) = (BYZ_\w+)", NATION[name]):
                    self.assertIn(parent, FOCUSES)
                    visit(parent, path+[name])
        for key in NATION:
            visit(key, [])
        self.assertNotRegex("".join(NATION.values())+DECISIONS+EFFECTS, r"add_core_of|transfer_state|annex_country")
        self.assertIn("BYZ_nr_partners > 2", NATION["BYZ_nr_table"])
        self.assertIn("is_subject = no", block(TRIGGERS, "BYZ_nr_partner"))

    def test_regime_and_migration(self):
        laws = set(re.findall(r"add_ideas = (BYZ_nr_law_\w+)", EFFECTS))
        self.assertEqual(len(laws), 7)
        self.assertEqual(laws, set(re.findall(r"remove_ideas = (BYZ_nr_law_\w+)", EFFECTS)))
        for law in laws:
            self.assertIn(law+" = {", IDEAS)
            self.assertIn("BYZ_nr_clear_laws = yes", EFFECTS.split("add_ideas = "+law)[0].split("limit =")[-1])
        self.assertIn("BYZ_nr_identity > 39", EFFECTS)
        self.assertIn("BYZ_nr_identity > 74", NATION["BYZ_nr_nation"])
        self.assertIn("BYZ_nr_wave < 4", block(EVENTS["byz_nation.10"], "trigger"))
        self.assertIn("is_core_of = ROOT", block(EFFECTS, "random_owned_controlled_state"))
        self.assertIn("add_manpower = $SIZE$", block(EFFECTS, "random_owned_controlled_state"))
        self.assertEqual(len(list(blocks(EVENTS["byz_nation.11"], "option"))), 5)

    def test_regional_projects(self):
        rural = block(DECISIONS, "BYZ_nr_rural")
        industry = block(DECISIONS, "BYZ_nr_works_office")
        self.assertEqual(rural.count("BYZ_nr_farms = 1 tooltip"), 6)
        self.assertEqual(industry.count("BYZ_nr_sectors = 1 tooltip"), 6)
        self.assertEqual(industry.count("BYZ_nr_works = 1 tooltip"), 12)
        self.assertIn("BYZ_nr_sectors > 3", NATION["BYZ_nr_expansion"])
        self.assertIn("BYZ_nr_works > 7", NATION["BYZ_nr_maturity"])
        self.assertIn("days_mission_timeout = 1825", industry)
        for name in re.findall(r"^\s*(BYZ_nr_\w+) = \{$", rural+industry, re.M):
            if name == "BYZ_nr_deadline":
                continue
            b = block(DECISIONS, name)
            condition = re.search(r"\d+ = \{ is_owned_and_controlled_by = ROOT is_core_of = ROOT \}", block(b, "available"))[0]
            self.assertIn(condition, block(b, "cancel_trigger"))
            self.assertIn("set_country_flag = "+name, block(b, "remove_effect"))
            self.assertIn("NOT = { has_country_flag = "+name+" }", block(b, "visible"))
            if name in industry:
                self.assertIn("BYZ_nr_funds > 0", block(b, "available"))
                self.assertIn("AMOUNT = -1", block(b, "complete_effect"))
                self.assertIn("AMOUNT = 1", block(b, "cancel_effect"))
                if name.endswith("2"):
                    self.assertIn("has_country_flag = "+name[:-1], block(b, "visible"))
                    self.assertIn("has_completed_focus = BYZ_nr_expansion", b)

    def test_development_without_conquest_or_loans(self):
        # Follow the minimum public savings route, prioritising four mainland
        # sectors. Parse the actual costs, awards and sector gates.
        capital = 0
        completed = set()
        weeks = 0
        def funding(body):
            return sum(map(int, re.findall(r"BYZ_nr_grant_funds = \{ AMOUNT = (-?\d+)", body)))
        def eligible(body):
            for counter, needed in re.findall(r"BYZ_nr_(works|sectors|funds) > (\d+)", body):
                current = {"works": len(completed), "sectors": len(completed-started_second),
                           "funds": capital}[counter]
                self.assertGreater(current, int(needed))
        started_second = set()
        for step in ["plan", "steel", "transport", "board", "bank", "education",
                     "defence", "expansion", "steel2", "transport2", "savings",
                     "education2", "defence2", "maturity"]:
            name = "BYZ_nr_"+step
            if name in NATION:
                eligible(block(NATION[name], "available"))
                # Exclude the conditional bonus for an existing democratic bank.
                capital += funding(block(NATION[name], "completion_reward").split("if =")[0])
                weeks += int(re.search(r"cost = (\d+)", NATION[name])[1])
                continue
            project = block(DECISIONS, name)
            weeks += int(re.search(r"days_remove = (\d+)", project)[1]) // 7
            if step == "savings":
                capital += funding(block(project, "remove_effect"))
                continue
            gate = block(project, "available")
            eligible(gate)
            state = int(re.search(r"(\d+) = \{ is_owned_and_controlled_by", gate)[1])
            state_file, = (ROOT/"history/states").glob(f"{state}-*.txt")
            self.assertIn("owner = GRE", read(state_file))
            self.assertIn("add_core_of = GRE", read(state_file))
            capital += funding(block(project, "complete_effect"))
            self.assertGreaterEqual(capital, 0)
            if step.endswith("2"):
                self.assertIn(step[:-1], completed)
                started_second.add(step)
            completed.add(step)
        self.assertEqual(len(completed), 8)
        self.assertLess(weeks*7, 1825)

    def test_finance(self):
        self.assertNotIn("BYZ_debt_balance", DECISIONS)
        for name in ("bonds", "essen", "london"):
            b = block(DECISIONS, "BYZ_nr_"+name)
            self.assertIn("has_country_flag = BYZ_debt_resolved", b)
            self.assertIn("BYZ_nr_liability < 1", block(b, "available"))
            self.assertIn("BYZ_nr_liability = 0", block(b, "remove_effect"))
            self.assertIn("civilian_factory_use", b)
        self.assertNotIn("BYZ_debt_resolved", block(DECISIONS, "BYZ_nr_savings"))
        self.assertIn("AMOUNT = 2", block(DECISIONS, "BYZ_nr_savings"))

    def test_offensive(self):
        offers = list(blocks(by_id(TUR, "country_event")["byz_tur.20"], "option"))
        self.assertEqual(len(offers), 3)
        self.assertEqual(sum("BYZ_nr_advance" in option for option in offers), 1)
        for option in offers:
            accepts = "BYZ_nr_advance" not in option
            self.assertEqual("white_peace = TUR" in option, accepts)
            self.assertEqual("BYZ_end_anatolian_protocol = yes" in option, accepts)
            self.assertEqual("BYZ_continue_protocol_tt" in option, not accepts)
        self.assertIn("BYZ_nr_breakthrough", block(EFFECTS, "BYZ_nr_hold_the_line"))
        self.assertIn("has_war = no", block(TRIGGERS, "BYZ_nr_can_exchange"))
        self.assertIn("NOT = { has_global_flag = BYZ_anatolian_protocol_active }", TRIGGERS)
        self.assertEqual(EVENTS["byz_nation.31"].count("BYZ_nr_can_exchange = yes"), 3)


if __name__ == "__main__":
    unittest.main()
