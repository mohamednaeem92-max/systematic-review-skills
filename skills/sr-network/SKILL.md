# Skill: Network Meta-Analysis (sr-network)

## Phase
Phase 7c (Advanced Synthesis)

## Purpose
Conduct network meta-analysis (NMA) to compare multiple interventions simultaneously, combining direct and indirect evidence to estimate relative effectiveness across all interventions in the network.

## When to Use This Skill
- Comparing ≥3 interventions for same condition
- Some interventions never directly compared in trials
- Need ranking of interventions by effectiveness/safety
- Informing clinical guidelines with multiple options
- Health technology assessment requiring comprehensive comparisons

**Prerequisites:**
- Standard pairwise meta-analysis experience
- Transitivity assumption plausible
- Sufficient network connectivity
- Similar study characteristics across comparisons

## Cochrane Handbook Alignment
- **Chapter 11**: Section 11.5 - Network meta-analysis
- **Cochrane NMA Methods**: Specialized guidance document
- **PRISMA-NMA**: Extension for reporting NMAs

## Core Concepts

### 1. Network Geometry
- **Nodes**: Interventions being compared
- **Edges**: Direct comparisons between interventions
- **Loops**: Closed paths allowing direct/indirect comparison
- **Star-shaped**: All interventions compared to common comparator
- **Fully connected**: Every intervention compared to every other

### 2. Key Assumptions

#### Transitivity
"The indirect comparison A vs C via B is valid if studies comparing A vs B are similar to studies comparing B vs C"

**Evaluate by:**
- Patient characteristics across comparisons
- Study design features
- Intervention definitions
- Outcome measurements
- Effect modifiers distribution

#### Consistency
"Direct and indirect evidence agree"

**Test by:**
- Node-splitting analysis
- Design-by-treatment interaction
- Loop-specific approach
- Global inconsistency tests

#### Homogeneity
"Studies within each comparison are sufficiently similar"

**Assess by:**
- Standard pairwise meta-analysis heterogeneity
- I² statistics for each comparison
- Clinical/methodological similarity

### 3. Data Structure

**Arm-level Data (Preferred):**
```
Study | Arm | Treatment | Events | Total | Covariates
------|-----|-----------|--------|-------|------------
Smith2020 | 1 | Drug A | 15 | 100 | age_mean=55
Smith2020 | 2 | Drug B | 20 | 100 | age_mean=55
Smith2020 | 3 | Placebo | 30 | 100 | age_mean=55
```

**Contrast-level Data:**
```
Study | Comparison | Effect | SE | Covariates
------|------------|--------|----|----------
Smith2020 | A vs B | -0.35 | 0.15 | age_mean=55
Smith2020 | A vs P | -0.69 | 0.18 | age_mean=55
```

## Statistical Models

### 1. Frequentist Approaches

#### Multivariate Meta-Analysis
```R
library(netmeta)

# Prepare network
net <- netconnect(
  data = nma_data,
  treat = "treatment",
  event = "events",
  n = "total",
  studlab = "study"
)

# Run NMA (random effects)
nma_model <- netmeta(
  TE = effect_size,
  seTE = se_effect,
  treat1 = treatment_A,
  treat2 = treatment_B,
  data = nma_data,
  random = TRUE,
  reference.group = "Placebo"
)

# Results
summary(nma_model)
netleague(nma_model)  # League table
```

#### Graphical Displays
```R
# Network plot
netgraph(nma_model, cex = 1.5)

# Forest plot for all comparisons
forest(nma_model)

# Ranking bar chart
rankogram(nma_model)
```

### 2. Bayesian Approaches

#### Markov Chain Monte Carlo (MCMC)
```R
library.gemtc

# Create network
network <- mtc.network(data = nma_data)

# Define model
model <- mtc.model(network,
                   likelihood = "binomial",
                   link = "logit",
                   random = TRUE)

# Run MCMC
results <- mtc.run(model, 
                   n.adapt = 1000,
                   n.iter = 50000,
                   thin = 10)

# Convergence diagnostics
plot(results)
gelman.diag(results)

# Extract results
relative.effects(results)
sucra(results)  # Surface under cumulative ranking
```

#### Stan Implementation
```R
library.rstan

# Model specification
nma_stan <- "
data {
  int<lower=1> N;  // number of studies
  int<lower=1> T;  // number of treatments
  int<lower=1> K;  // number of arms
  ...
}
parameters {
  vector[T] d;  // treatment effects
  real<lower=0> sigma;  // heterogeneity
  ...
}
model {
  // Likelihood and priors
}
"

# Fit model
fit <- stan(model_code = nma_stan,
            data = stan_data,
            iter = 10000,
            chains = 4)
```

## Assessment Steps

### 1. Network Plot Examination
- Check connectivity
- Identify isolated comparisons
- Assess balance of evidence
- Note multi-arm trials

### 2. Transitivity Evaluation
```R
# Compare study characteristics across comparisons
table(nma_data$treatment, nma_data$risk_of_bias)
boxplot(age ~ treatment, data = nma_data)

# Statistical test for effect modifier balance
anova(lm(age ~ treatment, data = nma_data))
```

### 3. Inconsistency Testing

#### Node-Splitting
```R
# Separate direct and indirect evidence
nodesplit(nma_model, 
          treatments = c("Drug A", "Drug B"))

# Test for disagreement
p-value < 0.05 suggests inconsistency
```

#### Design-by-Treatment
```R
# Test for inconsistency across designs
decomp.design(nma_model)
```

### 4. Contribution Analysis
```R
# Quantify contribution of direct/indirect evidence
netcontrib(nma_model)

# Display as stacked bar chart
netheat(nma_model)
```

### 5. Ranking Interventions

#### SUCRA Values
- Surface Under Cumulative RAnking
- Range: 0% (worst) to 100% (best)
- Accounts for uncertainty

```R
# Calculate SUCRA
sucra_values <- rankprob(nma_model)

# Present rankings
barplot(sucra_values, 
        main = "SUCRA Rankings")
```

#### P-Scores (Frequentist)
- Based on point estimates and standard errors
- Similar interpretation to SUCRA

### 6. Sensitivity Analyses

**Common Sensitivity Tests:**
- Exclude high risk of bias studies
- Fixed vs random effects
- Different prior specifications (Bayesian)
- Exclude multi-arm trials
- Alternative inconsistency models
- Leave-one-out analysis

## Reporting Requirements (PRISMA-NMA)

### Essential Elements:
1. **Network diagram** with study counts
2. **League table** of all pairwise comparisons
3. **Ranking probabilities** (SUCRA/P-scores)
4. **Inconsistency assessment** results
5. **Transitivity evaluation** description
6. **Contribution plot** showing evidence sources
7. **Forest plots** for key comparisons
8. **Funnel plot** for network (publication bias)

### League Table Format:
```
                    | Placebo    Drug A     Drug B     Drug C
--------------------|-----------------------------------------
Placebo             |            0.65       0.72       0.58
                    |            (0.50-0.85)(0.55-0.95)(0.42-0.80)
Drug A              | 1.54       -          1.11       0.89
                    | (1.18-2.00)           (0.85-1.45)(0.65-1.22)
Drug B              | 1.39       0.90       -          0.80
                    | (1.05-1.82)(0.69-1.18)           (0.58-1.10)
Drug C              | 1.72       1.12       1.25       -
                    | (1.25-2.38)(0.82-1.54)(0.91-1.72)
```

## Scripts Available

### `network_geometry.R`
Create and analyze network plots
```R
source("network_geometry.R")
analyze_network(data = nma_data.csv,
                output_plots = TRUE,
                check_connectivity = TRUE)
```

### `transitivity_check.py`
Statistical assessment of transitivity assumptions
```bash
python transitivity_check.py --input nma_data.csv \
  --covariates age,severity,risk_score \
  --output transitivity_report.html
```

### `inconsistency_tests.R`
Comprehensive inconsistency testing suite
```R
source("inconsistency_tests.R")
test_inconsistency(model_object,
                   methods = c("nodesplit", "loop", "design"),
                   alpha = 0.05)
```

### `ranking_visualization.R`
Generate ranking plots and tables
```R
source("ranking_visualization.R")
create_ranking_plots(results,
                     include_socra = TRUE,
                     output_format = c("png", "pdf", "svg"))
```

## Templates

### Protocol Template Section
See: `assets/nma-protocol-section.md`

### Data Extraction Form
See: `assets/nma-extraction-template.xlsx`

### PRISMA-NMA Checklist
See: `assets/prisma-nma-checklist.pdf`

### Analysis Plan Template
See: `assets/nma-analysis-plan.md`

## Decision Rules

### When NOT to conduct NMA:
- Network not connected (isolated comparisons)
- Major transitivity violations
- Severe inconsistency unexplained
- <2 studies per comparison
- Highly heterogeneous interventions

### Model Selection:
- **Fixed effect**: Low heterogeneity, many studies
- **Random effects**: Expected heterogeneity (default)
- **Bayesian**: Complex models, small networks, incorporate prior information
- **Frequentist**: Simpler interpretation, faster computation

### Handling Multi-arm Trials:
- Account for correlation between arms
- Use multivariate models
- Avoid double-counting
- Consider sensitivity excluding multi-arm trials

## Common Pitfalls

1. **Ignoring Transitivity**: Not checking effect modifier balance
2. **Over-interpreting Rankings**: Small differences not meaningful
3. **Inconsistency Ignored**: Not testing direct/indirect agreement
4. **Poor Network Geometry**: Sparse networks with weak indirect evidence
5. **Wrong Effect Measure**: Using OR when RR more appropriate
6. **Multi-arm Trial Errors**: Not accounting for within-study correlation
7. **Publication Bias**: Not assessing small-study effects in network

## Advanced Topics

### Network Meta-Regression
```R
# Include study-level covariates
nma_meta_reg <- netmeta(
  TE = effect,
  seTE = se,
  treat1 = t1,
  treat2 = t2,
  data = nma_data,
  meta.reg = ~ mean_age + risk_score
)
```

### Individual Participant Data NMA
- More precise effect modifier assessment
- Better transitivity evaluation
- Resource intensive
- Requires data sharing agreements

### Component NMA
- Decompose complex interventions
- Estimate component effects
- Useful for multifaceted interventions

### Dynamic Network Meta-Analysis
- Update as new evidence emerges
- Living NMA approaches
- Sequential monitoring

## Quality Checklist

Before completing NMA:
- [ ] Network geometry clearly presented
- [ ] Transitivity assumption evaluated
- [ ] Consistency/inconsistency tested
- [ ] Appropriate model selected
- [ ] Convergence achieved (Bayesian)
- [ ] Rankings presented with uncertainty
- [ ] Sensitivity analyses completed
- [ ] PRISMA-NMA checklist followed
- [ ] Clinical interpretability addressed

## References

1. Cochrane Handbook Chapter 11.5
2. PRISMA-NMA: Hutton et al. BMJ 2015
3. NICE DSU Technical Support Document 2
4. Cipriani et al. Lancet 2013 (comprehensive tutorial)
5. Chaimani et al. J Clin Epidemiol 2017
6. Dias et al. Med Decis Making 2010 (Bayesian methods)

## Related Skills
- sr-synthesis: Pairwise meta-analysis fundamentals
- sr-rct-variants: Multi-arm trial handling
- sr-grade: GRADE for NMA (CINeMA framework)
- sr-interpretation: Interpreting complex syntheses
