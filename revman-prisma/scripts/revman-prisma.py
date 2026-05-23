#!/usr/bin/env python3
"""RevMan PRISMA 2020 Flow Diagram Generator.

Input: JSON on stdin
Output: PNG + SVG files

Usage:
  echo '<json>' | python3 revman-prisma.py -o PRISMA_2020_flow
"""

import json, sys, argparse
from PIL import Image, ImageDraw, ImageFont


def draw_prisma(data, output_base):
    # PRISMA 2020 flow numbers
    identification = data.get("identification", {})
    screening = data.get("screening", {})
    inclusion = data.get("inclusion", {})

    records_identified = identification.get("records_identified", 0)
    records_duplicates = identification.get("duplicates_removed", 0)
    records_after_dedup = records_identified - records_duplicates
    records_screened = screening.get("records_screened", records_after_dedup)
    records_excluded = screening.get("records_excluded", 0)
    reports_sought = screening.get("reports_sought", records_screened - records_excluded)
    reports_not_retrieved = screening.get("reports_not_retrieved", 0)
    reports_assessed = screening.get("reports_assessed", reports_sought - reports_not_retrieved)
    reports_excluded = screening.get("reports_excluded", 0)
    studies_included = inclusion.get("studies_included", reports_assessed - reports_excluded)
    reports_included = inclusion.get("reports_included", studies_included)

    # Canvas
    width = 900
    box_w = 340
    box_h = 50
    small_box_h = 40

    # Calculate height dynamically
    levels = []
    levels.append((f"Records identified from\ndatabases (n = {records_identified})", box_h))
    levels.append((f"Records after duplicates removed\n(n = {records_after_dedup})", small_box_h))
    levels.append((f"Records screened\n(n = {records_screened})", box_h))
    levels.append((f"Reports sought for retrieval\n(n = {reports_sought})", small_box_h))
    levels.append((f"Reports assessed for eligibility\n(n = {reports_assessed})", box_h))

    # Exclusion side boxes
    exclusion_boxes = []
    if records_excluded > 0:
        exclusion_boxes.append((3, f"Records excluded\n(n = {records_excluded})"))
    if reports_not_retrieved > 0:
        exclusion_boxes.append((4, f"Reports not retrieved\n(n = {reports_not_retrieved})"))
    if reports_excluded > 0:
        exclusion_boxes.append((5, f"Reports excluded:\n(n = {reports_excluded})"))

    # Included
    levels.append((f"Studies included in review\n(n = {studies_included})", box_h + 10))

    gap = 20
    header_h = 50
    total_h = header_h + sum(h + gap for _, h in levels) + 80
    total_w = width

    img = Image.new("RGB", (total_w, total_h), "white")
    draw = ImageDraw.Draw(img)

    # Fonts
    try:
        font_l = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        font_m = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
        font_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except Exception:
        font_l = ImageFont.load_default()
        font_m = font_l
        font_s = font_l

    # Title
    draw.text((total_w // 2, 12), "PRISMA 2020 Flow Diagram", fill="black", font=font_l, anchor="mt")

    # Section labels
    section_labels = {
        0: "IDENTIFICATION",
        2: "SCREENING",
        5: "INCLUDED"
    }
    section_y_positions = {}

    y = header_h + 10

    # Arrow function
    def arrow_down(x1, y1, x2, y2):
        draw.line([(x1, y1), (x2, y1), (x2, y2)], fill="black", width=2)
        # Arrowhead
        draw.polygon([(x2 - 6, y2 - 8), (x2 + 6, y2 - 8), (x2, y2)], fill="black")

    # Draw main flow boxes
    box_centers = []
    for i, (text, h) in enumerate(levels):
        section_y_positions[i] = y
        cx = total_w // 2
        bx = cx - box_w // 2
        by = y
        draw.rectangle([bx, by, bx + box_w, by + h], outline="black", fill="#f0f0f0", width=2)
        draw.text((cx, by + h // 2), text, fill="black", font=font_m, anchor="mm")
        box_centers.append((cx, by + h // 2))
        y += h + gap

    # Section labels on the left
    for level_idx, label in section_labels.items():
        sy = section_y_positions.get(level_idx, 0) + 10
        draw.text((15, sy), label, fill="#666666", font=font_s)

    # Arrows between boxes
    for i in range(len(box_centers) - 1):
        x1, y1 = box_centers[i]
        x2, y2 = box_centers[i + 1]
        arrow_down(x1, y1 + levels[i][1] // 2, x2, y2 - levels[i + 1][1] // 2)

    # Exclusion side boxes
    side_box_w = box_w * 0.65
    for level_idx, text in exclusion_boxes:
        cx = total_w // 2
        bx = cx + box_w // 2 + 30
        by = section_y_positions[level_idx] + 5
        draw.rectangle([bx, by, bx + int(side_box_w), by + small_box_h], outline="black", fill="#ffe0e0", width=1)
        draw.text((bx + int(side_box_w) // 2, by + small_box_h // 2), text, fill="black", font=font_s, anchor="mm")

        # Arrow from main box to exclusion box
        main_cx = cx
        main_by = section_y_positions[level_idx] + levels[level_idx][1] // 2
        draw.line([(main_cx + box_w // 2, main_by), (bx, main_by)], fill="black", width=1)

    # Included box extra emphasis
    last_y = box_centers[-1][1]
    draw.rectangle(
        [total_w // 2 - box_w // 2 - 3, last_y - levels[-1][1] // 2 - 3,
         total_w // 2 + box_w // 2 + 3, last_y + levels[-1][1] // 2 + 3],
        outline="black", fill="#e0ffe0", width=3
    )
    draw.text((total_w // 2, last_y), levels[-1][0], fill="black", font=font_l, anchor="mm")

    # Save
    png_path = f"{output_base}.png"
    img.save(png_path, "PNG")

    result = {
        "output_png": png_path,
        "studies_included": studies_included
    }
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", default="PRISMA_2020_flow")
    args = parser.parse_args()

    raw = sys.stdin.read()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON: {e}"}))
        sys.exit(1)

    draw_prisma(data, args.output)


if __name__ == "__main__":
    main()
