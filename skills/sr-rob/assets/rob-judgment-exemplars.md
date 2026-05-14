# Risk of Bias — EM/Critical Care Domain Exemplars

## RoB 2.0 (RCTs)

### D1: Randomization
**Low risk**: Computer-generated random sequence, central allocation (e.g., web-based, pharmacy-controlled).
*Example: "Patients were randomized using a computer-generated random number sequence with sequentially numbered, sealed envelopes."*

**Some concerns**: Alternation (e.g., by day of week, odd/even chart number).
*Example: "Patients presenting on Monday/Wednesday/Friday received intervention." — This is common in EM pragmatic trials.*
*Justification: May still be acceptable if allocation concealment is adequate and baseline characteristics are balanced.*

**High risk**: Investigator chooses allocation based on clinical judgment, or no randomization.
*Example: "Patients were assigned to treatment based on physician preference."*

### D2: Deviations from Intended Intervention
**Low risk**: Blinding of patients and personnel, OR objective outcome (mortality) with no evidence of co-intervention imbalance.
*Example: "Double-blind, double-dummy design." or "Open-label trial of RSI drugs, outcome was 28-day mortality, no co-intervention protocol violations."*

**Some concerns**: Blinding not possible (procedural trial) but subjective outcome.
*Example: "Open-label trial of video laryngoscopy vs direct laryngoscopy, outcome was first-pass success (subjective)."*
*Justification: In EM procedural trials, blinding is often impossible. If standardized training and protocol used, some concerns may be acceptable.*

**High risk**: No blinding, subjective outcome, and evidence of protocol violations.
*Example: "Open-label trial, unblinded outcome assessment, and crossover occurred in 15% of patients."*

### D3: Missing Outcome Data
**Low risk**: >90% follow-up, or <5% missing, or reasons for missingness documented and balanced.
*Example: "28-day mortality status known for 98% of patients."*

**Some concerns**: 80-90% follow-up, or differential loss to follow-up.
*Example: "Follow-up was 85% in the intervention group and 92% in controls."*

**High risk**: <80% follow-up, or differential >10% between groups.
*Example: "Only 65% of patients completed the 6-month follow-up questionnaire."*

### D4: Outcome Measurement
**Low risk**: Objective outcome (mortality, intubation, ICU admission) with clear definition.
*Example: "28-day all-cause mortality determined from hospital records."*

**Some concerns**: Composite outcome including subjective components.
*Example: "Composite of death, MI, stroke — MI requires adjudication."*

**High risk**: Highly subjective outcome with unblinded assessor.
*Example: "Pain score at 30 minutes assessed by unblinded treating nurse."*

### D5: Selective Reporting
**Low risk**: Protocol registered a priori (ClinicalTrials.gov), primary outcome unchanged.
*Example: "NCT01234567 — primary outcome specified as 28-day mortality, reported as such."*

**Some concerns**: Protocol registered but primary outcome definition differs slightly.
*Example: "Protocol specified 30-day mortality, reported 28-day mortality."*

**High risk**: Protocol not registered, or primary outcome clearly switched.
*Example: "No protocol registration found. Primary outcome in methods differs from that emphasized in results."*

---

## ROBINS-I (Observational Studies)

### Confounding (Critical in EM)
**Low risk**: Key confounders measured and appropriately adjusted (PSM, multivariable regression).
*Confounders in EM studies: severity scores (SOFA, APACHE, ISS, GCS), time to treatment, comorbidities, age, sex.*

**Moderate risk**: Confounders measured but adjustment may be inadequate.
*Example: "Adjusted only for age and sex, not for severity of illness."*

**Serious/Critical**: No adjustment for key confounders.
*Example: "No multivariable adjustment. Sicker patients more likely to receive intervention."*
*Note: This is the single most common bias in EM observational research.*

### Selection Bias
**Low risk**: Cohort defined at a consistent time point (e.g., all patients at ED arrival).
**Serious**: Some patients classified at ED arrival, others at ICU admission (time zero misalignment).
*Example: "Time zero for the intervention group was defined as ED arrival, but for the comparator group as ICU admission."*

---

## QUADAS-2 (Diagnostic Accuracy)

### Patient Selection
**Low risk**: Consecutive or random sample of appropriate patients.
**High risk**: Case-control design (overestimates accuracy), or convenience sample with unclear selection.
*EM note: ED convenience samples (e.g., when researcher is available) are common — flag as high risk of selection bias.*

### Index Test
**Low risk**: Threshold pre-specified, test interpreted without knowledge of reference standard.
**High risk**: Threshold chosen post hoc to maximize accuracy, or interpreter not blinded.
*EM note: POCUS studies — operator experience and training are part of the index test definition.*

### Reference Standard
**Low risk**: Appropriate reference standard, blinded to index test.
**High risk**: Imperfect reference standard, or not applied to all patients.
*EM note: Verification bias (only positive index tests get the reference standard) is common in ED studies.*
