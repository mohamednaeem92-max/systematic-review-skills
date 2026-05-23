# Skill: Diagnostic Test Accuracy Reviews (sr-diagnostic)

## Phase
Phase 7b (Specialized Synthesis)

## Purpose
Conduct systematic reviews of diagnostic test accuracy (DTA) studies using QUADAS-2 for quality assessment and bivariate/hierarchical models for meta-analysis.

## When to Use This Skill
- Your PICO question involves diagnostic accuracy (sensitivity/specificity)
- You need to evaluate how well a test identifies a target condition
- Comparing multiple diagnostic tests or strategies
- Evaluating index tests against reference standards

## Cochrane Handbook Alignment
- **Chapter 10**: Analysing data and undertaking meta-analysis (Section 10.5)
- **Chapter 11**: Synthesizing results when meta-analysis is not possible
- **Cochrane DTA Handbook**: Complete guidance for DTA reviews

## Core Methodology

### 1. Question Formulation for DTA
```
P: Population (patients suspected of having target condition)
I: Index test (diagnostic test being evaluated)
R: Reference standard (gold standard for comparison)
O: Outcomes (sensitivity, specificity, predictive values, likelihood ratios)
```

### 2. Search Strategy Considerations
- No methodological filters for DTA (unlike RCTs)
- Search by condition AND test name/synonyms
- Include terms for sensitivity/specificity/accuracy
- Consider searching test manufacturer databases

### 3. Study Selection Criteria
**Include:**
- Cross-sectional studies with concurrent reference standard
- Case-control studies (with caution for spectrum bias)
- Cohort studies with appropriate reference standard

**Exclude:**
- Case reports/case series (<10 patients)
- Studies without clear reference standard
- Studies with inappropriate patient selection

### 4. Data Extraction Template
Extract for each study:
- Study characteristics (design, setting, population)
- Index test details (threshold, operator, equipment)
- Reference standard details
- 2×2 contingency table data:
  - True positives (TP)
  - False positives (FP)
  - False negatives (FN)
  - True negatives (TN)
- Threshold information (continuous vs dichotomous)

### 5. Quality Assessment: QUADAS-2

#### Domain 1: Patient Selection
**Signaling Questions:**
- Was a consecutive/random sample enrolled?
- Was case-control design avoided?
- Did study avoid inappropriate exclusions?

**Risk of Bias Concerns:**
- Case-control designs (high risk)
- Inappropriate exclusion criteria
- Non-consecutive enrollment

#### Domain 2: Index Test
**Signaling Questions:**
- Were test results interpreted blinded to reference standard?
- Was test threshold pre-specified?

**Risk of Bias Concerns:**
- Lack of blinding
- Post-hoc threshold optimization
- Different test procedures than intended use

#### Domain 3: Reference Standard
**Signaling Questions:**
- Is reference standard likely to correctly classify target condition?
- Were reference standard results interpreted blinded to index test?

**Risk of Bias Concerns:**
- Imperfect reference standard
- Lack of blinding
- Composite reference standards

#### Domain 4: Flow and Timing
**Signaling Questions:**
- Was there appropriate interval between index test and reference standard?
- Did all patients receive same reference standard?
- Were all patients included in analysis?

**Risk of Bias Concerns:**
- Long delays between tests
- Differential verification
- Missing data/exclusions from analysis

#### Applicability Concerns
Rate concerns (HIGH/UNCLEAR/LOW) for:
- Patient selection matching review question
- Index test matching review question
- Reference standard matching target condition definition

### 6. Statistical Analysis

#### Single Test Meta-Analysis
**Bivariate Random-Effects Model:**
```R
# Using mada package
library(mada)

# Create reitsma object
data <- reitsma(TP = tp, FP = fp, FN = fn, TN = tn, 
                data = dta_data)

# Fit bivariate model
model <- reitsma(data)
summary(model)

# Extract pooled estimates
pooled_sens <- model$sensitivity
pooled_spec <- model$specificity

# Forest plots
forest(data, model = "HSROC")
```

**Hierarchical Summary ROC (HSROC):**
```R
library(mvmeta)

# Prepare data
dta_data$logit_sens <- log(dta_data$TP/(dta_data$FN+0.5))
dta_data$logit_spec <- log(dta_data$TN/(dta_data$FP+0.5))

# Fit HSROC model
hsroc_model <- mvmeta(cbind(logit_sens, logit_spec), 
                      data = dta_data, 
                      method = "reml")
```

#### Multiple Threshold Studies
- Use hierarchical models accounting for threshold effects
- Report SROC curve rather than single point estimate
- Consider threshold-specific subgroup analysis

#### Comparison of Tests
**Indirect Comparison:**
- Separate meta-analyses for each test
- Compare confidence regions graphically
- Test for subgroup differences

**Direct Comparison (within-study):**
- Paired analyses required
- Account for correlation between tests
- Use generalized linear mixed models

### 7. Heterogeneity Investigation

**Sources of Heterogeneity:**
- Patient spectrum (age, severity, comorbidities)
- Test execution (operator expertise, equipment)
- Threshold variations
- Reference standard differences
- Study quality

**Meta-regression Covariates:**
```R
# Example meta-regression
model_reg <- reitsma(data, 
                     covariates = ~ age + severity + blinding)
```

### 8. Presentation of Results

#### Required Elements:
1. **PRISMA-DTA Flow Diagram**
2. **QUADAS-2 Risk of Bias Summary**
   - Traffic light plot
   - Weighted bar chart
3. **Forest Plots**
   - Sensitivity forest plot
   - Specificity forest plot
4. **SROC Curve**
   - With 95% confidence and prediction regions
5. **Fagan Nomogram** (for clinical application)

#### Reporting Metrics:
- Pooled sensitivity (95% CI)
- Pooled specificity (95% CI)
- Positive likelihood ratio (+LR)
- Negative likelihood ratio (-LR)
- Diagnostic odds ratio (DOR)
- Area under SROC curve (AUC)

### 9. Interpretation Framework

#### Clinical Utility Assessment:
1. **Pre-test probability** → **Post-test probability**
2. Consider test-treatment thresholds
3. Evaluate impact on patient outcomes
4. Assess resource implications

#### GRADE for DTA:
Adapt GRADE approach for diagnostic evidence:
- Risk of bias (QUADAS-2 domains)
- Inconsistency (heterogeneity)
- Indirectness (population/test/references)
- Imprecision (confidence intervals)
- Publication bias (funnel plot asymmetry)

## Decision Rules

### When NOT to Pool:
- Different index tests without direct comparisons
- Different reference standards affecting accuracy
- High heterogeneity unexplained by subgroups
- <3 studies available

### Threshold Handling:
- **Single threshold**: Pool sensitivity/specificity
- **Multiple thresholds**: Use HSROC, report curve
- **Continuous tests**: Consider individual patient data

### Special Situations:

#### Zero Cells in 2×2 Tables:
- Add 0.5 continuity correction
- Use exact methods for small studies
- Consider Bayesian approaches

#### Partial Verification:
- Sensitivity analysis excluding partially verified
- Use correction formulas if verification probabilities known
- Clearly report as limitation

#### Incorporation Bias:
- Index test part of reference standard
- Analyze separately or exclude
- Rate high risk of bias

## Scripts Available

### `quadas2_assess.py`
Interactive QUADAS-2 assessment tool
```bash
python quadas2_assess.py --input studies.csv --output rob_summary.json
```

### `dta_meta_analysis.R`
Complete DTA meta-analysis pipeline
```R
source("dta_meta_analysis.R")
dta_pipeline(data_file = "dta_data.csv",
             output_dir = "results/")
```

### `sroc_plotter.R`
Generate publication-quality SROC curves
```R
source("sroc_plotter.R")
plot_sroc(model_object, 
          show_prediction = TRUE,
          output_file = "sroc_curve.png")
```

## Templates

### Data Extraction Form
See: `assets/dta-extraction-template.xlsx`

### QUADAS-2 Assessment Sheet
See: `assets/quadas2-assessment.xlsx`

### Protocol Template Section
See: `assets/dta-protocol-section.md`

## Common Pitfalls

1. **Threshold Effect Ignored**: Always assess for threshold heterogeneity
2. **Spectrum Bias**: Ensure representative patient population
3. **Incorporation Bias**: Index test shouldn't influence reference standard
4. **Partial Verification**: All patients should receive reference standard
5. **Over-interpreting AUC**: Focus on clinically relevant thresholds
6. **Ignoring Prevalence**: PPV/NPV depend on disease prevalence

## Quality Checklist

Before completing DTA review:
- [ ] QUADAS-2 completed for all studies
- [ ] Appropriate model selected (bivariate vs HSROC)
- [ ] Threshold effects investigated
- [ ] Heterogeneity explored via meta-regression
- [ ] SROC curve with confidence/prediction regions
- [ ] Clinical utility discussed (Fagan nomogram)
- [ ] GRADE assessment completed
- [ ] PRISMA-DTA checklist followed

## References

1. Cochrane Handbook Chapter 10 & 11
2. Cochrane DTA Methods Group Guidance
3. QUADAS-2: Whiting et al. Ann Intern Med 2011
4. PRISMA-DTA: McInnes et al. BMJ 2018
5. Bivariate model: Reitsma et al. Stat Med 2005
6. HSROC: Rutter & Gatsonis. Biostatistics 2001

## Related Skills
- sr-screening: Study selection process
- sr-extraction: Data extraction methodology
- sr-rob: General risk of bias principles
- sr-synthesis: Meta-analysis fundamentals
- sr-grade: Certainty assessment
