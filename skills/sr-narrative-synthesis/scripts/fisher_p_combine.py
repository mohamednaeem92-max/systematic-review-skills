#!/usr/bin/env python3
"""Fisher's method for combining P values — Cochrane Handbook Ch 12.2.1.2"""
import argparse, math, json

def combine_pvalues(p_values, directions=None):
    k = len(p_values)
    if k == 0:
        return {'chi2': 0, 'df': 0, 'p': 1.0, 'k': 0}
    p_one = []
    for i, p in enumerate(p_values):
        if p <= 0 or p > 1:
            p_one.append(max(p, 1e-300))
            continue
        if directions:
            d = directions[i] if i < len(directions) else '+'
            if d == '+':
                p_one.append(p / 2)
            elif d == '-':
                p_one.append(1 - p / 2)
            else:
                p_one.append(p)
        else:
            p_one.append(p)
    chi2 = -2 * sum(math.log(max(p, 1e-300)) for p in p_one)
    df = 2 * k
    try:
        from scipy.stats import chi2 as chi2_dist
        p_val = chi2_dist.sf(chi2, df)
    except ImportError:
        # Fallback approximation
        z = (chi2 / df - 1) / math.sqrt(2 / df)
        p_val = 0.5 * (1 + math.erf(-abs(z) / math.sqrt(2))) * 2
    return {'chi2': round(chi2, 3), 'df': df, 'p': round(p_val, 4), 'k': k,
            'significant': p_val < 0.05}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Fisher method for combining P values')
    parser.add_argument('--p-values', required=True, help='Comma-separated P values')
    parser.add_argument('--directions', help='Comma-separated directions (+/-)')
    args = parser.parse_args()
    p_vals = [float(x) for x in args.p_values.split(',')]
    dirs = args.directions.split(',') if args.directions else None
    result = combine_pvalues(p_vals, dirs)
    print(json.dumps(result, indent=2))
    if result['significant']:
        print(f"INTERPRETATION: Evidence of an effect in at least one study (χ²={result['chi2']}, df={result['df']}, p={result['p']})")
    else:
        print(f"INTERPRETATION: No evidence of an effect across studies (χ²={result['chi2']}, df={result['df']}, p={result['p']})")
