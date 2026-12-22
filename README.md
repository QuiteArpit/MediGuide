# MediGuide

A modular symptom-based screening and diet guidance system. Cardiovascular disease first.
B.Tech CSE final year project.

**This is a screening aid. It does not diagnose.** For any health concern, consult a healthcare professional.

## Status
Red-flag rules, concern rules and the screening API work; 22 unit tests pass (Python 3.12). Rules not clinically reviewed. Diet, ML and demo page are not built.

Run from this folder:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m unittest
.venv\Scripts\python -m uvicorn src.api.app:app
```

Then open http://localhost:8000/docs to try it.

## Layout
| Path | Holds |
|---|---|
| `src/screening/` | Red-flag rules engine, triage, explanations |
| `src/diet/` | Risk factor to nutrient limits to food scoring |
| `src/models/` | ML training and `predict.py` (comparison estimate only) |
| `src/api/` | FastAPI app and demo page |
| `rules/` | Triage and diet rules as data, each with ID and source |
| `data/` | `raw/` and `processed/` are not committed; `food/` for food tables |
| `tests/` | Unit tests and reviewed scenarios |
| `notebooks/` | Experiments |
| `paper/` | LaTeX paper |
| `docs/` | [Plan](docs/plan.md), [literature](docs/literature.md), [decisions](docs/decisions.md), [open questions](docs/open_questions.md) |

Background: [MediGuide_Ideation.md](docs/MediGuide_Ideation.md).
