# Skill: Individual Participant Data Meta-Analysis (sr-ipd)

## Phase
Phase 7d (Advanced Synthesis - IPD)

## Purpose
Conduct meta-analyses using individual participant data (IPD) obtained directly from original researchers, enabling more precise and flexible analyses than aggregate data meta-analysis.

## When to Use This Skill
- Need for standardized definitions across studies
- Time-to-event outcomes requiring patient-level censoring
- Subgroup analyses at patient level
- Investigating effect modifiers with adequate power
- Validating or updating prediction models
- Complex statistical modeling not possible with aggregate data
- Resolving inconsistencies in published results

**Resource Requirements:**
- Significant time (often 2-5 years)
- Dedicated project management
- Statistical expertise
- Legal/data sharing agreements
- Funding for coordination

**NOT appropriate when:**
- Only aggregate data needed for question
- Insufficient resources for IPD collection
- Studies unwilling/unable to share data
- Urgent timeline (<1 year)

## Cochrane Handbook Alignment
- **Chapter 11**: Section 11.6 - Individual participant data
- **Cochrane IPD Methods Group**: Specialized guidance
- **PRISMA-IPD**: Reporting guidelines

## Core Methodology

### 1. Study Designs for IPD

#### Two-Stage Approach
**Stage 1:** Analyze each study separately
```R
# Within-study analysis
study_results <- lapply(studies, function(s) {
  coxph(Surv(time, event) ~ treatment + covariates, 
        data = s)
})

# Extract estimates and SEs
estimates <- sapply(study_results, coef)
ses <- sapply(study_results, function(x) sqrt(diag(vcov(x))))
```

**Stage 2:** Meta-analyze study estimates
```R
library(metafor)

# Random-effects meta-analysis
rma_model <- rma(yi = estimates, 
                 sei = ses, 
                 method = "REML")
```

**Advantages:**
- Familiar methodology
- Study heterogeneity visible
- Computationally simpler
- Handles different model specifications

#### One-Stage Approach
Fit single model to all IPD simultaneously:
```R
library(lme4)

# Mixed effects model with random study intercept
glmer(event ~ treatment + (1|study), 
      family = binomial, 
      data = ipd_combined)

# Or random treatment effects
glmer(event ~ treatment + (treatment|study), 
      family = binomial, 
      data = ipd_combined)
```

**Advantages:**
- More statistically rigorous
- Better for rare events
- Properly accounts for clustering
- Flexible modeling of interactions

**Disadvantages:**
- Computationally intensive
- Requires convergence
- More complex interpretation

### 2. Data Collection Process

#### Step 1: Identify Studies
- Systematic review to identify all eligible studies
- Create comprehensive study inventory
- Note publication status and contact information

#### Step 2: Contact Investigators
```
Initial contact package:
- Invitation letter explaining IPD project
- Protocol synopsis
- Data sharing agreement template
- Timeline and expectations
- Benefits of participation (co-authorship, etc.)
```

#### Step 3: Track Responses
```
Status categories:
- Agreed, data sent ✓
- Agreed, pending data
- Considering
- Declined (record reason)
- Unable to locate investigators
- Study data no longer available
```

#### Step 4: Data Receipt & Management
- Secure file transfer
- Data inventory checklist
- Storage in secure repository
- Version control

### 3. Data Harmonization

#### Variable Mapping
```
Original Study Variables → Common Data Model
─────────────────────────────────────────────
Study_A.age → age_years
Study_B.age_at_enrollment → age_years
Study_C.patient_age → age_years

Study_A.sex → sex_binary (M/F)
Study_B.gender → sex_binary (M/F)
Study_C.Sex_MF → sex_binary (M/F)
```

#### Standardization Issues:
- **Units**: mg/dL vs mmol/L, pounds vs kg
- **Categories**: Different cut-points for continuous variables
- **Coding**: 0/1 vs 1/2 vs M/F for binary variables
- **Dates**: Different formats, time zones
- **Missing data**: Different codes (-999, NA, NULL)

#### Harmonization Script Example:
```R
harmonize_data <- function(raw_data, study_id) {
  # Standardize variable names
  names(raw_data) <- tolower(names(raw_data))
  
  # Convert units
  if(study_id == "STUDY_A") {
    raw_data$cholesterol_mmol <- raw_data$chol_mgdl / 18.018
  }
  
  # Recode categorical variables
  raw_data$sex <- recode(raw_data$gender, 
                         "Male" = "M", 
                         "Female" = "F")
  
  # Handle missing values
  raw_data[raw_data == -999] <- NA
  
  return(raw_data)
}
```

### 4. Quality Assessment

#### Study-Level Checks:
```R
# Check data completeness
completeness_check <- function(data) {
  list(
    total_records = nrow(data),
    missing_outcome = sum(is.na(data$outcome)),
    missing_treatment = sum(is.na(data$treatment)),
    duplicate_ids = sum(duplicated(data$patient_id))
  )
}

# Check randomization balance
table(data$treatment, data$study, useNA = "ifany")

# Verify against published data
aggregate(outcome ~ treatment, data = study_data, 
          FUN = function(x) c(mean=mean(x), sd=sd(x)))
```

#### Discrepancy Resolution:
1. Query originating investigators
2. Compare with published reports
3. Document all changes
4. Version control for corrections

### 5. Statistical Analysis

#### Time-to-Event Outcomes:
```R
# One-stage Cox model with stratification
coxph(Surv(time, event) ~ treatment + strata(study), 
      data = ipd)

# With random effects
coxme(Surv(time, event) ~ treatment + (1|study), 
      data = ipd)

# Check proportional hazards
cox.zph(model)
```

#### Binary Outcomes:
```R
# One-stage logistic regression
glmer(event ~ treatment + (1|study), 
      family = binomial, 
      data = ipd)

# With interaction for subgroup
glmer(event ~ treatment * subgroup + (1|study), 
      family = binomial, 
      data = ipd)
```

#### Continuous Outcomes:
```R
# Linear mixed model
lmer(outcome ~ treatment + baseline_score + (1|study), 
     data = ipd)
```

#### Subgroup Analyses (Key IPD Advantage):
```R
# Test for interaction
model_interaction <- glmer(event ~ treatment * age_group + 
                           treatment * sex + 
                           (1|study), 
                           family = binomial, 
                           data = ipd)

# Forest plot by subgroups
forest(subgroup_estimates, 
       xlab = "Odds Ratio")
```

### 6. Handling Missing Data

#### Approaches:
1. **Complete Case**: Exclude missing (biased if MAR/MNAR)
2. **Multiple Imputation**: Preferred for MAR
3. **Sensitivity Analyses**: For MNAR scenarios

#### Multiple Imputation with IPD:
```R
library(mice)

# Stratified imputation by study
ini <- mice(ipd, maxit = 0)
meth <- ini$method

# Impute within each study
ipd_imputed <- list()
for(s in unique(ipd$study)) {
  study_data <- subset(ipd, study == s)
  ipd_imputed[[s]] <- mice(study_data, m = 20)
}

# Pool results across imputations and studies
```

## Data Sharing Considerations

### Legal/Ethical:
- Data Transfer Agreements (DTA)
- Institutional Review Board approvals
- Patient consent for data sharing
- GDPR/HIPAA compliance
- De-identification requirements

### Technical:
- Secure file transfer protocols
- Encrypted storage
- Access controls
- Audit trails
- Data backup procedures

### Governance:
- Data sharing committee
- Access request process
- Publication policies
- Authorship criteria
- Acknowledgment requirements

## Scripts Available

### `ipd_data_checker.py`
Comprehensive data quality checks
```bash
python ipd_data_checker.py --input study_data.csv \
  --reference published_data.json \
  --output quality_report.html
```

### `harmonize_variables.R`
Variable harmonization toolkit
```R
source("harmonize_variables.R")
harmonized <- create_cdm(raw_data_list,
                         mapping_file = "variable_map.xlsx",
                         output_format = "rds")
```

### `ipd_analysis_suite.R`
Complete IPD analysis pipeline
```R
source("ipd_analysis_suite.R")
run_ipd_analysis(data = harmonized_ipd.rds,
                 outcome_type = "time_to_event",
                 model_approach = "one_stage",
                 subgroup_vars = c("age", "sex", "severity"))
```

### `missing_data_handler.R`
Multiple imputation for IPD
```R
source("missing_data_handler.R")
imputed_data <- impute_ipd(ipd_data,
                           m = 20,
                           method = "mice",
                           stratify_by = "study")
```

## Templates

### Protocol Template
See: `assets/ipd-protocol-template.md`

### Data Sharing Agreement
See: `assets/dta-template.docx`

### Variable Harmonization Map
See: `assets/variable-mapping-template.xlsx`

### PRISMA-IPD Checklist
See: `assets/prisma-ipd-checklist.pdf`

### Investigator Invitation Letter
See: `assets/invitation-letter-template.docx`

## Decision Rules

### Two-Stage vs One-Stage:
- **Two-stage**: Different model specifications across studies, computational limitations, transparency priority
- **One-stage**: Rare events, complex interactions, maximum efficiency, consistent modeling

### When IPD Worth the Effort:
- Critical clinical question with conflicting evidence
- Important subgroup effects suspected
- Time-to-event outcomes central
- Sufficient resources and time available
- Collaborative investigator community

### Handling Non-Responders:
- Multiple contact attempts (minimum 3)
- Offer assistance with data preparation
- Consider using aggregate data as sensitivity
- Report reasons for non-participation

## Common Pitfalls

1. **Underestimating Resources**: IPD takes 3-5x longer than aggregate
2. **Poor Harmonization**: Inconsistent variable definitions
3. **Ignoring Clustering**: Not accounting for study effects
4. **Selective Participation**: Studies with positive results more likely to share
5. **Data Quality Issues**: Not verifying against publications
6. **Over-complex Models**: Convergence problems with one-stage
7. **Missing Data Mishandling**: Complete case bias

## Reporting Requirements (PRISMA-IPD)

### Essential Elements:
1. Flow diagram showing IPD availability
2. Table of contributing studies with characteristics
3. Data harmonization methods
4. Quality assessment results
5. Statistical approach justification (1 vs 2 stage)
6. Missing data handling
7. Subgroup analyses with interaction tests
8. Comparison with aggregate data meta-analysis

## Advanced Topics

### Prospective IPD Meta-Analysis
- Protocol registered before results known
- Planned collaborative project
- Avoids selection bias

### Living IPD Meta-Analysis
- Continuous data updates
- Platform for ongoing trials
- Real-time evidence synthesis

### Prediction Model Development
- Derive models from IPD
- Validate across studies
- Update existing models

### Network IPD Meta-Analysis
- Combine IPD with aggregate data
- Multiple interventions
- Enhanced network geometry

## Quality Checklist

Before completing IPD meta-analysis:
- [ ] Comprehensive study identification
- [ ] High proportion of eligible studies contributing IPD
- [ ] Data harmonization documented
- [ ] Quality checks completed
- [ ] Appropriate model (1 vs 2 stage)
- [ ] Missing data addressed
- [ ] Subgroup analyses pre-specified
- [ ] PRISMA-IPD checklist followed
- [ ] Comparison with aggregate data MA

## References

1. Cochrane Handbook Chapter 11.6
2. PRISMA-IPD: Stewart et al. BMJ 2015
3. Riley et al. Stat Med 2010 (IPD advantages)
4. Tudur Smith et al. Res Synth Methods 2016
5. Cochrane IPD Methods Group guidance
6. Debray et al. BMC Med Res Methodol 2015

## Related Skills
- sr-synthesis: Aggregate data meta-analysis
- sr-prospective: Prospective meta-analysis design
- sr-rct-variants: Complex trial designs
- sr-master: Large project coordination
- sr-writing: Multi-author collaboration
