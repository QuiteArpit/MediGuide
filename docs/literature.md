# Literature notes (quick search, 22 Dec 2026)

A short search, not a review. **"Read" below means an agent read part or all of the page. A team member must read each paper before citing it.**

| Paper | Data / method | Diet | Evaluation | Limitation | Checked |
|---|---|---|---|---|---|
| [Dinh et al. 2019, BMC Med Inform Decis Mak](https://link.springer.com/article/10.1186/s12911-019-0918-5) | NHANES; with and without lab variables | No | CVD AU-ROC 83.1% without lab, 83.9% with | "No lab" is not the same as self-report only (to confirm) | Search summary only; page needed login |
| [Dindukurthi et al. 2026, Frontiers in AI](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1808444/full) | Knowledge graph over IFCT 2017, LLM formats meal plan | Yes, Indian | 20 profiles; anaemia, hypertension, diabetes | No heart disease prediction; no clinical validation | Read in part |
| [Pattabhi 2026, arXiv preprint](https://arxiv.org/abs/2611.33248) | Claims UCI chest-pain codes are reversed against their documentation | No | Reproduces older published coefficients | Not peer reviewed | Read in part |
| [Hybrid safety architecture, medRxiv 2026](https://www.medrxiv.org/content/10.64898/2026.04.21.26349781v1.full.pdf) | Rules plus classifier on 120 vignettes | No | Under-triage 3.3% | Preprint; result reflects rule coverage | Search summary only |
| [Online symptom checkers and red flags](https://pmc.ncbi.nlm.nih.gov/articles/PMC12486864/) | Vignette evaluation | No | Many red flags not sought | Details unread | Search summary only |
| [Systematic review 2024, Discover AI](https://link.springer.com/article/10.1007/s44163-024-00181-w) | Review: heart ML plus dietary therapy | Yes | Review | Unread | Title and summary only |

## What this means
- **A, lab versus no lab:** already studied. Only worth claiming with a stricter self-report tier and missing-answer analysis.
- **B, traceable Indian diet:** close prior work exists for other conditions. Heart-specific, rule-traceable mapping may still be a gap.
- **C, safety-first hybrid:** the design is common. Testing with incomplete answers was not found in one search, which does not show it is absent.
- **UCI chest pain:** check the coding against the raw files before using or explaining that feature.

## Still to search
Incomplete-information triage; heart-specific diet recommenders using IFCT; NHANES self-report-only CVD models; India data (LASI).
