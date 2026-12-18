"""Script regressions for the Anatolian settlement and provisional themes."""
from collections import Counter
import re
import unittest

from test_captains import parse
from test_nation import FOCUSES, ROOT, block, blocks, read

THEMES = read("common/decisions/BYZ_themes.txt")
TRIGGERS = dict(parse(read("common/scripted_triggers/byz_themes.txt")))
EFFECTS = read("common/scripted_effects/byz_themes.txt")
TERRITORY = read("common/scripted_triggers/byz_territorial_triggers.txt")
TREATY = read("common/scripted_effects/byz_turkey_effects.txt")
ACTIONS = read("common/on_actions/byz_reborn_on_actions.txt")


def matches(conditions, scope):
    """Evaluate nested conditions against mock country and state scopes."""
    def check(k, v):
        if k == "always":
            return v == "yes"
        if k in TRIGGERS:
            return matches(TRIGGERS[k], scope) == (v == "yes")
        if k == "AND":
            return matches(v, scope)
        if k == "OR":
            return any(check(*pair) for pair in v)
        if k == "NOT":
            return not any(check(*pair) for pair in v)
        if k.startswith("any_"):
            return any(matches(v, item) for item in scope.get(k[4:], []))
        if k.startswith("all_"):
            return all(matches(v, item) for item in scope.get(k[4:], []))
        if isinstance(v, list):
            return matches(v, scope[k])
        return v in scope.get(k, ())
    return all(check(*pair) for pair in conditions)


def district():
    return dict(is_controlled_by=["GRE"], is_fully_controlled_by=["GRE"],
                is_core_of=["FROM"], is_capital=["no"], is_owned_by=["TUR"],
                owner=dict(has_war_with=["GRE"], owned_state=[dict(is_capital=["yes"])]))


def position(body):
    return tuple(int(re.search(r"^\s*" + axis + r" = (\d+)", body, re.M)[1]) for axis in "xy")


class ImperialThemes(unittest.TestCase):
    def test_visible_order_tree_and_levant(self):
        occupied = Counter(position(b) for b in FOCUSES.values())
        branch = {"BYZ_regional_order_root"}
        for _ in range(3):
            branch |= {k for k, b in FOCUSES.items()
                       if any(p in branch for prereq in blocks(b, "prerequisite")
                              for p in re.findall(r"focus = (\w+)", prereq))}
        self.assertEqual(len(branch), 18)
        for name in branch | {"BYZ_justinian_levant"}:
            x, y = position(FOCUSES[name])
            self.assertEqual(occupied[(x, y)], 1, name)
            self.assertNotIn("allow_branch", FOCUSES[name])
            self.assertLessEqual(x, 30)
        self.assertEqual(position(FOCUSES["BYZ_regional_order_root"]), (21, 10))
        for name, parent in [("BYZ_justinian_levant", "BYZ_justinians_dream"),
                             ("BYZ_auth_levant_campaign", "BYZ_authoritarian_imperial_mandate")]:
            body = FOCUSES[name]
            self.assertIn(parent, block(body, "prerequisite"))
            self.assertIn("BYZ_auth_levant_coring_unlocked", block(body, "bypass"))
            self.assertIn("BYZ_proclaim_levant_claims = yes", block(body, "completion_reward"))
        claimed = re.findall(r"(\d+) = \{ add_claim_by = ROOT", read("common/scripted_effects/byz_levant.txt"))
        belt = re.findall(r"state = (\d+)", block(TERRITORY, "BYZ_is_levant_core_state"))
        self.assertCountEqual(claimed, belt)
        self.assertEqual(len(claimed), 8)
        bureau = FOCUSES["BYZ_auth_imperial_pacification_bureau"]
        self.assertIn("has_completed_focus = BYZ_authoritarian_imperial_mandate", block(bureau, "available"))

    def test_guarantees_and_mission_end(self):
        start = block(TREATY, "BYZ_begin_anatolian_protocol")
        finish = block(TREATY, "BYZ_end_anatolian_protocol")
        declaration = read("common/national_focus/byz_tur_focus.txt")
        self.assertLess(declaration.index("BYZ_begin_anatolian_protocol"), declaration.index("declare_war_on"))
        for tag in ("GRE", "TUR"):
            relation = f"country = {tag} relation = guarantee active = no"
            self.assertIn(relation, start)
            self.assertIn(relation, block(ACTIONS, "on_guarantee"))
            self.assertIn("give_guarantee = " + tag, finish)
        self.assertIn("BYZ_record_anatolian_intervention", block(ACTIONS, "on_capitulation"))
        self.assertIn("BYZ_ankara_fell", finish)
        self.assertIn("BYZ_prior_enemy", start)
        record = block(TREATY, "BYZ_record_anatolian_intervention")
        self.assertIn("NOT = { has_country_flag = BYZ_prior_enemy }", record)
        self.assertIn("has_war_together_with = TUR", record)
        self.assertNotIn("white_peace", record)
        mission = block(read("common/decisions/TUR.txt"), "TUR_seize_western_anatolia_mission")
        self.assertIn("days_mission_timeout = 120", mission)
        self.assertNotIn("BYZ_end_anatolian_protocol", block(mission, "complete_effect"))
        self.assertIn("NOT = { has_war_with = GRE }", block(mission, "cancel_effect"))
        self.assertNotIn("TUR_armistice_pending", ACTIONS)
        self.assertIn("NOT = { has_war_with = GRE }", block(ACTIONS, "on_daily_TUR"))

    def test_separate_peace_is_narrow(self):
        gate = parse(block(TERRITORY, "BYZ_can_leave_anatolian_war"))
        romania = dict(tag=["ROM"], has_country_flag=["BYZ_separate_armistice"],
                       has_war_with=["GRE"], is_major=["no"], is_subject=["no"],
                       is_ai=["yes"], is_in_faction=["no"], enemy_country=[dict(tag=["GRE"])])
        self.assertTrue(matches(gate, romania))
        for k, v in dict(tag=["TUR"], has_country_flag=[], has_war_with=[],
                         is_major=["yes"], is_ai=["no"], is_subject=["yes"],
                         has_war_with_wargoal_against=["GRE"],
                         enemy_country=[dict(tag=["SOV"])]).items():
            self.assertFalse(matches(gate, {**romania, k: v}), k)
        decision = block(read("common/decisions/BYZ_rework_decisions.txt"), "BYZ_settle_anatolian_intervention")
        self.assertIn("white_peace = FROM", decision)
        self.assertIn("NOT = { has_war_with_wargoal_against = FROM }", block(decision, "available"))
        self.assertNotIn("white_peace = TUR", decision)
        self.assertIn("clr_country_flag = BYZ_separate_armistice", block(ACTIONS, "on_war_relation_added"))

    def test_eligible_land(self):
        gate = TRIGGERS["BYZ_may_delegate_state"]
        self.assertTrue(matches(gate, district()))
        self.assertTrue(matches(gate, {**district(), "is_owned_by": ["GRE"]}))
        for k, v in dict(is_controlled_by=["ITA"], is_fully_controlled_by=[],
                         is_core_of=["FROM", "GRE"], is_capital=["yes"],
                         owner=dict(has_war_with=[], owned_state=[dict(is_capital=["yes"])])).items():
            self.assertFalse(matches(gate, {**district(), k: v}), k)
        sole = district()
        sole["owner"]["owned_state"] = [sole]
        self.assertFalse(matches(gate, sole))
        country = dict(tag=["GRE"], BYZ_has_settled_politics=["yes"], BYZ_is_fail_state=["no"],
                       has_capitulated=["no"], has_civil_war=["no"], controlled_state=[district()])
        for source in [dict(exists=["no"]), dict(exists=["yes"], has_war_with=["GRE"])]:
            self.assertTrue(matches(TRIGGERS["BYZ_has_theme_districts"], {**country, "FROM": source}))
        self.assertFalse(matches(TRIGGERS["BYZ_has_theme_districts"], {**country, "FROM": dict(exists=["yes"])}))

    def test_dynamic_handover_and_reuse(self):
        organize = block(THEMES, "BYZ_organise_theme")
        tags = block(organize, "targets").split()
        cosmetics = read("common/scripted_effects/byz_cosmetics_effects.txt")
        self.assertCountEqual(tags, re.findall(r"original_tag = (\w+)", cosmetics))
        self.assertIn("target_non_existing = yes", organize)
        self.assertIn("highlight_states_trigger = { BYZ_may_delegate_state = yes }", organize)
        release = block(EFFECTS, "BYZ_delegate_theme")
        self.assertIn("original_tag = FROM", block(release, "create_dynamic_country"))
        self.assertIn("BYZ_assign_theme_districts", block(release, "create_dynamic_country"))
        self.assertIn("random_subject_country", release)
        self.assertIn("puppet = event_target:BYZ_district_government", release)
        self.assertNotIn("puppet = FROM", release)
        self.assertIn("single_target_only = yes", release)
        self.assertIn("BYZ_theme_probation days = 365", release)
        self.assertIn("NOT = { is_core_of = GRE }", block(EFFECTS, "BYZ_assign_theme_districts"))
        self.assertNotIn("add_core_of = GRE", EFFECTS)

    def test_integration_conditions_and_rewards(self):
        sub = dict(exists=["yes"], is_dynamic_country=["yes"], is_subject_of=["GRE"],
                   has_country_flag=["BYZ_provisional_theme"], has_war=["no"],
                   owned_state=[dict(is_fully_controlled_by=["FROM"])])
        country = dict(tag=["GRE"], BYZ_has_settled_politics=["yes"], BYZ_is_fail_state=["no"],
                       has_capitulated=["no"], has_civil_war=["no"], has_war=["no"],
                       has_completed_focus=["BYZ_regional_order_root"], FROM=sub)
        gate = TRIGGERS["BYZ_can_integrate_theme"]
        self.assertTrue(matches(gate, country))
        for k, v in dict(has_war=["yes"], has_completed_focus=[], BYZ_is_fail_state=["yes"]).items():
            self.assertFalse(matches(gate, {**country, k: v}), k)
        for k, v in dict(is_dynamic_country=["no"], is_subject_of=["ITA"], has_war=["yes"],
                         has_country_flag=["BYZ_provisional_theme", "BYZ_theme_probation"],
                         owned_state=[dict(is_fully_controlled_by=["FRA"])]).items():
            self.assertFalse(matches(gate, {**country, "FROM": {**sub, k: v}}), k)
        integrate = block(THEMES, "BYZ_integrate_theme")
        self.assertIn("days_remove = 180", integrate)
        self.assertIn("BYZ_can_integrate_theme = no", block(integrate, "cancel_trigger"))
        self.assertIn("add_political_power = 75", block(integrate, "cancel_effect"))
        reward = block(EFFECTS, "BYZ_finish_theme_integration")
        self.assertIn("BYZ_can_integrate_theme = yes", reward)
        self.assertIn("BYZ_state_eligible_for_core = yes", reward)
        self.assertIn("is_claimed_by = GRE", reward)
        self.assertIn("set_compliance = 40", reward)
        self.assertIn("set_compliance = 65", reward)
        self.assertIn("BYZ_auto_core_compliant_states_effect = yes", reward)

    def test_player_strings(self):
        loc = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT/"localisation/english").glob("*.yml"))
        keys = Counter(re.findall(r'^ (\S+):0 "', loc, re.M))
        for name in ("BYZ_theme_office", "BYZ_organise_theme", "BYZ_integrate_theme",
                     "BYZ_settle_anatolian_intervention", "BYZ_justinian_levant"):
            self.assertEqual(keys[name], 1)
            self.assertEqual(keys[name + "_desc"], 1)
        for name in ("BYZ_continue_protocol_tt", "BYZ_theme_integration_tt", "BYZ_theme_handover_tt"):
            self.assertEqual(keys[name], 1)


if __name__ == "__main__":
    unittest.main()
