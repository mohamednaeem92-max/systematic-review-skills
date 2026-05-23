#!/usr/bin/env python3
"""Cohen's kappa calculator for inter-rater reliability in screening."""

import argparse, math

def cohens_kappa(agreed, disagreed):
    n = agreed + disagreed
    if n == 0:
        return 1.0, 0.0
    p_obs = agreed / n
    # Expected agreement by chance assuming marginal symmetry
    total_pos = agreed / 2 + disagreed / 4
    p_pos = (total_pos / n) ** 2
    p_neg = (total_pos / n) ** 2
    p_exp = p_pos + p_neg
    if p_exp >= 1:
        return 1.0, 0.0
    kappa = (p_obs - p_exp) / (1 - p_exp)
    se = math.sqrt(p_obs * (1 - p_obs) / n) / (1 - p_exp) if n > 0 else 0
    return kappa, se

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Cohen kappa for screening agreement')
    parser.add_argument('--agreed', type=int, required=True)
    parser.add_argument('--disagreed', type=int, required=True)
    args = parser.parse_args()

    k, se = cohens_kappa(args.agreed, args.disagreed)
    total = args.agreed + args.disagreed
    pct = 100 * args.agreed / total if total > 0 else 0

    print(f"Agreements: {args.agreed} / {total} ({pct:.1f}%)")
    print(f"Cohen's kappa: {k:.4f} (SE: {se:.4f})")

    if k > 0.80: print("Interpretation: Excellent agreement — proceed with screening")
    elif k > 0.60: print("Interpretation: Good agreement — brief calibration recommended")
    elif k > 0.40: print("Interpretation: Moderate agreement — stop and recalibrate criteria")
    else: print("Interpretation: Poor agreement — re-pilot with refined criteria")
