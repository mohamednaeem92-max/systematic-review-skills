#!/usr/bin/env python3
"""RevMan Forest Plot Generator.

Input: JSON on stdin
Output: PNG file at specified path

Usage:
  echo '<json>' | python3 revman-forest.py -o forest.png
"""

import json, sys, math, argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def draw_forest(data, output_path):
    studies = data.get("studies", [])
    pooled = data.get("pooled")
    het = data.get("heterogeneity", {})
    measure = data.get("effect_measure", "OR")
    x_label = data.get("x_label", f"{measure}")

    # Determine null value and log scale
    is_log = data.get("scale") == "log"
    null_val = 0 if not is_log else 1
    x_min = data.get("x_min")
    x_max = data.get("x_max")

    n_studies = len(studies)
    if n_studies == 0:
        print(json.dumps({"error": "No studies provided"}))
        sys.exit(1)

    # Sort by TE
    sorted_studies = sorted(studies, key=lambda s: s.get("TE", 0))

    # Calculate plot dimensions
    n_rows = n_studies + (1 if pooled else 0) + 2
    fig_height = max(4, n_rows * 0.45)

    fig, ax = plt.subplots(1, 1, figsize=(10, fig_height))
    fig.patch.set_facecolor("white")

    # Calculate x-axis range
    all_tes = [s["TE"] for s in sorted_studies]
    all_cis = []
    for s in sorted_studies:
        te = s["TE"]
        se = s.get("seTE", 0.1)
        all_cis.append(te - 1.96 * se)
        all_cis.append(te + 1.96 * se)
    if pooled:
        all_tes.append(pooled["TE"])
        all_cis.append(pooled.get("ci_lower", pooled["TE"] - 1.96 * pooled.get("seTE", 0.1)))
        all_cis.append(pooled.get("ci_upper", pooled["TE"] + 1.96 * pooled.get("seTE", 0.1)))

    if x_min is None:
        x_min = min(all_cis + [null_val])
    if x_max is None:
        x_max = max(all_cis + [null_val])

    x_pad = (x_max - x_min) * 0.25
    x_min -= x_pad
    x_max += x_pad

    # Draw
    y_positions = []
    current_y = n_rows - 1

    # Header row
    ax.text(0, current_y, "Study", fontsize=10, fontweight="bold", va="center")
    if is_log:
        ax.text(x_max * 0.85, current_y, f"{measure} (95% CI)", fontsize=8, fontweight="bold", va="center", ha="right")
    else:
        ax.text(x_max * 0.85, current_y, f"{measure} (95% CI)", fontsize=8, fontweight="bold", va="center", ha="right")
    current_y -= 1

    # Study rows
    max_weight = max((s.get("weight", 1) for s in sorted_studies), default=1)

    for i, s in enumerate(sorted_studies):
        y = current_y
        y_positions.append(y)
        label = s.get("label", f"Study {i+1}")
        te = s["TE"]
        se = s.get("seTE", 0.1)
        weight = s.get("weight", 1)
        ci_low = te - 1.96 * se
        ci_high = te + 1.96 * se

        # Study label
        events_text = ""
        if "events_exp" in s and "total_exp" in s:
            e_exp = s["events_exp"]
            t_exp = s["total_exp"]
            e_ctrl = s.get("events_ctrl", 0)
            t_ctrl = s.get("total_ctrl", 0)
            events_text = f"  {e_exp}/{t_exp}  {e_ctrl}/{t_ctrl}"

        ax.text(0, y, f"{label}{events_text}", fontsize=8, va="center")

        # Weight
        ax.text(x_max * 0.6, y, f"{weight:.1f}%", fontsize=8, va="center", ha="right")

        # Effect + CI
        est_text = f"{math.exp(te) if is_log else te:.2f} [{math.exp(ci_low) if is_log else ci_low:.2f}, {math.exp(ci_high) if is_log else ci_high:.2f}]"
        ax.text(x_max * 0.85, y, est_text, fontsize=7, va="center", ha="right")

        # CI line
        ax.plot([ci_low, ci_high], [y, y], color="black", linewidth=1.5, zorder=2)

        # Square for point estimate (size proportional to weight)
        sq_size = 4 + 8 * (weight / max_weight)
        ax.scatter(te, y, s=sq_size**2, color="black", zorder=3, edgecolors="white", linewidth=0.5)

        current_y -= 1

    # Pooled row
    if pooled:
        y = current_y - 0.5
        pooled_te = pooled["TE"]
        pooled_se = pooled.get("seTE", 0.1)
        pooled_ci_low = pooled.get("ci_lower", pooled_te - 1.96 * pooled_se)
        pooled_ci_high = pooled.get("ci_upper", pooled_te + 1.96 * pooled_se)

        # Separator line
        ax.axhline(y=y + 0.6, color="black", linewidth=0.8)

        label = pooled.get("label", "Total (95% CI)")
        ax.text(0, y, label, fontsize=9, fontweight="bold", va="center")

        est_text = f"{math.exp(pooled_te) if is_log else pooled_te:.2f} [{math.exp(pooled_ci_low) if is_log else pooled_ci_low:.2f}, {math.exp(pooled_ci_high) if is_log else pooled_ci_high:.2f}]"
        ax.text(x_max * 0.85, y, est_text, fontsize=8, fontweight="bold", va="center", ha="right")

        # Diamond for pooled estimate
        diamond_center = pooled_te
        diamond_width = (pooled_ci_high - pooled_ci_low) * 0.5
        diamond_height = 0.3
        diamond_x = [diamond_center - diamond_width, diamond_center, diamond_center + diamond_width, diamond_center]
        diamond_y = [y, y + diamond_height, y, y - diamond_height]
        ax.fill(diamond_x, diamond_y, color="black", zorder=4)

        current_y = y

    # Reference line at null
    ax.axvline(x=null_val, color="black", linewidth=1, linestyle="--", alpha=0.6, zorder=1)

    # Heterogeneity annotation
    het_text_parts = []
    het_y = current_y - 0.8
    if "i2" in het:
        het_text_parts.append(f"I² = {het['i2']:.1f}%")
    if "tau2" in het:
        het_text_parts.append(f"τ² = {het['tau2']:.3f}")
    if "p_value" in het:
        het_text_parts.append(f"p = {het['p_value']:.3f}")
    if het_text_parts:
        het_text = "  |  ".join(het_text_parts)
        ax.text(0, het_y, f"Heterogeneity: {het_text}", fontsize=8, va="center", style="italic")

    # Labels
    if is_log:
        ax.set_xlabel(f"{x_label} (log scale)", fontsize=9)
    else:
        ax.set_xlabel(x_label, fontsize=9)

    ax.set_ylabel("")
    ax.set_ylim(-1, n_rows + 0.5)
    ax.set_xlim(x_min, x_max)

    # Customize tick labels for log scale
    if is_log:
        log_vals = [0.1, 0.2, 0.5, 1, 2, 5, 10]
        ax.set_xticks([math.log(v) for v in log_vals])
        ax.set_xticklabels([str(v) for v in log_vals], fontsize=8)
    else:
        ax.tick_params(axis="x", labelsize=8)

    ax.tick_params(axis="y", left=False, labelleft=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    result = {
        "output": output_path,
        "n_studies": n_studies,
        "has_pooled": pooled is not None,
        "heterogeneity": het
    }
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", default="forest_plot.png")
    args = parser.parse_args()

    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON: {e}"}))
        sys.exit(1)

    draw_forest(data, args.output)


if __name__ == "__main__":
    main()
