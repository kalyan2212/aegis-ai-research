"""Summarize the published, rounded delay scores. No model is invoked."""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

TABLE = Path(__file__).resolve().parents[1] / "examples" / "delay.csv"
SEEDS = {"original": {127, 331, 509}, "fresh": set(range(600, 612))}


def summarize(path=TABLE):
    scores = {name: {} for name in SEEDS}
    with Path(path).open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        if next(reader, None) != ["cohort", "seed", "fixed", "rule", "neural"]:
            raise ValueError("Unexpected columns")
        for cohort, seed, fixed, rule, neural in reader:
            key = int(seed)
            if key not in SEEDS.get(cohort, ()) or key in scores[cohort]:
                raise ValueError("Unknown, misplaced or duplicate seed")
            try:
                costs = tuple(map(Decimal, (fixed, rule, neural)))
            except InvalidOperation as exc:
                raise ValueError("Invalid cost") from exc
            if any(not x.is_finite() or x < 0 for x in costs):
                raise ValueError("Costs must be finite and nonnegative")
            scores[cohort][key] = costs
    result = {}
    for cohort, entries in scores.items():
        if set(entries) != SEEDS[cohort]:
            raise ValueError("Incomplete cohort")
        rows = list(entries.values())
        result[cohort] = {
            "n": len(rows),
            "means": [sum(col) / len(rows) for col in zip(*rows)],
            "rule": sum(r < f for f, r, n in rows),
            "neural": sum(n < f for f, r, n in rows),
        }
    return result


def report():
    data = summarize()
    lines = ["Mean simulated delay cost from displayed scores (lower wins)"]
    for name, row in data.items():
        means = "  ".join(f"{k} {x:.4f}" for k, x in
                         zip(("fixed", "rule", "neural"), row["means"]))
        lines.append(f"{name}  {means}")
        lines.append(f"  Below fixed   rule {row['rule']}/{row['n']}  "
                     f"neural {row['neural']}/{row['n']}")
    wins = sum(d["neural"] for d in data.values())
    count = sum(d["n"] for d in data.values())
    lines.append(f"Neural below fixed across displayed rows   {wins}/{count}")
    lines.append("Delay alone leaves first unauthorized reads unmeasured.")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
