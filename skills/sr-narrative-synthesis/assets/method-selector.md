# Method Selector for Alternative Synthesis (Ch 12)

```
What data do you have for each study?
├── Effect estimate + variance (SE/CI)
│   └── Can you meta-analyze?
│       ├── Yes → do MA (Ch 10)
│       └── No → Method A: Summarize effect estimates
├── P value + direction + sample size
│   └── Method B: Combine P values (Fisher's method)
├── Direction of effect only (no magnitude, no P)
│   └── Method C: Vote counting based on direction of effect
└── Nothing at all
    └── Structured tabulation only (no formal synthesis possible)
```

## Method Selection Quick Reference

| Method | Data Required | Output | Limitation |
|--------|--------------|--------|------------|
| A. Summarize effects | Effect estimates | Median, IQR, range | No weighting by study size |
| B. Fisher's P | P values + direction | Combined P value | No magnitude info |
| C. Direction vote | Direction only | Proportion, sign test | No magnitude, no weighting |
