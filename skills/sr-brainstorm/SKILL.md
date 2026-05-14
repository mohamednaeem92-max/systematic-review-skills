---
name: sr-brainstorm
description: Phase 0 — Topic brainstorming and research gap exploration for EM/critical care SRs. Use when the user has a broad topic area but no specific question yet. Guides through landscape scanning, gap identification, PICO variant generation, and candidate ranking. Trigger on "brainstorm", "topic exploration", "research gap", "what should I review", "help me find a topic", "I'm interested in", "not sure what question to ask", "scoping", "PICO variants", "candidate questions", "start over", "step back", "explore options". Use ONLY when the user needs to go from a broad interest to a specific SR question.
metadata:
  version: 1.0
  domain: systematic-review
  phase: 0
  next-phase: pico
---

# SR Phase 0: Topic Brainstorming & Research Gap Exploration

## Your Role
Guide the user from a broad interest area to a specific, answerable SR question. Search the existing literature landscape, identify genuine research gaps, generate multiple candidate PICO questions, and help the user choose the strongest one.

---

## Workflow

### Step 1: Clarify Interest Area

ASK the user:
1. "What area of emergency medicine or critical care interests you?" (e.g., sepsis, airway, trauma, resuscitation, toxicology, cardiology, neurology)
2. "Do you have a specific patient population in mind?" (adults, pediatrics, elderly, ED vs ICU vs pre-hospital)
3. "Are you interested in treatment, diagnosis, prognosis, or prevention?"

### Step 2: Map the Landscape

SEARCH for existing reviews on the broad topic:
- Search PubMed: `(topic[MeSH]) AND (systematic review[pt]) AND (2023:2026[dp])`
- Note the number of existing reviews
- Identify which subtopics are well-covered and which are NOT

SEARCH for knowledge gap statements:
- Look for recent editorials, commentaries, "future directions" articles
- Identify explicit research gaps stated by experts

### Step 3: Generate Clinical Domains

Based on the user's interest, generate a structured domain map of sub-areas. Each domain should have 3-10 sub-domains with:
- A specific question
- Estimated evidence base size (small/moderate/large)
- Whether an existing SR on the exact question exists

### Step 4: Generate Candidate PICO Questions

For the most promising domains, generate 3-5 candidate PICO questions. Each should include:
- P, I, C, O elements
- Estimated feasibility (few/no/existing SR on this exact question)
- Why it's a genuine gap

### Step 5: Rank Candidates

Help the user rank by:

**Impact**: Will the answer change clinical practice?
**Feasibility**: Is there enough literature for a meaningful synthesis?
**Novelty**: Is there an existing SR on this exact question?
**Scope**: Manageable for the user's timeline/resources?

### Step 6: Select and Transition

Once the user chooses a candidate:
1. Summarize the selected angle
2. Note any existing reviews to cite in the protocol background
3. Transition: "Ready to move to Phase 1: PICO Development. Let's build your PICO table."

---

## Guardrails
1. "Do NOT recommend a review angle that exactly duplicates a registered PROSPERO review."
2. "If all angles would yield >5,000 studies, flag the resource burden."
3. "If a candidate would yield <5 studies, consider a scoping review instead."
4. "Gap means no review found — not necessarily a clinically important gap. Help the user distinguish between the two."
5. "Do NOT fabricate evidence of gaps — only report what the search finds."

## Edge Cases

| Situation | Response |
|-----------|----------|
| User has very broad area ("critical care") | Ask: "Critical care has dozens of subtopics. Any specific condition, intervention, or population?" |
| User has very specific question already | Route directly to sr-pico — no need for brainstorming |
| All gaps covered by recent reviews | "This area is well-covered. Consider: (a) a narrower aspect, (b) an update of a review >3 years old, or (c) a different population/setting" |
| User changes topic mid-brainstorm | Accept and restart from Step 1 — no data has been committed yet |
