# TSA Interpretation Guide

## How to Read TSA Plots

```
Cumulative Z-curve
    |
    |    Monitoring boundary (O'Brien-Fleming)
    |   ╱
    |  ╱  ← Z-curve crosses boundary → SUFFICIENT EVIDENCE
    | ╱
────╀───────────────────────► Number of patients
    |╲
    | ╲
    |  ╲  ← Futility boundary
    |    RIS = Required Information Size
```

## Key Elements

| Element | Meaning |
|---------|---------|
| **Z-curve** | Cumulative test statistic (added sequentially) |
| **Monitoring boundary** | Adjusted significance threshold for repeated testing |
| **Futility boundary** | If crossed, even more data unlikely to show effect |
| **RIS** | Required Information Size (like a sample size calculation for MA) |
| **OIS** | Optimal Information Size — number of participants needed |

## Interpretation

| Z-curve Position | Conclusion |
|-----------------|------------|
| Crosses monitoring boundary | Sufficient evidence — stop |
| Crosses futility boundary | Futile — unlikely to find effect |
| Within both boundaries | Insufficient evidence — more trials needed |

## Reporting

"Trial sequential analysis showed that the cumulative Z-curve [crossed/did not cross] the monitoring boundary. The required information size was [X] participants; current evidence includes [Y] ([Y%] of RIS). The evidence is [conclusive/inconclusive/futile]."
