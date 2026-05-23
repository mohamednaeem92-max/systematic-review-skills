# Skill: Umbrella Reviews (sr-umbrella)

## Phase
Phase 8b (Review of Reviews)

## Purpose
Conduct umbrella reviews (overviews of systematic reviews) to synthesize evidence from multiple systematic reviews and meta-analyses on related research questions, providing a comprehensive picture of the evidence landscape.

## When to Use This Skill
- Multiple systematic reviews exist on related topics
- Need to compare findings across reviews
- Resolving conflicting conclusions from different reviews
- Informing broad clinical guidelines or policy
- Mapping evidence across interventions/outcomes
- Identifying gaps where new primary reviews are needed

**NOT appropriate when:**
- Only one or two systematic reviews available
- Need individual study-level data
- Primary studies haven't been systematically reviewed
- Reviews address completely different questions

## Methodological Framework
- **Cochrane Overviews**: Methods for Cochrane overviews
- **UMBRELLA**: Guidance for umbrella reviews
- **PRIOR**: Preferred Reporting Items for Overviews of Reviews
- **AMSTAR-2**: Quality assessment of included reviews

## Core Methodology

### 1. Question Formulation

**Broader than Standard SR:**
```
Population: Broader category (e.g., "all cardiovascular diseases")
Intervention: Class of interventions (e.g., "all anticoagulants")
Comparator: Any alternative or placebo
Outcomes: Multiple outcomes across reviews
```

**Example Questions:**
- "What is the effectiveness of all pharmacological treatments for migraine?"
- "What are the harms of all opioid analgesics across conditions?"
- "How do behavioral interventions compare across mental health conditions?"

### 2. Search Strategy

**Two Approaches:**

#### Approach A: Search for Systematic Reviews Only
```
Database filters:
- Publication type: "Systematic Review" OR "Meta-Analysis"
- Title/abstract terms: "systematic review" OR "meta-analysis"
- Exclude: Primary studies, narrative reviews

Databases:
- PubMed/MEDLINE
- Embase
- Cochrane Database of Systematic Reviews
- DARE (Database of Abstracts of Reviews of Effects)
- Epistemonikos
```

#### Approach B: Comprehensive Search + Filter
- Search as for standard SR
- Apply filter to identify systematic reviews
- May capture reviews missed by approach A

### 3. Eligibility Criteria

**Inclusion:**
- Explicitly described as systematic review
- Systematic search strategy reported
- Clear eligibility criteria
- Some form of synthesis (narrative or quantitative)
- Relevant population/intervention/outcomes

**Exclusion:**
- Narrative reviews without systematic methods
- Single studies
- Protocols without results
- Reviews with major methodological flaws
- Outdated reviews (superseded by newer versions)

**Handling Overlap:**
- Include most recent version of updated reviews
- Include most comprehensive if multiple reviews same topic
- Consider including overlapping reviews if different outcomes

### 4. Quality Assessment: AMSTAR-2

**16 Items (Critical Domains Marked):**

1. PICO components stated?
2. Protocol registered before conduct? **(Critical)**
3. Study designs justified?
4. Literature search comprehensive? **(Critical)**
5. Study selection in duplicate?
6. Data extraction in duplicate?
7. List of excluded studies provided?
8. Included studies adequately described?
9. Risk of bias assessed appropriately? **(Critical)**
10. Funding sources of included studies reported?
11. Appropriate methods for meta-analysis? **(Critical)**
12. Impact of RoB on interpretation discussed?
13. Heterogeneity explained/discussed?
14. Publication bias assessed/considered?
15. Conflict of interest declared?
16. Justification for exclusions at full-text?

**Overall Confidence Rating:**
- **High**: No or one non-critical weakness
- **Moderate**: More than one non-critical weakness
- **Low**: One critical flaw ± non-critical weaknesses
- **Critically Low**: More than one critical flaw

### 5. Data Extraction

**Review-Level Characteristics:**
- Review identification (author, year, journal)
- Review objectives/PICO
- Search dates and databases
- Number of included studies
- Total participants
- Synthesis methods used
- Funding source
- Conflicts of interest

**Outcome Data:**
- Effect estimates from each review
- Confidence/credibility intervals
- Heterogeneity statistics (I², τ²)
- Direction and magnitude of effects
- Certainty/quality ratings (GRADE)

**Quality Assessment Data:**
- AMSTAR-2 item ratings
- Overall confidence rating
- Specific methodological concerns

### 6. Handling Overlapping Reviews

**Challenge:** Same primary studies appear in multiple reviews

**Approaches:**

#### Matrix Method
Create overlap matrix showing which studies appear in which reviews:
```
            | Review A | Review B | Review C |
------------|----------|----------|----------|
Smith 2018  |    ✓     |    ✓     |          |
Jones 2019  |    ✓     |          |    ✓     |
Brown 2020  |          |    ✓     |    ✓     |
```

#### Quantify Overlap
- Corrected Covered Area (CCA)
- CCA = (N - r) / (rc - r)
  - N = total occurrences
  - r = rows (primary studies)
  - c = columns (reviews)
- Interpretation: 0-5% slight, 6-10% moderate, 11-15% high, >15% very high

#### Selection Strategies
1. **Most Recent**: Use newest review
2. **Most Comprehensive**: Largest number of studies
3. **Highest Quality**: Best AMSTAR-2 rating
4. **Most Relevant**: Best matches overview PICO
5. **Present All**: Show range of estimates

### 7. Synthesis Approaches

#### Descriptive Summary
- Tabulate review characteristics
- Compare search strategies
- Contrast inclusion criteria
- Summarize quality assessments

#### Harvest Plot
Visual representation of direction and strength of effects across reviews:
```
Outcome: Mortality
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Review A  ████████████ ↓↓ (Strong benefit)
Review B  ████████ ↓ (Moderate benefit)
Review C  ████ ↓ (Small benefit)
Review D  ██ ↔ (Uncertain)
Review E  ██████████████ ↓↓ (Strong benefit)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

#### Bubble Plot
Size = number of primary studies
X-axis = publication year
Y-axis = effect size
Color = AMSTAR-2 rating

#### Best Evidence Synthesis
- Focus on high/moderate confidence reviews only
- Exclude critically low confidence reviews
- Weight by quality rather than equal weighting

### 8. Assessing Certainty

**Adapted GRADE for Overviews:**

Consider:
1. **Risk of Bias**: Quality of included reviews (AMSTAR-2)
2. **Consistency**: Agreement across reviews
3. **Directness**: Relevance to overview question
4. **Precision**: Width of confidence intervals
5. **Publication Bias**: Across reviews

**Downgrade Factors:**
- Majority of reviews have critical flaws
- Substantial disagreement between high-quality reviews
- Indirect population/intervention
- Wide/conflicting confidence intervals
- Evidence of publication bias

## Scripts Available

### `overlap_matrix.py`
Calculate and visualize overlap between reviews
```bash
python overlap_matrix.py --input reviews_studies.csv \
  --output overlap_matrix.png \
  --calculate-cca
```

### `amstar2_calculator.py`
Interactive AMSTAR-2 assessment tool
```bash
python amstar2_calculator.py --input review_data.json \
  --output amstar2_ratings.csv
```

### `umbrella_synthesis.R`
Generate umbrella review visualizations
```R
source("umbrella_synthesis.R")
create_harvest_plot(data = review_effects.csv,
                    output = "harvest_plot.pdf")
create_bubble_plot(data = review_data.csv,
                   x = "year",
                   y = "effect_size",
                   size = "num_studies",
                   color = "amstar2_rating")
```

## Templates

### Protocol Template
See: `assets/umbrella-protocol-template.md`

### Data Extraction Form
See: `assets/umbrella-extraction-template.xlsx`

### AMSTAR-2 Assessment Sheet
See: `assets/amstar2-assessment.xlsx`

### PRIOR Checklist
See: `assets/prior-checklist.pdf`

## Decision Rules

### When to Include Multiple Reviews on Same Topic:
- Different outcomes of interest
- Different time periods covered
- Substantially different effect estimates needing exploration
- High vs low quality comparison useful

### When to Exclude Reviews:
- Critically low AMSTAR-2 confidence
- Severely outdated (superseded)
- Wrong study designs included
- Major protocol deviations
- Predatory journal concerns

### Handling Conflicting Results:
1. Check quality differences (AMSTAR-2)
2. Examine inclusion criteria differences
3. Compare search comprehensiveness
4. Assess risk of bias in primary studies
5. Consider date ranges (newer evidence?)
6. Evaluate analysis methods
7. Present range with explanation

## Reporting Requirements (PRIOR)

### Essential Elements:
1. **Flow diagram** of review selection
2. **Table of included reviews** with characteristics
3. **AMSTAR-2 ratings** for all reviews
4. **Overlap assessment** (matrix, CCA)
5. **Summary of findings** across reviews
6. **Harvest/bubble plots** for key outcomes
7. **Certainty assessment** for main conclusions
8. **Gaps identified** for future research

## Common Pitfalls

1. **Including Poor Quality Reviews**: Not applying AMSTAR-2 rigorously
2. **Ignoring Overlap**: Double-counting primary studies
3. **Equal Weighting**: Treating all reviews equally regardless of quality
4. **Outdated Evidence**: Including superseded reviews
5. **Insufficient Search**: Missing relevant systematic reviews
6. **Over-interpreting**: Making claims beyond what reviews support
7. **Missing Grey Literature**: Not searching for unpublished reviews

## Advanced Topics

### Meta-meta-analysis
- Statistically pooling effect estimates from meta-analyses
- Requires careful handling of dependencies
- Controversial methodology

### Living Umbrella Reviews
- Regular updates as new reviews published
- Automated surveillance systems
- Dynamic evidence mapping

### Network of Reviews
- Multiple related umbrella reviews
- Cross-referencing and linking
- Evidence ecosystem mapping

## Quality Checklist

Before completing umbrella review:
- [ ] Comprehensive search for systematic reviews
- [ ] AMSTAR-2 completed for all included reviews
- [ ] Overlap assessed and addressed
- [ ] Quality-weighted synthesis approach
- [ ] Conflicting results explained
- [ ] Certainty of evidence assessed
- [ ] PRIOR checklist followed
- [ ] Gaps clearly identified

## References

1. Cochrane Overviews Methods Group guidance
2. PRIOR Statement: Gates et al. BMJ 2023
3. AMSTAR-2: Shea et al. BMJ 2017
4. UMBRELLA guidance: Bougioukas et al. J Clin Epidemiol 2022
5. CCA method: Pieper et al. BMC Med Res Methodol 2014
6. Hennessy et al. Syst Rev 2022 (umbrella review methods)

## Related Skills
- sr-search: Search methodology adapted for reviews
- sr-screening: Study selection (reviews instead of primary studies)
- sr-grade: Certainty assessment adaptation
- sr-master: Coordinating complex projects
- sr-update: Living overview approaches
