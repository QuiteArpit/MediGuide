# MediGuide: Initial Ideation and Agent Handoff

**Full working title:** MediGuide: A Modular Symptom-Based Disease Screening and Personalized Diet Recommendation System
**Type:** B.Tech CSE Final Year Project, 4-member team
**Snapshot date:** 22 December 2026
**Status:** Ideation and scaffolding. **Nothing here is finalized.**

---

## 0. Instructions for the AI agent

1. Treat every idea below as a starting point that can be questioned, improved or replaced.
2. The exception is the **safety rules in section 4**. Do not weaken them.
3. This file records the team's thinking. It is not a verified description of the code. **Inspect the repository first** and report any mismatch.
4. Before writing code, reply with: your understanding, what exists, gaps or risks, and a proposed next step.
5. Work on one task at a time and wait for confirmation before the next.
6. Never invent datasets, medical thresholds, metrics or citations. Mark unsourced medical rules as `UNVERIFIED`.
7. Items marked **[Proposal]** were added while preparing this handoff and have not been agreed by the team.

## 1. The idea

A user enters symptoms and basic health information. The system returns:

- a screening concern level,
- a care recommendation, and
- an explanation of why.

For users **already diagnosed** with heart disease, it also offers dietary guidance, food-quantity advice and answers to food questions.

The first version covers **cardiovascular disease only**. The design should be modular so that diabetes and respiratory conditions can be added later.

It is a screening and guidance aid, **not a diagnostic tool**.

## 2. Care outputs

| Code | Meaning |
|---|---|
| `emergency_care_now` | Emergency signs present |
| `urgent_consultation` | See a professional promptly |
| `routine_checkup` | Arrange a normal check-up |
| `self_monitor` | Watch symptoms and recheck |

## 3. Current architecture direction

```
User input
  -> Red-flag rule engine      (overrides everything below)
  -> Concern-score model       (rule-based triage)
  -> Explanation templates
  -> Result
       + "Comparative ML Estimate" (shown separately, never changes triage)

Diagnosed heart patients -> Diet engine -> guidance and food answers
```

- **Backend:** Python with FastAPI, source under `src/`.
- **ML integration point:** `src/models/predict.py`.
- **Two-tier heart model:**
  - Tier A uses questionnaire inputs only.
  - Tier B is for users who also have lab or test reports.
- **Metrics to optimise first:** balanced accuracy and F1.

## 4. Safety rules

- Never claim to diagnose.
- Use wording such as "possible condition", "possible cardiovascular concern", "screening concern", "screening recommendation" and "consult a healthcare professional".
- Emergency symptoms always trigger emergency-care advice.
- Red flags override the concern score, and ML never overrides rule-based triage.
- No medicine names or dosage recommendations.

## 5. Data

| Source | Intended use |
|---|---|
| UCI Heart Disease | ML baseline |
| IFCT 2017 | Indian food composition |
| USDA FoodData Central | Additional food composition |
| Kaggle Disease Symptom Prediction | Symptom data |
| Open Food Facts (**API**, not the full dump) | Packaged food lookup |

The UCI heart files have been downloaded locally (`.names` and 4 `.data` files).

## 6. Progress so far

**Phase 1, foundation:** reported complete. Its tasks were the project charter, repository structure, datasets, dataset inventory, questionnaire, red-flag triage rules, heart-diet rules and 30–50 test scenarios.

**Phase 2, knowledge base and screening logic:** planned as the final questionnaire, symptom dictionary, red-flag engine, concern-score model, explanation templates, 50+ test cases, Python code, unit tests and a phase report.

**Phases 1–8:** reported as implemented, covering rules, triage engine, diet engine, evaluation suite and FastAPI backend. The agent should verify this against the code.

**Last known work item:** `notebooks/02_mentor_demo_model.ipynb` (Colab), comparing Logistic Regression, Random Forest and Gradient Boosting on UCI Cleveland.

**Also requested:** the professor asked for a research paper. An initial progress update in LaTeX (`.tex`) was wanted.

## 7. Ideas still open

- One model per disease, with a master model on top. The architecture is still under discussion.
- Expansion to diabetes and respiratory conditions.

## 8. Risks to examine [Proposal]

- **UCI limits:** the data is old, small and not from an Indian population. Do not present its scores as real-world clinical performance.
- **Label mismatch:** UCI labels indicate heart disease status, not urgency. It cannot validate the triage levels.
- **Tier A inputs:** several UCI features need clinical tests. Self-reported answers may not match clinician-recorded values such as chest pain type.
- **Missing values:** check all four UCI files before combining them.
- **Leakage:** fit imputation and scaling inside cross-validation folds.
- **Symptom dataset:** check how the Kaggle data was produced before relying on it, as it may be synthetic.
- **Missed emergencies:** test red-flag rules separately, and treat any missed emergency case as a release blocker.
- **Medical review:** have triage and diet rules checked against published guidelines and, if possible, by a clinician.

## 9. Possible improvements [Proposal]

- Instead of a master ML model, start with a simple router that runs each disease module and reports the most urgent result.
- Give every rule an ID and a source, so each explanation can be traced.
- Report recall (sensitivity), specificity and a confusion matrix alongside balanced accuracy and F1.
- Treat missing or "not sure" answers explicitly, never as "no".
- Check allergies, kidney disease, diabetes and pregnancy before giving diet advice, and refer such cases to a professional.

## 10. Suggested first task for the agent [Proposal]

1. Audit the repository against sections 3–6.
2. List what is complete, partial, missing or untested.
3. Run the existing tests and report the results.
4. Recommend the three most valuable next improvements, then wait for approval.
