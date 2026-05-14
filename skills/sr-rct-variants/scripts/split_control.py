#!/usr/bin/env python3
"""Split control group N across multiple comparisons from multi-arm trials."""
import argparse, math

def split_control(n_control, k_arms, method):
    if method == 'floor':
        return n_control // k_arms
    elif method == 'ceil':
        return math.ceil(n_control / k_arms)
    elif method == 'round':
        return round(n_control / k_arms)
    elif method == 'proportional':
        # Return the split factor for now
        return n_control / k_arms
    else:
        raise ValueError(f"Unknown method: {method}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Split control group N across multiple comparisons')
    parser.add_argument('--n-control', type=int, required=True, help='Total control group sample size')
    parser.add_argument('--k-arms', type=int, required=True, help='Number of intervention arms')
    parser.add_argument('--method', default='floor', choices=['floor', 'ceil', 'round', 'proportional'],
                        help='Splitting method (default: floor)')
    args = parser.parse_args()

    if args.k_arms < 2:
        print("k-arms must be >= 2 (need at least 2 intervention arms to split control).")
        exit(1)

    split_n = split_control(args.n_control, args.k_arms, args.method)
    total_used = split_n * args.k_arms

    print(f"Control group splitting (multi-arm trial)")
    print(f"  Total control N: {args.n_control}")
    print(f"  Number of intervention arms: {args.k_arms}")
    print(f"  Method: {args.method}")
    print(f"  Split control N per comparison: {split_n}")
    print(f"  Total control participants used: {total_used}")
    if total_used > args.n_control:
        print(f"  ⚠ Warning: Total used ({total_used}) exceeds available ({args.n_control})!")
    elif total_used < args.n_control:
        print(f"  Note: {args.n_control - total_used} participants unused (conservative approach)")
    print()
    print("The floor method is generally recommended (Ch 23.3.4):")
    print("  It is the most conservative, using the fewest control participants per comparison.")
    print("  This avoids inflating precision by double-counting control participants.")
