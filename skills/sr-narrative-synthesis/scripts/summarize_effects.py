#!/usr/bin/env python3
"""Summarize effect estimates across studies: median, IQR, range."""
import csv, argparse, math, sys
from statistics import median, quantiles

def load_effects(filepath, effect_col, se_col=None):
    effects = []
    with open(filepath) as f:
        reader = csv.DictReader(f)
        for row in reader:
            val = row.get(effect_col, '').strip()
            if val:
                try:
                    effects.append(float(val))
                except ValueError:
                    pass
    return effects

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Summarize effect estimates across studies (median, IQR, range)')
    parser.add_argument('--data', required=True, help='CSV file with effect estimates')
    parser.add_argument('--effect-col', default='effect', help='Column name for effect estimates (default: effect)')
    parser.add_argument('--se-col', help='Column name for standard errors (optional)')
    args = parser.parse_args()

    effects = load_effects(args.data, args.effect_col, args.se_col)
    if not effects:
        print("No numeric effect estimates found.")
        sys.exit(1)

    n = len(effects)
    effects.sort()
    med = median(effects)
    q1, q3 = quantiles(effects, n=4, method='exclusive') if n >= 4 else (effects[0], effects[-1])
    r_min, r_max = effects[0], effects[-1]

    print(f"Studies with effect estimates: {n}")
    print(f"Median effect: {med:.4f}")
    print(f"IQR: {q1:.4f} to {q3:.4f}")
    print(f"Range: {r_min:.4f} to {r_max:.4f}")
    print()
    print("Note: This method does not account for study size or precision.")
    print("It is a descriptive summary only. Use meta-analysis for inferential synthesis.")
