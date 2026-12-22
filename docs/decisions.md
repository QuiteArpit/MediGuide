# Decision log

Status is Proposed until the team agrees.

| ID | Status | Decision | Options | Reason |
|---|---|---|---|---|
| D1 | Proposed | Main ML study on NHANES; UCI only as demo baseline | UCI only; NHANES; LASI | UCI is too small and test-based. NHANES has questionnaire and lab data. Not Indian |
| D2 | Proposed | Contributions: input tiers, missing answers, traceable Indian diet | Prediction accuracy; triage ML | Accuracy on UCI is not new; urgency has no labels |
| D3 | Proposed | Rules stored as data with ID and source | Rules hard-coded in Python | Reviewable and traceable |
| D4 | Proposed | Simple module router for future diseases | Master ML model | No data to train a master model |
| D5 | Proposed | One page served by FastAPI | React or similar | Less to build and defend |
| D6 | Agreed 22 Dec 2026 | Start fresh | Recover old work; rebuild | Team's choice |
| D7 | Proposed | Missing answer counts as "not sure"; an emergency sign that cannot be ruled out gives at least `urgent_consultation` | Treat as no; treat as emergency | "No" is unsafe; "emergency" would fire on every skipped question |
| D8 | Proposed | Red-flag rules from NHS pages; where pages differ, take the stricter level | NHS; other guidance | Public, dated, checkable. UK guidance, not Indian |
| D9 | Proposed | No numeric concern score: any sourced sign, risk factor or unsure answer gives `routine_checkup` | Weighted score; listed rules | No sourced weights or cut-offs exist for these questions |
