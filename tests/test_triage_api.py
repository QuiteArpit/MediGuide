"""These tests show the code follows the rules. They do not show clinical accuracy."""

import unittest

from fastapi.testclient import TestClient

from src.api.app import app
from src.screening import red_flags, triage

client = TestClient(app)


def answers(**overrides):
    base = {q: "no" for q in triage.QUESTIONS}
    base.update(overrides)
    return base


def post(age=30, **overrides):
    return client.post("/screen", json={"age": age, "answers": answers(**overrides)})


class TriageTests(unittest.TestCase):
    def test_nothing_reported_is_self_monitor(self):
        self.assertEqual(triage.screen(30, answers())["level"], "self_monitor")

    def test_each_concern_rule_gives_routine_checkup(self):
        for rule in triage.CONCERN["rules"]:
            with self.subTest(rule["id"]):
                result = triage.screen(30, answers(**{rule["question"]: "yes"}))
                self.assertEqual(result["level"], "routine_checkup")
                self.assertEqual([r["rule"] for r in result["reasons"]], [rule["id"]])

    def test_check_age_boundaries(self):
        for age, level in [(39, "self_monitor"), (40, "routine_checkup"),
                           (74, "routine_checkup"), (75, "self_monitor")]:
            with self.subTest(age=age):
                self.assertEqual(triage.screen(age, answers())["level"], level)

    def test_not_sure_is_never_self_monitor(self):
        for question in triage.QUESTIONS:
            with self.subTest(question):
                level = triage.screen(30, answers(**{question: "not_sure"}))["level"]
                self.assertNotEqual(level, "self_monitor")

    def test_red_flag_overrides_concern_rules_and_age(self):
        result = triage.screen(10, answers(breathing_severe="yes", tobacco="yes"))
        self.assertEqual(result["level"], "emergency_care_now")

    def test_child_is_not_told_to_self_monitor(self):
        result = triage.screen(10, answers())
        self.assertEqual(result["level"], "routine_checkup")
        self.assertTrue(result["notes"])

    def test_question_ids_do_not_collide(self):
        self.assertFalse(set(red_flags.RULEBOOK["questions"]) & set(triage.CONCERN["questions"]))

    def test_rule_sources_exist(self):
        for rule in triage.CONCERN["rules"] + [triage.CONCERN["check_age"]]:
            with self.subTest(rule["id"]):
                self.assertTrue(set(rule["sources"]) <= set(triage.SOURCES))


class ApiTests(unittest.TestCase):
    def test_emergency_end_to_end(self):
        body = post(chest_pain="yes", sweating="yes").json()
        self.assertEqual(body["level"], "emergency_care_now")
        self.assertIn("RF-03", [r["rule"] for r in body["reasons"]])
        self.assertIn("not a diagnosis", body["disclaimer"])

    def test_questions_are_listed(self):
        self.assertEqual(client.get("/questions").json(), triage.QUESTIONS)

    def test_bad_requests_are_rejected(self):
        for payload in [
            {"age": 30, "answers": {"chest_pian": "yes"}},
            {"age": 30, "answers": {"chest_pain": "maybe"}},
            {"age": -1, "answers": {}},
            {"answers": {}},
        ]:
            with self.subTest(payload=payload):
                self.assertEqual(client.post("/screen", json=payload).status_code, 422)


if __name__ == "__main__":
    unittest.main()
