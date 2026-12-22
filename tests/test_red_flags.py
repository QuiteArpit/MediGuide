"""These tests show the engine follows the rules. They do not show clinical accuracy."""

import unittest

from src.screening.red_flags import EMERGENCY, RULEBOOK, URGENT, evaluate


def answers(**overrides):
    """Every question answered "no", except the overrides."""
    base = {q: "no" for q in RULEBOOK["questions"]}
    base.update(overrides)
    return base


def fired_ids(result):
    return {r["id"] for r in result["fired"]}


class RedFlagTests(unittest.TestCase):
    def test_all_no_gives_no_red_flag(self):
        result = evaluate(answers())
        self.assertIsNone(result["level"])
        self.assertEqual(result["unresolved"], [])

    def test_each_rule_can_fire(self):
        for rule in RULEBOOK["rules"]:
            with self.subTest(rule["id"]):
                yes = {q: "yes" for q in rule.get("all", [])}
                if "any" in rule:
                    yes[rule["any"][0]] = "yes"
                result = evaluate(answers(**yes))
                self.assertIn(rule["id"], fired_ids(result))
                if rule["level"] == EMERGENCY:
                    self.assertEqual(result["level"], EMERGENCY)

    def test_every_alternative_in_a_group_fires(self):
        for rule in RULEBOOK["rules"]:
            for option in rule.get("any", []):
                with self.subTest(rule=rule["id"], option=option):
                    yes = {q: "yes" for q in rule.get("all", [])}
                    yes[option] = "yes"
                    self.assertIn(rule["id"], fired_ids(evaluate(answers(**yes))))

    def test_chest_pain_alone_is_urgent(self):
        self.assertEqual(evaluate(answers(chest_pain="yes"))["level"], URGENT)

    def test_chest_pain_with_sweating_is_emergency(self):
        result = evaluate(answers(chest_pain="yes", sweating="yes"))
        self.assertEqual(result["level"], EMERGENCY)

    def test_not_sure_on_emergency_sign_is_at_least_urgent(self):
        result = evaluate(answers(breathing_severe="not_sure"))
        self.assertEqual(result["level"], URGENT)

    def test_no_answers_at_all_is_not_reassuring(self):
        self.assertEqual(evaluate({})["level"], URGENT)

    def test_not_sure_does_not_hide_an_emergency(self):
        result = evaluate({"face_drooping": "yes"})
        self.assertEqual(result["level"], EMERGENCY)

    def test_invalid_input_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({"chest_pain": "maybe"})
        with self.assertRaises(ValueError):
            evaluate({"chest_pian": "yes"})


class RulebookTests(unittest.TestCase):
    def test_every_rule_is_complete(self):
        ids = [r["id"] for r in RULEBOOK["rules"]]
        self.assertEqual(len(ids), len(set(ids)))
        for rule in RULEBOOK["rules"]:
            with self.subTest(rule["id"]):
                self.assertIn(rule["level"], {EMERGENCY, URGENT})
                self.assertTrue(rule.get("all") or rule.get("any"))
                self.assertTrue(rule["sources"])
                self.assertTrue(set(rule["sources"]) <= set(RULEBOOK["sources"]))
                used = rule.get("all", []) + rule.get("any", [])
                self.assertTrue(set(used) <= set(RULEBOOK["questions"]))

    def test_every_question_is_used(self):
        used = {q for r in RULEBOOK["rules"] for q in r.get("all", []) + r.get("any", [])}
        self.assertEqual(used, set(RULEBOOK["questions"]))


if __name__ == "__main__":
    unittest.main()
