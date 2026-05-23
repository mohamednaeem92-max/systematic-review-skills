#!/usr/bin/env python3
"""RevMan Funnel Plot Generator.

Input: JSON on stdin
Output: PNG file at specified path

Usage:
  echo '<json>' | python3 revman-funnel.py -o funnel.png
"""

import json, sys, math, argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def draw_funnel(data, output_path):
    studies = data.get("studies", [])
    measure = data.get("effect_measure", "OR")
    x_label = data.get("x_label", f"{measure}")
    is_log = data.get("scale") == "log"

    n_studies = len(studies)
    if n_studies == 0:
        print(json.dumps({"error": "No studies provided"}))
        sys.exit(1)

    # Sort by SE for plotting order
    sorted_studies = sorted(studies, key=lambda s: s.get("seTE", 0))

    tes = np.array([s["TE"] for s in sorted_studies])
    ses = np.array([s.get("seTE", 0.1) for s in sorted_studies])
    labels = [s.get("label", f"Study {i+1}") for i, s in enumerate(sorted_studies)]

    # Pooled estimate (median or specified)
    pooled_te = data.get("pooled_te", np.median(tes))

    # Create figure
    fig, ax = plt.subplots(1, 1, figsize=(8, 7))
    fig.patch.set_facecolor("white")

    # Plot studies
    ax.scatter(tes, ses, s=30, color="black", zorder=3, alpha=0.8)

    # Pseudo-95% CI lines
    max_se = max(ses) * 1.15
    x_range = max(abs(tes - pooled_te)) * 1.5
    x_vals = np.linspace(pooled_te - x_range, pooled_te + x_range, 200)

    # Funnel: se as function of TE (inverted funnel shape)
    ci_line = 1.96
    funnel_upper = pooled_te + ci_line * x_vals / x_vals  # horizontal CI boundaries
    funnel_lower = pooled_te - ci_line * x_vals / x_vals

    # Actually: the funnel shows the region where studies would fall given SE
    # For a given SE, the 95% CI is pooled_te ± 1.96*SE
    # So we draw the lines se = f(TE)
    # TE vs SE: plot CI boundaries as lines from [pooled_te - 1.96*max_se] to [pooled_te + 1.96*max_se]

    se_line = np.linspace(0, max_se, 200)

    # Left CI boundary
    left_boundary = pooled_te - 1.96 * se_line
    ax.plot(left_boundary, se_line, color="black", linewidth=1, linestyle="--", alpha=0.5)

    # Right CI boundary
    right_boundary = pooled_te + 1.96 * se_line
    ax.plot(right_boundary, se_line, color="black", linewidth=1, linestyle="--", alpha=0.5)

    # Vertical line at pooled estimate
    ax.axvline(x=pooled_te, color="black", linewidth=1, linestyle="-", alpha=0.4)

    # Egger's test
    egger = data.get("egger")
    if egger:
        egger_text = f"Egger's test: intercept = {egger.get('intercept', 0):.3f}"
        egger_text += f"\np = {egger.get('p_value', 1):.3f}"
        ax.text(0.02, 0.95, egger_text, transform=ax.transAxes, fontsize=9,
                va="top", ha="left", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

    # Or compute Egger's test if enough studies
    if n_studies >= 3 and not egger:
        # Egger's regression: TE/seTE ~ 1/seTE
        precision = 1.0 / ses
        y = tes / ses
        slope, intercept, r_value, p_value, std_err = stats.linregress(precision, y)
        egger_text = f"Egger's test: intercept = {intercept:.3f}"
        egger_text += f"\np = {p_value:.3f}"
        ax.text(0.02, 0.95, egger_text, transform=ax.transAxes, fontsize=9,
                va="top", ha="left", bbox=dict(boxstyle="round", facecolor="white", alpha=0.8))

    # Axes
    ax.set_xlabel(x_label, fontsize=10)
    ax.set_ylabel("Standard Error", fontsize=10)
    ax.invert_yaxis()

    # Custom x-axis for log scale
    if is_log:
        log_vals = [0.1, 0.2, 0.5, 1, 2, 5, 10]
        ax.set_xticks([math.log(v) for v in log_vals])
        ax.set_xticklabels([str(v) for v in log_vals], fontsize=8)

    ax.tick_params(labelsize=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    result = {
        "output": output_path,
        "n_studies": n_studies
    }
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", default="funnel_plot.png")
    args = parser.parse_args()

    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON: {e}"}))
        sys.exit(1)

    draw_funnel(data, args.output)


if __name__ == "__main__":
    main()
