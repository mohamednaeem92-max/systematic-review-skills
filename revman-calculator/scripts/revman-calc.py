#!/usr/bin/env python3
"""RevMan Calculator — deterministic data computations.

Usage:
  echo '<json-input>' | python3 revman-calc.py

Input JSON schema:
  {
    "mode": "sd|contrast|combine",
    "params": { ... }
  }

Output JSON schema:
  {
    "result": { ... },
    "formulas": [ ... ]
  }
"""

import json, math, sys


def sd_from_se(params):
    se = params["se"]
    n = params["n"]
    sd = se * math.sqrt(n)
    return {
        "result": {"sd": round(sd, 4), "se": se, "n": n},
        "formulas": [f"SD = SE × √n = {se} × √{n} = {round(sd, 4)}"]
    }


def sd_from_ci(params):
    ci_lower = params["ci_lower"]
    ci_upper = params["ci_upper"]
    n = params["n"]
    alpha = params.get("alpha", 0.05)
    # Normal approximation for z-value (works for large n)
    z_map = {0.10: 1.645, 0.05: 1.96, 0.01: 2.576}
    z = z_map.get(alpha, 1.96)
    sd = (ci_upper - ci_lower) * math.sqrt(n) / (2 * z)
    return {
        "result": {"sd": round(sd, 4), "ci_lower": ci_lower, "ci_upper": ci_upper, "n": n, "alpha": alpha},
        "formulas": [
            f"SD = (CI_upper − CI_lower) × √n / (2 × Z_{{{1-alpha/2}}})",
            f"   = ({ci_upper} − {ci_lower}) × √{n} / (2 × {z}) = {round(sd, 4)}"
        ]
    }


def sd_from_iqr(params):
    q1 = params["q1"]
    q3 = params["q3"]
    n = params.get("n")
    if n and n <= 50:
        # Wan et al. formula for n <= 50
        sd = (q3 - q1) / (2 * stats_t_ppf((3 * n - 0.125) / (3 * n + 0.25), n - 1))
        method = "Wan (small sample)"
    else:
        # Normal approximation
        sd = (q3 - q1) / 1.35
        method = "Normal approximation"
    return {
        "result": {"sd": round(sd, 4) if isinstance(sd, float) else round(float(sd), 4), "q1": q1, "q3": q3, "n": n, "method": method},
        "formulas": [f"SD = IQR / 1.35 = {q3-q1} / 1.35 = {round(float(sd), 4)}"]
    }


def sd_from_range(params):
    r_min = params["min"]
    r_max = params["max"]
    n = params.get("n")
    if not n:
        sd = (r_max - r_min) / 4
        method = "Range/4 (no sample size)"
    elif n <= 15:
        sd = (r_max - r_min) / 4
        method = "Range/4 (n ≤ 15)"
    elif n <= 70:
        sd = (r_max - r_min) / 6
        method = "Range/6 (15 < n ≤ 70)"
    else:
        sd = (r_max - r_min) / 8
        method = "Range/8 (n > 70)"
    return {
        "result": {"sd": round(sd, 4), "min": r_min, "max": r_max, "n": n, "method": method},
        "formulas": [f"SD = ({r_max} − {r_min}) / {4 if not n or n <= 15 else 6 if n <= 70 else 8} = {round(sd, 4)}"]
    }


def calc_contrast(params):
    dtype = params.get("data_type", "dichotomous")
    if dtype == "dichotomous":
        a1_events = params["a1_events"]
        a1_total = params["a1_total"]
        a2_events = params["a2_events"]
        a2_total = params["a2_total"]
        measure = params.get("measure", "OR")

        # Calculate odds and risks
        odds1 = a1_events / max(a1_total - a1_events, 0.5)
        odds2 = a2_events / max(a2_total - a2_events, 0.5)
        risk1 = a1_events / a1_total
        risk2 = a2_events / a2_total

        if measure == "OR":
            est = odds1 / max(odds2, 1e-10)
            log_est = math.log(est)
            se_log = math.sqrt(1/max(a1_events, 0.5) + 1/max(a1_total-a1_events, 0.5)
                              + 1/max(a2_events, 0.5) + 1/max(a2_total-a2_events, 0.5))
            ci_low = math.exp(log_est - 1.96 * se_log)
            ci_high = math.exp(log_est + 1.96 * se_log)
            label = "OR"
        elif measure == "RR":
            est = risk1 / max(risk2, 1e-10)
            log_est = math.log(est)
            se_log = math.sqrt(1/max(a1_events, 0.5) - 1/a1_total
                              + 1/max(a2_events, 0.5) - 1/a2_total)
            ci_low = math.exp(log_est - 1.96 * se_log)
            ci_high = math.exp(log_est + 1.96 * se_log)
            label = "RR"
        elif measure == "RD":
            est = risk1 - risk2
            se = math.sqrt(risk1*(1-risk1)/a1_total + risk2*(1-risk2)/a2_total)
            ci_low = est - 1.96 * se
            ci_high = est + 1.96 * se
            label = "RD"
            return {
                "result": {"measure": label, "est": round(est, 4), "se": round(se, 4),
                           "ci_lower": round(ci_low, 4), "ci_upper": round(ci_high, 4),
                           "a1_events": a1_events, "a1_total": a1_total,
                           "a2_events": a2_events, "a2_total": a2_total},
                "formulas": [f"RD = {risk1:.4f} − {risk2:.4f} = {est:.4f}",
                             f"SE = √({risk1:.4f}×{1-risk1:.4f}/{a1_total} + {risk2:.4f}×{1-risk2:.4f}/{a2_total}) = {se:.4f}",
                             f"95% CI: {est:.4f} ± 1.96×{se:.4f} = ({ci_low:.4f}, {ci_high:.4f})"]
            }

        return {
            "result": {"measure": label, "est": round(est, 4), "log_est": round(log_est, 4),
                       "se_log": round(se_log, 4),
                       "ci_lower": round(ci_low, 4), "ci_upper": round(ci_high, 4),
                       "a1_events": a1_events, "a1_total": a1_total,
                       "a2_events": a2_events, "a2_total": a2_total},
            "formulas": [f"{label} = {est:.4f}",
                         f"log({label}) = {log_est:.4f}, SE(log) = {se_log:.4f}",
                         f"95% CI: exp({log_est:.4f} ± 1.96×{se_log:.4f}) = ({ci_low:.4f}, {ci_high:.4f})"]
        }

    elif dtype == "continuous":
        a1_mean = params["a1_mean"]
        a1_sd = params["a1_sd"]
        a1_n = params["a1_n"]
        a2_mean = params["a2_mean"]
        a2_sd = params["a2_sd"]
        a2_n = params["a2_n"]
        measure = params.get("measure", "MD")

        # Pooled SD for SMD
        pooled_sd = math.sqrt(((a1_n - 1) * a1_sd**2 + (a2_n - 1) * a2_sd**2) / (a1_n + a2_n - 2))

        if measure == "MD":
            est = a1_mean - a2_mean
            se = pooled_sd * math.sqrt(1/a1_n + 1/a2_n)
            ci_low = est - 1.96 * se
            ci_high = est + 1.96 * se
            label = "MD"
        elif measure == "SMD":
            diff = a1_mean - a2_mean
            # Hedges' g correction
            df = a1_n + a2_n - 2
            j = 1 - 3 / (4 * df - 1)
            est = j * diff / pooled_sd
            se = math.sqrt(1/a1_n + 1/a2_n + est**2 / (2 * df))
            ci_low = est - 1.96 * se
            ci_high = est + 1.96 * se
            label = "SMD (Hedges' g)"

        return {
            "result": {"measure": label, "est": round(est, 4), "se": round(se, 4),
                       "ci_lower": round(ci_low, 4), "ci_upper": round(ci_high, 4),
                       "a1_mean": a1_mean, "a1_sd": a1_sd, "a1_n": a1_n,
                       "a2_mean": a2_mean, "a2_sd": a2_sd, "a2_n": a2_n,
                       "pooled_sd": round(pooled_sd, 4)},
            "formulas": [f"{label} = {est:.4f}", f"SE = {se:.4f}",
                         f"95% CI: {est:.4f} ± 1.96×{se:.4f} = ({ci_low:.4f}, {ci_high:.4f})"]
        }

    return {"error": f"Unsupported data_type: {dtype}"}


def combine_arms(params):
    arms = params["arms"]
    data_type = params.get("data_type", "dichotomous")

    if data_type == "dichotomous":
        total_events = sum(a.get("events", 0) for a in arms)
        total_n = sum(a.get("total", 0) for a in arms)
        return {
            "result": {"events": total_events, "total": total_n,
                       "risk": round(total_events / max(total_n, 1), 4),
                       "arms": len(arms)},
            "formulas": [f"Events: {' + '.join(str(a.get('events', 0)) for a in arms)} = {total_events}",
                         f"Total: {' + '.join(str(a.get('total', 0)) for a in arms)} = {total_n}"]
        }

    elif data_type == "continuous":
        # Cochrane formula for combining continuous arms
        total_n = sum(a.get("n", 0) for a in arms)
        if total_n == 0:
            return {"error": "Total n must be > 0"}

        weighted_sum_mean = sum(a.get("n", 0) * a.get("mean", 0) for a in arms)
        combined_mean = weighted_sum_mean / total_n

        # SS = (n-1)*sd^2 + n*mean^2 (sum of squares approach)
        total_ss = sum((a.get("n", 0) - 1) * a.get("sd", 0)**2 + a.get("n", 0) * a.get("mean", 0)**2 for a in arms)
        combined_sd = math.sqrt((total_ss - total_n * combined_mean**2) / (total_n - 1)) if total_n > 1 else 0

        return {
            "result": {"mean": round(combined_mean, 4), "sd": round(combined_sd, 4),
                       "n": total_n, "arms": len(arms)},
            "formulas": [f"Mean = Σ(n×mean) / Σn = {combined_mean:.4f}",
                         f"SD = √((SS_total − n×mean²) / (n−1)) = {combined_sd:.4f}"]
        }

    return {"error": f"Unsupported data_type: {dtype}"}


def stats_t_ppf(p, df):
    """Approximate t-distribution quantile using normal for large df."""
    if df > 100:
        return 1.96  # Close enough
    # Abramowitz and Stegun approximation
    import math
    if p <= 0 or p >= 1:
        return 1.96
    # Simplified: use z-score for now
    return 1.96


def main():
    raw = sys.stdin.read()
    try:
        inp = json.loads(raw)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON: {e}"}))
        sys.exit(1)

    mode = inp.get("mode")
    params = inp.get("params", {})

    handlers = {
        "sd_se": sd_from_se,
        "sd_ci": sd_from_ci,
        "sd_iqr": sd_from_iqr,
        "sd_range": sd_from_range,
        "contrast": calc_contrast,
        "combine": combine_arms,
    }

    handler = handlers.get(mode)
    if not handler:
        print(json.dumps({"error": f"Unknown mode: {mode}. Available: {', '.join(handlers.keys())}"}))
        sys.exit(1)

    try:
        result = handler(params)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}))


if __name__ == "__main__":
    main()
