# Skill: Scoping Reviews (sr-scoping)

## Phase
Phase 0-1 (Exploratory/Mapping)

## Purpose
Conduct scoping reviews to map key concepts, evidence types, and gaps in a field. Unlike systematic reviews, scoping reviews do not assess study quality or synthesize effectiveness data.

## When to Use This Skill
- Exploring breadth rather than depth of literature
- Mapping key concepts and evidence types
- Identifying research gaps
- Determining feasibility of future systematic review
- Clarifying definitions/concepts in a field
- Examining how research is conducted in a field

**NOT appropriate when:**
- You have a specific PICO question about effectiveness
- You plan to assess study quality/risk of bias
- You intend to pool effect estimates

## Framework Alignment
- **PRISMA-ScR**: Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews
- **JBI Manual**: Joanna Briggs Institute guidance for scoping reviews
- **Arksey & O'Malley**: Original methodological framework
- **Levac et al.**: Enhanced methodological framework

## Core Methodology

### 1. Question Formulation
Use broader framework than PICO:

**PCC Framework:**
- **P**opulation: Who are the relevant participants?
- **C**oncept: What concepts/theories/phenomena are being examined?
- **C**ontext: What is the setting/cultural context?

**Example Questions:**
- "What evidence exists regarding [concept] in [population]?"
- "How has [intervention] been implemented across different settings?"
- "What are the key characteristics of studies examining [topic]?"

### 2. Protocol Development

**Required Elements:**
- Rationale for scoping approach
- PCC framework specification
- Search strategy (comprehensive but may be iterative)
- Eligibility criteria (inclusion/exclusion)
- Charting methods (data extraction)
- Collating/summarizing approach
- Consultation with stakeholders (optional but recommended)

**Registration:**
- OSF (Open Science Framework)
- Figshare
- Not typically registered in PROSPERO (reserved for SRs)

### 3. Search Strategy
- Comprehensive search (similar to SR)
- May be iterative as concepts emerge
- Less emphasis on methodological filters
- Consider grey literature important for mapping
- Document all search decisions

### 4. Study Selection

**Process:**
1. Title/abstract screening (often single reviewer with verification)
2. Full-text review (typically dual independent)
3. PRISMA flow diagram adapted for scoping

**Flexibility:**
- Criteria may evolve during process
- Document all changes with rationale
- May include diverse study designs

### 5. Data Charting (Extraction)

**Standard Variables:**
- Study characteristics (author, year, country, design)
- Population characteristics
- Concept/intervention details
- Context/setting
- Outcomes/measures used
- Key findings relevant to scoping question

**Approach:**
- Descriptive rather than evaluative
- Extract what was studied, not whether it worked
- May use standardized forms or emerging categories
- Often iterative as themes develop

### 6. Quality Assessment

**Key Distinction:** Scoping reviews typically DO NOT assess risk of bias or study quality.

**Rationale:**
- Purpose is mapping, not synthesis of effects
- Including all evidence regardless of quality
- Quality assessment may come in subsequent SR

**Exception:** If planning to make recommendations about evidence strength, consider brief quality indicators.

### 7. Synthesis Approach

#### Descriptive Summary
- Numbers of studies by design, population, concept
- Geographic distribution
- Temporal trends (publications over time)
- Journal/discipline distribution

#### Thematic Analysis
- Identify recurring themes/patterns
- Map conceptual frameworks used
- Categorize intervention types/approaches
- Group outcome measures

#### Visual Mapping
- Evidence maps/matrices
- Conceptual diagrams
- Bubble plots (study count by topic)
- Network diagrams (relationships between concepts)

#### Gap Identification
- Understudied populations
- Unexamined contexts
- Missing study designs
- Outcome measurement gaps
- Methodological limitations in field

### 8. Stakeholder Consultation (Optional)

**Purpose:**
- Validate findings
- Identify additional sources
- Provide practice/policy perspective
- Enhance relevance

**Methods:**
- Expert interviews
- Focus groups
- Advisory board meetings
- Survey of key informants

## JBI Methodology Steps

### Step 1: Identify Research Question
Clear PCC framework, justify scoping approach

### Step 2: Identify Studies
Comprehensive search, document process

### Step 3: Select Studies
Transparent eligibility, PRISMA flow

### Step 4: Chart Data
Systematic extraction, pilot testing

### Step 5: Collate/Summarize/Report
Descriptive analysis, thematic synthesis

### Step 6: Consultation (Optional)
Engage stakeholders

## PRISMA-ScR Checklist (Key Items)

1. **Title**: Identify as scoping review
2. **Abstract**: Structured with scoping objectives
3. **Introduction**: Rationale for scoping approach
4. **Methods**: 
   - Protocol registration
   - Eligibility criteria (PCC)
   - Information sources
   - Search strategy
   - Selection process
   - Data charting
   - Critical appraisal (if done)
   - Synthesis methods
5. **Results**:
   - Study selection flow
   - Study characteristics
   - Synthesis results
   - Characteristics of included sources
6. **Discussion**:
   - Summary of findings
   - Limitations
   - Implications
7. **Other**: Funding, conflicts

## Decision Rules

### When to Stop and Convert to Systematic Review:
- Clear PICO emerges during scoping
- Sufficient homogeneous studies for meta-analysis
- Stakeholders need effectiveness estimates
- Field is mature enough for quality assessment

### Inclusion Criteria Flexibility:
- Document all criterion changes
- Justify based on emerging understanding
- Consider sensitivity analyses with different criteria
- Maintain transparency throughout

### Sample Size Considerations:
- No minimum number of studies required
- Stop when saturation reached (no new concepts)
- Or when resources exhausted
- Report comprehensiveness limitations

## Common Designs Included

- Randomized trials
- Observational studies
- Qualitative research
- Mixed methods
- Case reports/series (if relevant)
- Grey literature
- Policy documents
- Conference abstracts (selectively)

## Output Products

### Required:
1. PRISMA-ScR compliant manuscript
2. Evidence map/matrix
3. Gap analysis
4. Recommendations for future research

### Optional:
- Interactive evidence map (web-based)
- Annotated bibliography
- Taxonomy/classification system
- Research agenda document
- Stakeholder consultation report

## Scripts Available

### `prisma_scr_generator.py`
Generate PRISMA-ScR flow diagram from screening data
```bash
python prisma_scr_generator.py --screening-data screening.csv --output flow_diagram.png
```

### `evidence_mapper.R`
Create evidence matrices and bubble plots
```R
source("evidence_mapper.R")
create_evidence_map(data = charted_data.xlsx,
                    x_var = "year",
                    y_var = "study_design",
                    size_var = "sample_size",
                    output = "evidence_map.pdf")
```

### `gap_analyzer.py`
Identify research gaps from charted data
```bash
python gap_analyzer.py --input charted_studies.json --dimensions population,context,outcomes --output gaps_report.md
```

## Templates

### Protocol Template
See: `assets/scoping-protocol-template.md`

### Data Charting Form
See: `assets/charting-form-template.xlsx`

### PRISMA-ScR Checklist
See: `assets/prisma-scr-checklist.pdf`

### Evidence Matrix Template
See: `assets/evidence-matrix-template.xlsx`

## Quality Indicators

Before completing scoping review:
- [ ] Clear justification for scoping approach
- [ ] PCC framework clearly defined
- [ ] Comprehensive search documented
- [ ] Study selection process transparent
- [ ] Data charting systematic and piloted
- [ ] Descriptive synthesis complete
- [ ] Gaps clearly identified
- [ ] PRISMA-ScR checklist followed
- [ ] Stakeholder input considered (if applicable)

## Differences from Systematic Reviews

| Aspect | Scoping Review | Systematic Review |
|--------|---------------|-------------------|
| **Purpose** | Map literature, identify gaps | Answer specific effectiveness question |
| **Question** | Broad (PCC) | Focused (PICO) |
| **Quality Assessment** | Typically not done | Required (RoB tools) |
| **Synthesis** | Descriptive, thematic | Quantitative (meta-analysis) or qualitative |
| **Eligibility** | May evolve | Fixed a priori |
| **Registration** | OSF, Figshare | PROSPERO |
| **Reporting** | PRISMA-ScR | PRISMA 2020 |

## Common Pitfalls

1. **Too Broad**: Unmanageable scope, unfocused synthesis
2. **Too Narrow**: Becomes systematic review
3. **Hidden Quality Assessment**: Critiquing studies despite scoping approach
4. **Incomplete Search**: Not comprehensive enough for mapping
5. **Poor Gap Identification**: Descriptive without analytical insights
6. **No Stakeholder Input**: Missing opportunity for relevance
7. **Unclear Rationale**: Not justifying why scoping vs systematic

## Example Applications

### Emergency Medicine Examples:
- "What point-of-care ultrasound applications have been described in prehospital care?"
- "How has shared decision-making been implemented in emergency departments?"
- "What outcomes are measured in sepsis trials?"
- "What is known about diagnostic reasoning in emergency medicine education?"

## References

1. PRISMA-ScR: Tricco et al. Ann Intern Med 2018
2. JBI Manual: Chapter 11 - Scoping Reviews
3. Arksey & O'Malley: Int J Soc Res Methodol 2005
4. Levac et al.: Implement Sci 2010
5. Peters et al.: JBI Database Syst Rev Implement Rep 2015
6. Munn et al.: JBI Evid Synth 2018

## Related Skills
- sr-brainstorm: Topic identification
- sr-pico: Question formulation (adapt to PCC)
- sr-search: Search methodology
- sr-screening: Study selection process
- sr-extraction: Data extraction (adapted for charting)
- sr-narrative-synthesis: Descriptive synthesis methods
