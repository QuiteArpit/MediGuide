"""Red flags first, then concern rules. There is no weighted score."""

import json
from pathlib import Path

from src.screening import red_flags
from src.screening.red_flags import EMERGENCY, URGENT

ROUTINE = "routine_checkup"
MONITOR = "self_monitor"

CONCERN = json.loads(
    (Path(__file__).resolve().parents[2] / "rules" / "concern.json").read_text(encoding="utf-8")
)
QUESTIONS = {**red_flags.RULEBOOK["questions"], **CONCERN["questions"]}
SOURCES = {**red_flags.RULEBOOK["sources"], **CONCERN["sources"]}

DISCLAIMER = "This is a screening aid, not a diagnosis. Consult a healthcare professional."
MESSAGES = {
    EMERGENCY: "Possible emergency. Call your local emergency number now. Do not drive yourself to hospital.",
    URGENT: "Possible cardiovascular concern. See a healthcare professional promptly.",
    ROUTINE: "Arrange a routine check-up with a healthcare professional.",
    MONITOR: "No warning sign matched. Watch for symptoms, and screen again or seek care if any appear.",
}


def _explain(rule):
    return {
        "rule": rule["id"],
        "reason": rule["reason"],
        "sources": [SOURCES[s]["url"] for s in rule["sources"]],
    }


def screen(age, answers):
    """Return the care recommendation for one person.

    Raises ValueError for unknown question ids or answer values.
    """
    unknown = set(answers) - set(QUESTIONS)
    if unknown:
        raise ValueError(f"Unknown question ids: {sorted(unknown)}")
    bad = {q: a for q, a in answers.items() if a not in red_flags.ANSWERS}
    if bad:
        raise ValueError(f"Answers must be yes, no or not_sure: {bad}")

    red = red_flags.evaluate(
        {q: a for q, a in answers.items() if q in red_flags.RULEBOOK["questions"]}
    )
    fired = list(red["fired"])
    unsure = [q for q in QUESTIONS if answers.get(q, "not_sure") == "not_sure"]

    fired += [r for r in CONCERN["rules"] if answers.get(r["question"]) == "yes"]
    age_rule = CONCERN["check_age"]
    if age_rule["min"] <= age <= age_rule["max"]:
        fired.append(age_rule)

    notes = []
    if age < 18:
        notes.append("This tool is designed for adults. Ask a healthcare professional about a child.")

    if red["level"]:
        level = red["level"]
    elif fired or unsure or age < 18:
        level = ROUTINE
    else:
        level = MONITOR

    return {
        "level": level,
        "message": MESSAGES[level],
        "reasons": [_explain(r) for r in fired],
        "unanswered_or_not_sure": unsure,
        "notes": notes,
        "disclaimer": DISCLAIMER,
    }
