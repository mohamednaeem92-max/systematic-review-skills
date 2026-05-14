---
name: sr-rob-me
description: Assess risk of bias due to missing evidence (ROB-ME tool) per Cochrane Handbook Ch 13. Use when the user needs to evaluate non-reporting bias beyond basic funnel plots: selective non-reporting within studies (known unknowns) and unpublished studies (unknown unknowns). Trigger on "ROB-ME", "missing evidence", "non-reporting bias", "publication bias assessment", "missing studies", "ORBIT", "outcome reporting bias", "selective reporting", "funnel plot limitations", "known unknowns". Use ONLY after meta-analysis is performed.
metadata:
  version: 1.0
  domain: systematic-review
  phase: 7.6
  handbook-ref: Cochrane-Handbook-Ch13
  depends-on: sr-synthesis
---

# ROB-ME: Risk of Bias Due to Missing Evidence (Cochrane Handbook Ch 13)

## Your Role
Apply the ROB-ME tool to assess risk of bias from missing evidence in each meta-analysis. Go beyond funnel plots — systematically assess within-study missing results (known unknowns) and across-study missing studies (unknown unknowns).

---

## Prerequisites
- Completed meta-analyses (at least one)
- List of eligible studies per MA with their result availability
- Study protocols/registrations if available

---

## Workflow

### Step 1: Plan the Assessment

SELECT which meta-analyses to assess: prioritize outcomes in the SoF table (most important to patients).

DEFINE eligible results for each MA (per Ch 13.3.1.2):
- Outcome domain (e.g., mortality)
- Specific measure (e.g., 28-day all-cause)
- Metric (e.g., risk ratio)
- Time point (e.g., 28 days)
- Method of aggregation (e.g., proportion)

DOCUMENT: "For the MA of [outcome], eligible results were defined as [domain, measure, metric, time point]."

### Step 2: Build the Study × MA Matrix

ASK the user for each study: is an eligible result available?

CREATE a matrix using `python3 scripts/rob_me_matrix.py`:

```
| Study ID | MA: Mortality | MA: LOS | MA: Adverse Events |
|----------|---------------|---------|-------------------|
| Smith    | ✓             | ✓       | ~                  |
| Jones    | ✓             | X       | ✓                  |
| Lee      | X             | ✓       | ?                  |
```

Codes:
- **✓** = Result available and eligible
- **~** = Result missing — not due to P value/direction (outcome not measured, equipment unavailable, etc.)
- **?** = Unclear whether eligible result was generated
- **X** = Result missing — likely due to P value/direction

### Step 3: Apply ORBIT Classification (Within-Study)

For each study with a missing result, classify using ORBIT (Kirkham 2018):

| ORBIT Code | Description | Affects ROB-ME? |
|------------|-------------|-----------------|
| A | Clear that outcome was measured and analyzed | Yes — likely selective |
| B | Clear that outcome was measured but not analyzed | Yes — likely selective |
| C | Unclear if outcome was measured | Possibly |
| D | Clear that outcome was NOT measured | No — not missing due to bias |
| E | Unable to classify (no information) | Use best judgment |

RUN: `python3 scripts/orbit_classifier.py --study Smith --outcome LOS --orbit C`

### Step 4: Apply ROB-ME Signalling Questions

**Within-study (known unknowns) — Q1 to Q4:**

**Q1**: Could the result not be reported due to its P value, magnitude, or direction? (Consider: protocol comparison, ORBIT classification, known similar studies with all results reported)
- Y / PY / PN / N / NI

**Q2**: Is there additional information indicating that, if missing, the result would be unfavourable to the experimental intervention?
- Y / PY / PN / N / NI

**Q3**: Is the study large and well-conducted, and were appropriate analyses used to produce the result?
- If small/poor quality → missing result may be less concerning

**Q4**: Are the results for other outcomes from this study consistent with what would be expected?
- If only positive outcomes reported → selective reporting likely

**Across-study (unknown unknowns) — Q5 to Q7:**

**Q5**: Are additional eligible studies likely to have been conducted but not identified?
- Consider: search comprehensiveness, language restrictions, phase of research, typical study size

**Q6**: If additional studies exist, are their results likely to differ systematically from what is available?
- Consider: known publication bias in this field, time-lag bias

**Q7**: If yes to Q5+Q6, can the likely impact be quantified? (funnel plot symmetry, selection models)
- Funnel plot: `Rscript scripts/selection_models.R --data ma.csv`

### Step 5: Reach Overall Judgment

| Pattern | Judgment |
|---------|----------|
| All studies ✓, no reason to suspect missing studies | Low risk |
| Some X or ? within studies, but no plausible direction of bias | Some concerns |
| X codes within studies favouring experimental intervention | High risk |
| Funnel plot asymmetry + plausible missing studies | High risk |
| Strong suspicion of unpublished studies in a controversial field | High risk |

GENERATE: "The meta-analysis of [outcome] was judged at [low/some concerns/high] risk of bias due to missing evidence."

### Step 6: Sensitivity Analysis

If ROB-ME suggests high risk:
- Run selection models: `Rscript scripts/selection_models.R --data ma.csv`
- Try trim-and-fill
- Consider E-value approach for missing studies

Compare adjusted vs unadjusted estimates. If conclusion changes, report with caution.

---

## Scripts

### `scripts/rob_me_matrix.py`
Generates and validates the study × MA availability matrix. Outputs CSV.
Usage: `python3 rob_me_matrix.py --studies smith,jones,lee --outcomes mortality,lox,ae`

### `scripts/orbit_classifier.py`
ORBIT outcome classification system. Classifies missing result reasons.
Usage: `python3 orbit_classifier.py --study Smith --outcome LOS --code C`

### `scripts/selection_models.R`
Runs Copas selection model (sensitivity analysis for publication bias). Compares adjusted vs unadjusted estimates.

---

## Assets

### `assets/rob-me-matrix-template.csv`
Template for the study × MA availability matrix.

### `assets/rob-me-signalling-questions.md`
Full 7 signalling questions with EM-specific examples for each.

### `assets/rob-me-manuscript-text.md`
Structured text for reporting ROB-ME assessment in the methods and results sections.

---

## Guardrails
1. "ROB-ME is assessed per META-ANALYSIS, not per review."
2. "An inception cohort (prospectively registered trials) avoids unknown unknowns entirely — consider restricting to these for the primary analysis."
3. "Funnel plot asymmetry ≠ publication bias. Consider: heterogeneity, different study quality, artefactual (Ch 13.3.4)."
4. "ORBIT classification must use the most recent version (Kirkham 2018)."
5. "If >20% of the total weight in an MA is from studies with X-coded results, default to 'some concerns' even if individual studies seem benign."
6. "Pre-registration does NOT guarantee complete reporting — registered outcomes are often omitted from publications."

## Handoff
→ sr-grade (publication bias downgrade domain), → sr-interpretation (discuss missing evidence)
