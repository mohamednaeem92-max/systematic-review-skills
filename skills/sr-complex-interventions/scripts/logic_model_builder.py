#!/usr/bin/env python3
"""Interactive logic model builder: prompts for inputs, activities, mechanisms, outcomes, context."""
import argparse, datetime

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Interactive logic model builder')
    parser.add_argument('--output', default='sr-logic-model.md', help='Output markdown file')
    args = parser.parse_args()

    print("=== Logic Model Builder ===")
    print("Enter details for each component. Press Enter with empty input to finish a section.\n")

    inputs = []
    print("INPUTS (resources needed: staff, equipment, training, etc.):")
    while True:
        val = input(f"  Input {len(inputs)+1}: ").strip()
        if not val:
            break
        inputs.append(val)

    activities = []
    print("\nACTIVITIES (what is delivered: sessions, drugs, procedures, etc.):")
    while True:
        val = input(f"  Activity {len(activities)+1}: ").strip()
        if not val:
            break
        activities.append(val)

    mechanisms = []
    print("\nMECHANISMS (how change happens: knowledge, motivation, physiology, etc.):")
    while True:
        val = input(f"  Mechanism {len(mechanisms)+1}: ").strip()
        if not val:
            break
        mechanisms.append(val)

    short_term = []
    print("\nSHORT-TERM OUTCOMES:")
    while True:
        val = input(f"  Short-term outcome {len(short_term)+1}: ").strip()
        if not val:
            break
        short_term.append(val)

    medium_term = []
    print("\nMEDIUM-TERM OUTCOMES:")
    while True:
        val = input(f"  Medium-term outcome {len(medium_term)+1}: ").strip()
        if not val:
            break
        medium_term.append(val)

    long_term = []
    print("\nLONG-TERM OUTCOMES:")
    while True:
        val = input(f"  Long-term outcome {len(long_term)+1}: ").strip()
        if not val:
            break
        long_term.append(val)

    context = []
    print("\nCONTEXTUAL MODERATORS (factors influencing effectiveness: setting, provider type, patient characteristics):")
    while True:
        val = input(f"  Contextual factor {len(context)+1}: ").strip()
        if not val:
            break
        context.append(val)

    # Generate logic model
    lines = []
    lines.append("# Logic Model\n")
    lines.append(f"*Generated: {datetime.date.today().isoformat()}*\n")

    lines.append("## Inputs → Activities → Mechanisms → Outcomes")
    lines.append("")
    lines.append("```")
    lines.append("INPUTS → ACTIVITIES → MECHANISMS → SHORT-TERM → MEDIUM-TERM → LONG-TERM")
    lines.append("                                          ↑")
    lines.append("                                    CONTEXT")
    lines.append("```")

    lines.append("\n## Components\n")

    lines.append("### Inputs")
    for i, item in enumerate(inputs, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Activities")
    for i, item in enumerate(activities, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Mechanisms")
    for i, item in enumerate(mechanisms, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Short-Term Outcomes")
    for i, item in enumerate(short_term, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Medium-Term Outcomes")
    for i, item in enumerate(medium_term, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Long-Term Outcomes")
    for i, item in enumerate(long_term, 1):
        lines.append(f"{i}. {item}")

    lines.append("\n### Contextual Moderators")
    for i, item in enumerate(context, 1):
        lines.append(f"{i}. {item}")

    content = '\n'.join(lines) + '\n'

    with open(args.output, 'w') as f:
        f.write(content)
    print(f"\nLogic model written to: {args.output}")
