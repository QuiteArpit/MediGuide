# Audit, direction and plan (22 Dec 2026)

Everything here is a proposal until the team approves it.

## 1. Audit

| Item | Reported | Found in `D:\FYP` |
|---|---|---|
| Phase 1 documents, rules, test scenarios | Complete | Missing |
| Triage engine, diet engine, evaluation suite, FastAPI (phases 1-8) | Implemented | Missing |
| `notebooks/02_mentor_demo_model.ipynb` | In progress (Colab) | Missing |
| UCI heart files | Downloaded | Missing |
| LaTeX progress update | Wanted | Missing |

The folder held only `CLAUDE.md` and `MediGuide_Ideation.md`. No tests could be run. The work may be on another machine, Colab or a repository. **Find it before rebuilding.**
This machine also has no working Python (only the Microsoft Store alias) and no `pdflatex` on PATH.

## 2. Gaps, ranked by risk

1. **No code available.** Recover it or plan to write it again.
2. **No sourced medical rules.** Red-flag and diet rules need published sources before they are coded.
3. **Weak novelty.** See [literature.md](literature.md). Heart prediction plus diet advice is not new.
4. **UCI cannot support the product.** It is small and old, and many features need clinical tests that a user cannot answer.
5. **No labels for urgency.** Triage accuracy cannot be measured from any listed dataset. A clinician review is the only real check.
6. **No clinician or dietitian reviewer identified.** Ask the supervisor early.
7. **Ethics approval** is needed before any user study or real-person data.
8. **Deadline unknown.** The plan below has order but no dates.

## 3. Recommended direction

**Story:** "What can a screening tool safely do with only what the user can actually tell it?"

| # | Contribution | Experiment | Strength |
|---|---|---|---|
| 1 | Input-availability tiers on NHANES: T0 self-report, T1 adds home measurements (blood pressure, waist, weight), T2 adds lab values | Ablation by feature group; sensitivity, specificity, calibration | Moderate. A 2019 study already compared lab against no-lab |
| 2 | Missing and "not sure" answers | Remove answers at increasing rates; measure model loss and whether the rule layer still catches emergencies | Moderate. Least covered in the quick search |
| 3 | Traceable diet rules over Indian foods | Constraint violation rate, traceability coverage, expert review | Moderate. Engineering plus evaluation |

Safety-first rules are a design requirement, not a claimed contribution.
None of these is proven novel. Together they make a credible system-and-study paper for a student or applied conference.

### Architecture (unchanged in shape)

```
answers (yes / no / not sure)
  -> red-flag rules            -> emergency_care_now (stop here)
  -> concern-score rules       -> urgent_consultation / routine_checkup / self_monitor
  -> explanation (rule IDs and sources)
  -> [separate panel] comparative ML estimate, only if required inputs exist
diagnosed heart patient -> exclusions -> nutrient limits -> food scoring -> portions -> explanation
```

- Keep rules as data files in `rules/`, so a reviewer can read them without reading Python.
- UI: one simple page served by FastAPI. No separate frontend framework unless someone wants to own it.
- Other diseases: give each module the same interface and report the most urgent result. No master model.

## 4. Demo target

1. Emergency case: chest pain answers produce emergency advice immediately.
2. Ordinary case: questionnaire gives a concern level with reasons that cite rule IDs.
3. Same case with lab values: the separate ML estimate appears or changes; triage does not.
4. Diagnosed patient: Indian food suggestions, each traceable to a limit and a food table entry.

## 5. Tasks for four people

| Owner | Work | Paper section |
|---|---|---|
| P1 Safety and triage | Source rules, rules engine, scenarios including vague ones | Method (triage), ethics |
| P2 Data and ML | NHANES variable map, tiers, ablation, calibration, `predict.py` | Data, experiments |
| P3 Diet | Guideline limits, IFCT table, scoring, violation metric | Method (diet), diet results |
| P4 API, UI, integration | FastAPI, demo page, tests, repository | System, introduction |

Everyone reads three or four papers for related work.

## 6. Order of work

| Milestone | Done when |
|---|---|
| M0 Setup | Old code found or written off; git repository; Python installed |
| M1 Evidence | Full literature table; each rule has a source; NHANES variables checked |
| M2 Thin slice | One case runs end to end: answers, rules, API, page, tests |
| M3 Depth | Full rules, diet engine, ML tiers |
| M4 Evaluate | All three experiments run; reviewer feedback if available |
| M5 Finish | Paper, demo, viva notes |

M1 work by different people can run in parallel. Do M2 before polishing any one part.
