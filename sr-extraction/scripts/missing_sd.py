#!/usr/bin/env python3
"""Calculate missing SD from SE, CI, or p-value."""

import argparse, math

def from_se(se, n):
    sd = se * math.sqrt(n)
    return sd, f"SD = SE × √n = {se} × √{n} = {sd:.4f}"

def from_ci(lower, upper, n):
    sd = (upper - lower) / (2 * 1.96) * math.sqrt(n)
    return sd, f"SD = (upper - lower) / (2 × 1.96) × √n = ({upper} - {lower}) / (2 × 1.96) × √{n} = {sd:.4f}"

def from_pvalue(mean_diff, p, n1, n2, side='two'):
    t_approx = {0.05: 1.96, 0.01: 2.58, 0.001: 3.29}
    if side == 'two':
        t = t_approx.get(p, abs(mean_diff) / (p * (1/n1 + 1/n2)**0.5))
    else:
        t = t_approx.get(p/2, abs(mean_diff) / ((p/2) * (1/n1 + 1/n2)**0.5))
    se_pooled = abs(mean_diff) / t
    sd = se_pooled * math.sqrt(n1 + n2)
    return sd, f"SD = {sd:.4f} (approximate from p-value method, t ≈ {t:.3f})"

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Missing SD calculator')
    sub = parser.add_subparsers(dest='method')

    se_parser = sub.add_parser('se')
    se_parser.add_argument('--se', type=float, required=True)
    se_parser.add_argument('--n', type=int, required=True)

    ci_parser = sub.add_parser('ci')
    ci_parser.add_argument('--lower', type=float, required=True)
    ci_parser.add_argument('--upper', type=float, required=True)
    ci_parser.add_argument('--n', type=int, required=True)

    pv_parser = sub.add_parser('pvalue')
    pv_parser.add_argument('--mean-diff', type=float, required=True)
    pv_parser.add_argument('--p', type=float, required=True)
    pv_parser.add_argument('--n1', type=int, required=True)
    pv_parser.add_argument('--n2', type=int, required=True)

    args = parser.parse_args()

    if args.method == 'se':
        sd, note = from_se(args.se, args.n)
    elif args.method == 'ci':
        sd, note = from_ci(args.lower, args.upper, args.n)
    elif args.method == 'pvalue':
        sd, note = from_pvalue(args.mean_diff, args.p, args.n1, args.n2)
    else:
        print(f"Usage: {__file__} [se|ci|pvalue] --args")
        exit(1)

    print(f"Calculated SD: {sd:.4f}")
    print(f"  {note}")
