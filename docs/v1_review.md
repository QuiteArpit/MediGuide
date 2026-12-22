# Review of the earlier build (`MediGuide/`, branch `v1`, commit 78be094), 22 Dec 2026

Read-only review. Tests were run on a temporary copy.

## Worth carrying over
| Item | Use | Caveat |
|---|---|---|
| 56 test scenarios (`docs/phase1_test_scenarios.xlsx`) | Independent check of the new rules | Needs mapping to new question ids; no clinician review |
| 25-question questionnaire | Wider symptom detail (exertion, lying flat, leg swelling, fainting) | Some questions bundle several symptoms |
| Red-flag rule table | Names AHA, ESC sources to add beside NHS | Marked unverified in the sheet |
| Diet rule table (`DR-...`) | Starting list for the diet engine, with Indian examples | Marked unverified |
| Frontend (`src/app/`) | Base for the demo page | Tied to the v1 API; not run in this review |

## Do not carry over as is
- **Bad or missing input reads as "no".** Probed: only an age, `Q01: true`, `Q01: "Y"` or an unknown id all return `self_monitor`. The API accepts any value type.
- **Under-triage in its own evaluation:** of 10 `prompt_consultation` scenarios, 8 came out as `routine_checkup`. No scenario tests `urgent_consultation`.
- **Five care levels** (`emergency`, `prompt_consultation`, ...), not the four agreed outputs.
- **Concern-score points have no stated source.**
- **Diet engine ignores the diet rule table:** limits are hard-coded, no rule ids, no kidney disease, allergy or pregnancy exclusions. Food values are labelled estimates, not IFCT.
- **Imputation leakage:** median filling happens before the train/test split (`src/models/data_prep.py`).
- **ML estimate needs `cp`, `ca`, `thal` and other clinical fields** that the questionnaire does not ask.
- **Report inconsistency:** specificity appears as both 31/31 and 30/30. The 100% emergency recall is on scenarios written alongside the rules, so it shows consistency only.

## Tests
- Run without extra packages: diet engine 5/5 and evaluation suite 2/2 passed.
- Not run: API, ML, food database and triage tests (need `pytest`, `numpy` and others).
- No UCI data or trained model in `data/`.
