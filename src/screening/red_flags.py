"""Red-flag rules. These run first and override every other component.

An answer is "yes", "no" or "not_sure". A missing answer counts as "not_sure",
never as "no".
"""

import json
from pathlib import Path

RULES_PATH = Path(__file__).resolve().parents[2] / "rules" / "red_flags.json"
ANSWERS = {"yes", "no", "not_sure"}
EMERGENCY = "emergency_care_now"
URGENT = "urgent_consultation"

RULEBOOK = json.loads(RULES_PATH.read_text(encoding="utf-8"))


def _match(rule, answers):
    """Return "yes" if the rule fires, "no" if ruled out, else "not_sure"."""
    parts = [answers.get(q, "not_sure") for q in rule.get("all", [])]
    if "any" in rule:
        group = [answers.get(q, "not_sure") for q in rule["any"]]
        if "yes" in group:
            parts.append("yes")
        elif "not_sure" in group:
            parts.append("not_sure")
        else:
            parts.append("no")
    if "no" in parts:
        return "no"
    return "not_sure" if "not_sure" in parts else "yes"


def evaluate(answers):
    """Apply every rule.

    Returns a dict with:
      level        emergency_care_now, urgent_consultation, or None
      fired        rules that matched
      unresolved   rules that could not be ruled out

    level None means no red flag matched. It does not mean the user is well;
    the concern score decides what happens next.
    """
    unknown = set(answers) - set(RULEBOOK["questions"])
    if unknown:
        raise ValueError(f"Unknown question ids: {sorted(unknown)}")
    bad = {q: a for q, a in answers.items() if a not in ANSWERS}
    if bad:
        raise ValueError(f"Answers must be yes, no or not_sure: {bad}")

    fired, unresolved = [], []
    for rule in RULEBOOK["rules"]:
        result = _match(rule, answers)
        if result == "yes":
            fired.append(rule)
        elif result == "not_sure":
            unresolved.append(rule)

    levels = {rule["level"] for rule in fired}
    if EMERGENCY in levels:
        level = EMERGENCY
    elif URGENT in levels or any(r["level"] == EMERGENCY for r in unresolved):
        level = URGENT  # an emergency sign that cannot be ruled out
    else:
        level = None
    return {"level": level, "fired": fired, "unresolved": unresolved}
