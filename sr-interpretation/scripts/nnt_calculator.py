#!/usr/bin/env python3
"""NNT calculator from RR or OR across multiple ACRs — Cochrane Handbook Ch 15.4.4"""
import argparse, math

def nnt_from_rr(rr, rr_lo, rr_hi, acr):
    arr = acr - rr * acr
    nnt = 1 / abs(arr) if arr != 0 else float('inf')
    arr_lo = acr - rr_lo * acr
    arr_hi = acr - rr_hi * acr
    nnt_lo = 1 / abs(arr_lo) if arr_lo != 0 else float('inf')
    nnt_hi = 1 / abs(arr_hi) if arr_hi != 0 else float('inf')
    return round(nnt), round(nnt_lo), round(nnt_hi), round(arr * 1000)

def nnt_from_or(or_val, or_lo, or_hi, acr):
    # Convert OR to risk
    risk_i = (or_val * acr) / (1 - acr + or_val * acr)
    risk_i_lo = (or_lo * acr) / (1 - acr + or_lo * acr)
    risk_i_hi = (or_hi * acr) / (1 - acr + or_hi * acr)
    arr = acr - risk_i
    nnt = 1 / abs(arr) if arr != 0 else float('inf')
    arr_lo = acr - risk_i_lo
    arr_hi = acr - risk_i_hi
    nnt_lo = 1 / abs(arr_lo) if arr_lo != 0 else float('inf')
    nnt_hi = 1 / abs(arr_hi) if arr_hi != 0 else float('inf')
    return round(nnt), round(nnt_lo), round(nnt_hi), round(arr * 1000)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='NNT calculator')
    parser.add_argument('--effect', choices=['RR', 'OR'], required=True)
    parser.add_argument('--value', type=float, required=True)
    parser.add_argument('--ci-lower', type=float, required=True)
    parser.add_argument('--ci-upper', type=float, required=True)
    parser.add_argument('--acr', required=True, help='Comma-separated assumed comparator risks (e.g., 0.1,0.3,0.5)')
    args = parser.parse_args()

    acrs = [float(x) for x in args.acr.split(',')]
    print(f"Effect: {args.effect} = {args.value} (95% CI: {args.ci_lower}-{args.ci_upper})")
    print(f"{'ACR':>8} {'ARR/1000':>10} {'NNTB/NNTH':>10} {'NNT CI':>15}")
    print("-" * 45)
    for acr in acrs:
        if args.effect == 'RR':
            nnt, nnt_lo, nnt_hi, arr = nnt_from_rr(args.value, args.ci_lower, args.ci_upper, acr)
        else:
            nnt, nnt_lo, nnt_hi, arr = nnt_from_or(args.value, args.ci_lower, args.ci_upper, acr)
        label = 'NNTB' if args.value < 1 else 'NNTH'
        print(f"{acr:>7.3f} {arr:>+10d} {label:>4s} {nnt:>5d}  ({nnt_lo:>4d}-{nnt_hi:<4d})")
