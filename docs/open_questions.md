# Open questions and gaps

## For the team
1. Where is the phase 1-8 code, the notebook and the UCI files?
2. What are the dates: mentor demo, progress update, final submission, target conference?
3. Can the supervisor arrange a doctor or dietitian reviewer?
4. Is ethics approval needed for any planned user feedback?
5. Who takes P1 to P4?

## To verify
- Dinh et al. 2019: which variables count as "no lab" and how CVD is labelled.
- NHANES: licence, survey cycles, variables, and that heart disease is self-reported. One-time survey, so treatment may change values after diagnosis (reverse causation).
- UCI chest-pain coding claim (see literature notes).
- ICMR-NIN 2024 salt and fat limits: read the [official document](https://nin.res.in/dietaryguidelines/pdfjs/locale/DGI_2024.pdf). `UNVERIFIED` until then.
- IFCT 2017 licence and a usable machine-readable copy.

## Housekeeping
- `CLAUDE.md` sits outside the repository, in the parent folder. Copy it in if the team should share it.

## Red-flag rules (need clinician review)
- UK source. Is there suitable Indian guidance? Confirm the emergency number to show (112 is `UNVERIFIED`).
- NHS chest pain page was due for review on 08 Aug 2026.
- NHS lists chest pain with sickness as 999 on one page and 111 on another; the rules use 999.
- UC-01 and UC-06 are raised above the NHS advice.
- Should "not sure" on an emergency sign give emergency advice instead of urgent (D7)?
- Children are out of scope. The app must say so and ask age first.
- Signs not yet covered: other stroke symptoms (vision loss, severe headache, dizziness).

## Concern rules (need review)
- Mapping risk factors to `routine_checkup` is `UNVERIFIED`. It is very sensitive, so few adults will get `self_monitor`.
- The 40 to 74 check age is a UK programme; find an Indian equivalent. NHS page was due for review on 14 Aug 2026.
- The NHS Health Check excludes people with known conditions, who get other regular check-ups.
