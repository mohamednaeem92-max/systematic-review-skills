#!/usr/bin/env python3
"""RevMan Export — data package, PRISMA checklist, study tables.

Usage:
  echo '<json-instruction>' | python3 revman-export.py

Input JSON:
  {
    "mode": "data-package|prisma-checklist|study-table|archive",
    "review_dir": "/path/to/reviews/name/"
  }
"""

import json, sys, os, csv, io, tarfile, datetime


def load_studies(review_dir):
    studies_dir = os.path.join(review_dir, ".revman", "studies")
    index_path = os.path.join(studies_dir, "index.json")
    if not os.path.exists(index_path):
        return []
    with open(index_path) as f:
        index = json.load(f)
    studies = []
    for sid in index.get("studies", []):
        spath = os.path.join(studies_dir, f"{sid}.json")
        if os.path.exists(spath):
            with open(spath) as f:
                studies.append(json.load(f))
    return studies


def load_json(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


def write_csv(path, headers, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)


def export_data_package(params):
    review_dir = params["review_dir"]
    out_dir = os.path.join(review_dir, ".revman", "export", "data-package")
    os.makedirs(out_dir, exist_ok=True)

    review = load_json(os.path.join(review_dir, ".revman", "review.json"))
    progress = load_json(os.path.join(review_dir, ".revman", "progress.json"))
    studies = load_studies(review_dir)
    rob = load_json(os.path.join(review_dir, ".revman", "rob", "assessments.json"))
    grade = load_json(os.path.join(review_dir, ".revman", "grade", "sof.json"))

    files_created = []

    # Study characteristics
    if studies:
        headers = ["study_id", "citation", "year", "design", "setting", "country",
                    "sample_size", "population"]
        rows = []
        for s in studies:
            rows.append([s.get("study_id"), s.get("citation"), s.get("year"),
                        s.get("design"), s.get("setting"), s.get("country"),
                        s.get("sample_size"), s.get("population")])
        write_csv(os.path.join(out_dir, "studies.csv"), headers, rows)
        files_created.append("studies.csv")

    # Arm data
    if studies:
        headers = ["study_id", "arm_id", "label", "description", "n"]
        rows = []
        for s in studies:
            for a in s.get("arms", []):
                rows.append([s["study_id"], a["arm_id"], a["label"],
                            a.get("description", ""), a["n"]])
        write_csv(os.path.join(out_dir, "arms.csv"), headers, rows)
        files_created.append("arms.csv")

    # Outcome data
    if studies:
        headers = ["study_id", "outcome_id", "label", "timepoint", "data_type",
                    "arm_id", "value1", "value2"]
        rows = []
        for s in studies:
            for o in s.get("outcomes", []):
                for arm_id, data in o.get("arm_data", {}).items():
                    if o["data_type"] == "dichotomous":
                        v1 = data.get("events", "")
                        v2 = data.get("total", "")
                    else:
                        v1 = data.get("mean", "")
                        v2 = data.get("sd", "")
                    rows.append([s["study_id"], o["outcome_id"], o["label"],
                                o.get("timepoint", ""), o["data_type"],
                                arm_id, v1, v2])
        write_csv(os.path.join(out_dir, "outcomes.csv"), headers, rows)
        files_created.append("outcomes.csv")

    # RoB assessments
    if rob:
        headers = ["study_id", "domain", "judgment", "notes"]
        rows = []
        for sid, assessment in rob.items():
            for domain, data in assessment.items():
                if isinstance(data, dict):
                    rows.append([sid, domain, data.get("judgment", ""),
                                data.get("notes", "")])
        write_csv(os.path.join(out_dir, "risk_of_bias.csv"), headers, rows)
        files_created.append("risk_of_bias.csv")

    # GRADE / SoF
    if grade:
        with open(os.path.join(out_dir, "summary_of_findings.json"), "w") as f:
            json.dump(grade, f, indent=2)
        files_created.append("summary_of_findings.json")

    # Review metadata
    if review:
        with open(os.path.join(out_dir, "review.json"), "w") as f:
            json.dump(review, f, indent=2)
        files_created.append("review.json")

    result = {
        "output_dir": out_dir,
        "files": files_created,
        "n_studies": len(studies)
    }
    print(json.dumps(result, indent=2))


def export_prisma_checklist(params):
    review_dir = params["review_dir"]
    out_dir = os.path.join(review_dir, ".revman", "export")
    os.makedirs(out_dir, exist_ok=True)

    review = load_json(os.path.join(review_dir, ".revman", "review.json"))
    progress = load_json(os.path.join(review_dir, ".revman", "progress.json"))

    ph = progress.get("phase_data", {}) if progress else {}
    title = review.get("title", "Untitled Review") if review else "Untitled Review"

    # Phase-to-item mapping
    phase_to_item = {
        "pico": [4],
        "protocol": [5, 24],
        "search": [6, 7],
        "screening": [8, 16],
        "extraction": [9, 10, 17],
        "rob": [11, 18],
        "synthesis": [12, 13, 19, 20, 21],
        "grade": [14, 15, 22],
        "writing": [23, 25, 26, 27],
    }

    # Build item status from phase completion
    item_status = {}
    for ph_name, items in phase_to_item.items():
        st = ph.get(ph_name, {}).get("status", "not_started")
        for item_num in items:
            item_status[item_num] = st

    # Auto-detect items 1-3 from existing data
    if review and review.get("title"):
        item_status[1] = "completed"
    writing_dir = os.path.join(review_dir, ".revman", "writing")
    if os.path.exists(os.path.join(writing_dir, "abstract.md")):
        item_status[2] = "completed"
    intro_paths = ["introduction.md", "intro.md", "introduction.md"]
    for ip in intro_paths:
        if os.path.exists(os.path.join(writing_dir, ip)):
            item_status[3] = "completed"
            break

    status_icon = {"completed": "✅", "in_progress": "🔄", "not_started": "⬜", "skipped": "⏭️"}

    sections = [
        ("TITLE", [
            ("1", "Title", "Identify the report as a systematic review."),
        ]),
        ("ABSTRACT", [
            ("2", "Abstract", "See PRISMA 2020 for Abstracts checklist."),
        ]),
        ("INTRODUCTION", [
            ("3", "Rationale", "Describe the rationale for the review."),
            ("4", "Objectives", "Provide explicit statement of objectives."),
        ]),
        ("METHODS", [
            ("5", "Eligibility criteria", "Specify inclusion/exclusion criteria."),
            ("6", "Information sources", "Specify all databases, registers, websites."),
            ("7", "Search strategy", "Present full search strategies for at least one database."),
            ("8", "Selection process", "Specify methods used to decide study inclusion."),
            ("9", "Data collection process", "Specify methods used to collect data from reports."),
            ("10", "Data items", "List and define all outcomes and other variables."),
            ("11", "Study risk of bias assessment", "Specify methods used to assess risk of bias."),
            ("12", "Effect measures", "Specify effect measures (e.g. OR, MD)."),
            ("13", "Synthesis methods", "Describe the processes used to synthesise results."),
            ("14", "Reporting bias assessment", "Describe methods to assess reporting bias."),
            ("15", "Certainty assessment", "Describe methods to assess certainty of evidence."),
        ]),
        ("RESULTS", [
            ("16", "Study selection", "Describe results of search and selection process."),
            ("17", "Study characteristics", "Cite each included study and present its characteristics."),
            ("18", "Risk of bias in studies", "Present assessments of risk of bias for each study."),
            ("19", "Results of individual studies", "Present results for all outcomes."),
            ("20", "Results of syntheses", "Present results of all syntheses."),
            ("21", "Reporting biases", "Present assessments of reporting bias."),
            ("22", "Certainty of evidence", "Present assessments of certainty of evidence."),
        ]),
        ("DISCUSSION", [
            ("23", "Discussion", "Provide general interpretation of results."),
        ]),
        ("OTHER", [
            ("24", "Registration and protocol", "Provide registration and protocol information."),
            ("25", "Support", "Describe sources of financial/non-financial support."),
            ("26", "Competing interests", "Declare any competing interests."),
            ("27", "Availability of data", "State availability of data and materials."),
        ]),
    ]

    lines = [
        "# PRISMA 2020 Checklist",
        "",
        f"**Review title:** {title}",
        f"**Generated:** {datetime.datetime.now().isoformat()}",
        "",
    ]

    for heading, items in sections:
        lines.append(f"### {heading}")
        lines.append("")
        lines.append("| # | Checklist Item | Status |")
        lines.append("|---|---|---|")
        for num, topic, desc in items:
            n = int(num)
            st = item_status.get(n, "not_started")
            icon = status_icon.get(st, "⬜")
            lines.append(f"| {num} | {topic}: {desc} | {icon} {st} |")
        lines.append("")

    output_path = os.path.join(out_dir, "prisma_2020_checklist.md")
    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    result = {
        "output": output_path,
        "total_items": 27,
        "completed": sum(1 for v in item_status.values() if v == "completed")
    }
    print(json.dumps(result, indent=2))


def export_study_table(params):
    review_dir = params["review_dir"]
    out_dir = os.path.join(review_dir, ".revman", "export")
    os.makedirs(out_dir, exist_ok=True)

    studies = load_studies(review_dir)
    if not studies:
        print(json.dumps({"error": "No studies to table."}))
        return

    lines = [
        "# Study Characteristics Table",
        "",
        "| Study ID | Citation | Year | Design | Setting | Country | Sample Size | Population | Arms |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for s in studies:
        arms = ", ".join(f"{a['label']} (n={a['n']})" for a in s.get("arms", []))
        lines.append(
            f"| {s['study_id']} | {s.get('citation', '')} | {s.get('year', '')} "
            f"| {s.get('design', '')} | {s.get('setting', '')} "
            f"| {s.get('country', '')} | {s.get('sample_size', '')} "
            f"| {s.get('population', '')} | {arms} |"
        )

    output_path = os.path.join(out_dir, "study_characteristics.md")
    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    result = {
        "output": output_path,
        "n_studies": len(studies)
    }
    print(json.dumps(result, indent=2))


def export_archive(params):
    review_dir = params["review_dir"]
    out_dir = os.path.join(review_dir, ".revman", "export")
    os.makedirs(out_dir, exist_ok=True)

    review_name = os.path.basename(review_dir.rstrip("/"))
    archive_path = os.path.join(out_dir, f"{review_name}-archive.tar.gz")

    with tarfile.open(archive_path, "w:gz") as tar:
        revman_dir = os.path.join(review_dir, ".revman")
        if os.path.exists(revman_dir):
            tar.add(revman_dir, arcname=f"{review_name}/data")

        # Add generated images
        for ext in ["*.png"]:
            import glob
            for f in glob.glob(os.path.join(review_dir, "*.png")):
                tar.add(f, arcname=f"{review_name}/{os.path.basename(f)}")
        for f in glob.glob(os.path.join(review_dir, "manuscripts", "*.md")):
            tar.add(f, arcname=f"{review_name}/manuscript/{os.path.basename(f)}")

    result = {
        "output": archive_path,
        "size_bytes": os.path.getsize(archive_path)
    }
    print(json.dumps(result, indent=2))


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
        "data-package": export_data_package,
        "prisma-checklist": export_prisma_checklist,
        "study-table": export_study_table,
        "archive": export_archive,
    }

    handler = handlers.get(mode)
    if not handler:
        print(json.dumps({"error": f"Unknown mode: {mode}"}))
        sys.exit(1)

    try:
        handler(params)
    except Exception as e:
        print(json.dumps({"error": str(e)}))


if __name__ == "__main__":
    main()
