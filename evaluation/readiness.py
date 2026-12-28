"""Check completeness of a public evidence declaration using Python 3.10+."""
import argparse
import json
from pathlib import Path

from .scorecard import read_fields

TEMPLATE = Path(__file__).resolve().parents[1] / "examples" / "readiness.json"
GATES = (
    ("G1", "Observation", ("version_identified", "access_observed", "coverage_checked")),
    ("G2", "Opportunity", ("decision_reversible", "protection_in_time")),
    ("G3", "Comparison", ("strongest_control_named", "conditions_matched")),
    ("G4", "Added value", ("ordinary_rule_compared", "without_feedback_compared")),
    ("G5", "Outcomes", ("independent_adaptation_measured", "first_losses_measured",
                        "legitimate_completion_measured")),
    ("G6", "Confirmation", ("independent_reproduction", "fresh_check", "prior_work_review")),
)


def check(data):
    """Report declared coverage and gaps. Never infer success from completeness."""
    if type(data) is not dict or set(data) != {key for key, _, _ in GATES}:
        raise ValueError("Provide exactly the six gate IDs in the template")
    rows = []
    for key, label, fields in GATES:
        group = data[key]
        if type(group) is not dict or set(group) != set(fields):
            raise ValueError(f"{key} must contain exactly the template fields")
        if any(v is not None and type(v) is not bool for v in group.values()):
            raise ValueError(f"{key} accepts only true, false or null")
        gaps = [field for field in fields if group[field] is False]
        unknown = [field for field in fields if group[field] is None]
        rows.append((key, label, gaps, unknown))
    return rows


def report(data):
    lines = ["Aegis | Evidence checklist"]
    first = None
    for key, label, gaps, unknown in check(data):
        if gaps or unknown:
            first = first or key
        parts = []
        if gaps:
            parts.append("missing: " + ", ".join(gaps))
        if unknown:
            parts.append("unknown: " + ", ".join(unknown))
        lines.append(f"{key} {label} | " + (" | ".join(parts) or "all items declared"))
    lines.append("First incomplete gate: " + (first or "none declared"))
    lines.append("Self-report only. Evidence quality, outcomes and approval require separate review.")
    return "\n".join(lines)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path, nargs="?", default=TEMPLATE)
    args = cli.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=read_fields)
        print(report(data))
    except (ValueError, OSError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
