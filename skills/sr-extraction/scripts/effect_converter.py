#!/usr/bin/env python3
"""Convert between effect sizes: OR, RR, SMD, HR."""

import argparse, math

def or_to_rr(or_val, control_risk):
    return or_val / (1 - control_risk + or_val * control_risk)

def rr_to_or(rr_val, control_risk):
    return rr_val * (1 - control_risk) / (1 - rr_val * control_risk)

def or_to_smd(or_val):
    return math.log(or_val) * math.sqrt(3) / math.pi

def smd_to_or(smd_val):
    return math.exp(smd_val * math.pi / math.sqrt(3))

def or_to_hr(or_val, event_rate):
    ln_or = math.log(or_val)
    return math.exp(ln_or * 0.5 / (1 - 0.5 * (1 - event_rate)))

def rr_to_smd(rr_val, control_risk):
    # Convert RR→OR→SMD
    or_val = rr_to_or(rr_val, control_risk)
    return or_to_smd(or_val)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Effect size converter')
    parser.add_argument('--from-type', choices=['or', 'rr', 'smd', 'hr'], required=True)
    parser.add_argument('--to-type', choices=['or', 'rr', 'smd', 'hr'], required=True)
    parser.add_argument('--value', type=float, required=True)
    parser.add_argument('--control-risk', type=float, help='Control group event rate')
    parser.add_argument('--event-rate', type=float, help='Overall event rate (for OR→HR)')
    args = parser.parse_args()

    result = None
    formula = ""

    if args.from_type == 'or' and args.to_type == 'rr':
        if args.control_risk is None:
            print("ERROR: --control-risk required for OR→RR")
            exit(1)
        result = or_to_rr(args.value, args.control_risk)
        formula = f"RR = OR / (1 - P0 + OR × P0) = {args.value} / (1 - {args.control_risk} + {args.value} × {args.control_risk})"

    elif args.from_type == 'rr' and args.to_type == 'or':
        if args.control_risk is None:
            print("ERROR: --control-risk required for RR→OR")
            exit(1)
        result = rr_to_or(args.value, args.control_risk)
        formula = f"OR = RR × (1 - P0) / (1 - RR × P0) = {args.value} × (1 - {args.control_risk}) / (1 - {args.value} × {args.control_risk})"

    elif args.from_type == 'or' and args.to_type == 'smd':
        result = or_to_smd(args.value)
        formula = f"SMD = ln(OR) × √3 / π = ln({args.value}) × √3 / π"

    elif args.from_type == 'smd' and args.to_type == 'or':
        result = smd_to_or(args.value)
        formula = f"OR = exp(SMD × π / √3) = exp({args.value} × π / √3)"

    elif args.from_type == 'or' and args.to_type == 'hr':
        if args.event_rate is None:
            print("ERROR: --event-rate required for OR→HR")
            exit(1)
        result = or_to_hr(args.value, args.event_rate)
        formula = f"HR ≈ exp(ln(OR) × 0.5 / (1 - 0.5 × (1 - P))) = exp(ln({args.value}) × 0.5 / (1 - 0.5 × (1 - {args.event_rate})))"

    elif args.from_type == 'rr' and args.to_type == 'smd':
        if args.control_risk is None:
            print("ERROR: --control-risk required for RR→SMD")
            exit(1)
        result = rr_to_smd(args.value, args.control_risk)
        formula = f"SMD ≈ via OR conversion"

    else:
        print(f"Conversion {args.from_type}→{args.to_type} not implemented")
        exit(1)

    print(f"Result: {result:.4f}")
    print(f"Formula: {formula}")
