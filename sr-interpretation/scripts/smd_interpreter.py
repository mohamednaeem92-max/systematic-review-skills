#!/usr/bin/env python3
"""SMD interpreter: re-express SMD in natural units or MID units — Cochrane Handbook Ch 15.5"""
import argparse

def smd_to_md(smd, pooled_sd):
    return smd * pooled_sd

def smd_to_mid_units(smd, mid):
    return smd / mid

def interpret_smd(smd):
    s = abs(smd)
    if s < 0.2: return "Negligible (SMD < 0.2)"
    elif s < 0.5: return "Small (SMD 0.2-0.5)"
    elif s < 0.8: return "Moderate (SMD 0.5-0.8)"
    else: return "Large (SMD > 0.8)"

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='SMD interpreter')
    parser.add_argument('--smd', type=float, required=True)
    parser.add_argument('--pooled-sd', type=float, help='Pooled SD for re-expressing in natural units')
    parser.add_argument('--mid', type=float, help='Minimal Important Difference for clinical significance')
    args = parser.parse_args()

    print(f"SMD: {args.smd}")
    print(f"Magnitude: {interpret_smd(args.smd)}")

    if args.pooled_sd:
        md = smd_to_md(args.smd, args.pooled_sd)
        print(f"Re-expressed MD: {md:.2f} (on the original scale with SD={args.pooled_sd})")

    if args.mid:
        mid_units = smd_to_mid_units(args.smd, args.mid)
        print(f"In MID units: {mid_units:.2f} MIDs")
        if abs(mid_units) >= 1:
            print("CLINICAL SIGNIFICANCE: Effect exceeds one MID — likely clinically meaningful")
        else:
            print("CLINICAL SIGNIFICANCE: Effect does not reach one MID — clinical importance uncertain")
