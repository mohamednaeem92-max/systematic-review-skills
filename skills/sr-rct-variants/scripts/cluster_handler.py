#!/usr/bin/env python3
"""Handle cluster trial data: ICC imputation, ESS computation — Cochrane Handbook Ch 23.1"""
import argparse, math

def compute_ess(n, m, icc):
    deff = 1 + (m - 1) * icc
    ess = n / deff
    return round(ess), round(deff, 4)

def impute_icc(outcome_type):
    icc_estimates = {
        'mortality': 0.01,
        'mortality_icu': 0.02,
        'length_of_stay': 0.05,
        'los_icu': 0.08,
        'readmission': 0.03,
        'physiological': 0.04,
        'process_of_care': 0.10,
        'patient_satisfaction': 0.08,
        'quality_of_life': 0.03,
        'infection_rate': 0.05,
    }
    return icc_estimates.get(outcome_type.lower(), 0.05)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Cluster trial handler')
    sub = parser.add_subparsers(dest='command')

    # Extract ESS
    ess_parser = sub.add_parser('ess')
    ess_parser.add_argument('--n', type=int, required=True, help='Total N')
    ess_parser.add_argument('--m', type=int, required=True, help='Average cluster size')
    ess_parser.add_argument('--icc', type=float, help='ICC (if known)')
    ess_parser.add_argument('--outcome', help='Outcome type for ICC imputation')

    # Impute ICC
    impute_parser = sub.add_parser('impute')
    impute_parser.add_argument('--outcome', required=True)

    args = parser.parse_args()

    if args.command == 'ess':
        icc = args.icc if args.icc is not None else impute_icc(args.outcome or 'mortality')
        ess, deff = compute_ess(args.n, args.m, icc)
        print(f"Total N: {args.n}, Clusters: {args.m}, ICC: {icc}")
        print(f"Design Effect: {deff}")
        print(f"Effective Sample Size: {ess}")
        if ess < args.n / 2:
            print("WARNING: ESS is <50% of total N — clustering has substantial impact.")

    elif args.command == 'impute':
        icc = impute_icc(args.outcome)
        print(f"Imputed ICC for '{args.outcome}': {icc}")
        print("Source: Published ICC estimates from cluster RCTs (Ch 23.1)")
        print("Sensitivity recommended: test ICC ±50%")
