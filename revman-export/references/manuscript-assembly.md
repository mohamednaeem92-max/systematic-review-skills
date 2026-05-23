# RevMan Export — Manuscript Assembly

## Structure

The manuscript is assembled from sections stored in `.revman/writing/`. If a section file doesn't exist, a placeholder is generated.

### Section Files

| File | Content Source | Default |
|------|---------------|---------|
| `title.md` | Review title + authors | From review.json |
| `abstract.md` | Structured abstract | Generated from PICO + results |
| `introduction.md` | Rationale + objectives | From PICO + protocol |
| `methods.md` | Full methods section | From protocol + phase outputs |
| `results.md` | Study selection + characteristics + synthesis | From screening + studies + analyses |
| `discussion.md` | Summary + limitations + interpretation | Placeholder |
| `conclusions.md` | Implications | Placeholder |

## Output Path

`reviews/<name>/manuscripts/manuscript.md`

## Images Referenced

| Image | Path | Condition |
|-------|------|-----------|
| PRISMA flow diagram | `../PRISMA_2020_flow.png` | Must exist |
| Forest plot | `../forest_plot.png` | Must exist |
| Funnel plot | `../funnel_plot.png` | Must exist |
| Study characteristics | Generated inline or as table | Studies must exist |
| SoF table | Generated inline | GRADE must be done |
