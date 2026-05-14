#!/usr/bin/env python3
"""Convert median+IQR to estimated mean+SD using Wan et al. 2014 and Luo et al. 2018."""

import argparse, math

def estimate_mean_wan(median, q1, q3, n):
    a = (q1 + median + q3) / 3
    b = (q1 + 2 * median + q3) / 4
    if n <= 50: return b
    elif n <= 100: return (a + b) / 2
    else: return a

def estimate_sd_wan(median, q1, q3, n):
    iqr = q3 - q1
    if n <= 15: return iqr / 2
    elif n <= 70: return iqr / 4
    elif n <= 200: return iqr / 5
    else: return iqr / 6

def estimate_mean_luo(median, q1, q3, n):
    x = min(n, 1000) / 1000
    if n <= 100:
        w = 0.35 + 0.25 * x
    elif n <= 500:
        w = 0.40 + 0.20 * x
    else:
        w = 0.45 + 0.15 * x
    return (1 - w) * q1 + w * median + (1 - w) * q3

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Median+IQR to mean+SD converter')
    parser.add_argument('--median', type=float, required=True)
    parser.add_argument('--q1', type=float, required=True)
    parser.add_argument('--q3', type=float, required=True)
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--method', choices=['wan', 'luo', 'both'], default='wan')
    args = parser.parse_args()

    mean_w = estimate_mean_wan(args.median, args.q1, args.q3, args.n)
    sd_w = estimate_sd_wan(args.median, args.q1, args.q3, args.n)

    if args.method == 'wan':
        print(f"Estimated Mean (Wan): {mean_w:.4f}")
        print(f"Estimated SD (Wan):  {sd_w:.4f}")
        print(f"Method: Wan et al. 2014 (n={args.n})")
    elif args.method == 'luo':
        mean_l = estimate_mean_luo(args.median, args.q1, args.q3, args.n)
        print(f"Estimated Mean (Luo): {mean_l:.4f}")
        print(f"Estimated SD (Wan):  {sd_w:.4f}")
        print(f"Method: Luo et al. 2018 for mean, Wan et al. 2014 for SD")
    else:
        mean_l = estimate_mean_luo(args.median, args.q1, args.q3, args.n)
        print(f"Wan 2014 - Mean: {mean_w:.4f}, SD: {sd_w:.4f}")
        print(f"Luo 2018 - Mean: {mean_l:.4f}, SD: {sd_w:.4f}")
        print(f"Difference in means: {abs(mean_w - mean_l):.4f}")
