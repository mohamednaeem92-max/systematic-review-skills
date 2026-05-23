#!/usr/bin/env python3
"""Extract or impute paired data from crossover trials."""
import argparse, math

def impute_sd_paired(sd_before, sd_after, correlation):
    """Impute SD of paired differences from marginal SDs and correlation."""
    var_paired = sd_before**2 + sd_after**2 - 2 * correlation * sd_before * sd_after
    return math.sqrt(max(var_paired, 0))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Extract or impute paired data from crossover trials')
    sub = parser.add_subparsers(dest='mode', help='Mode: extract or impute')

    # Mode 1: Extract with known paired SD
    p_extract = sub.add_parser('extract', help='Extract with known paired SD')
    p_extract.add_argument('--study', required=True, help='Study identifier')
    p_extract.add_argument('--md', type=float, required=True, help='Mean difference (treatment - control)')
    p_extract.add_argument('--sd-paired', type=float, required=True, help='SD of paired differences')

    # Mode 2: Impute correlation
    p_impute = sub.add_parser('impute', help='Impute correlation between paired measurements')
    p_impute.add_argument('--study', required=True, help='Study identifier')
    p_impute.add_argument('--sd-before', type=float, required=True, help='SD in first period')
    p_impute.add_argument('--sd-after', type=float, required=True, help='SD in second period')
    p_impute.add_argument('--correlation', type=float, default=0.5, help='Assumed correlation (default: 0.5)')

    args = parser.parse_args()

    if args.mode == 'extract':
        print(f"Study: {args.study}")
        print(f"Mean difference: {args.md}")
        print(f"SD of paired differences: {args.sd_paired}")
        se = args.sd_paired / math.sqrt(2)  # per patient, approx
        print(f"Approximate SE: {se:.4f}")
        print(f"Effect ready for meta-analysis: MD = {args.md}, SD = {args.sd_paired}")

    elif args.mode == 'impute':
        sd_paired = impute_sd_paired(args.sd_before, args.sd_after, args.correlation)
        print(f"Study: {args.study}")
        print(f"SD before: {args.sd_before}")
        print(f"SD after: {args.sd_after}")
        print(f"Assumed correlation: {args.correlation}")
        print(f"Imputed SD of paired differences: {sd_paired:.4f}")
        print()
        print(f"Formula: SD_paired = sqrt(SD1² + SD2² - 2 × r × SD1 × SD2)")
        print(f"         = sqrt({args.sd_before}² + {args.sd_after}² - 2 × {args.correlation} × {args.sd_before} × {args.sd_after})")
        print(f"         = {sd_paired:.4f}")
        print()
        print("Sensitivity: consider correlation values of 0.3, 0.5, and 0.7.")

    else:
        parser.print_help()
