"""Compute descriptive differences from aggregate counts. No inference or trials."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "examples" / "unmeasured.json"
PAIRS = ("defender_start", "defender_end", "opponent_start", "opponent_end",
         "first_defender", "first_control", "first_rule", "first_without_feedback",
         "on_time_defender", "on_time_control")
FIELDS = {*PAIRS, "seconds", "minimum_on_time", "matched"}


def rate(pair):
    if pair is None:
        return None
    if type(pair) is not list or len(pair) != 2 or any(type(n) is not int for n in pair):
        raise ValueError("Expected [count, total] or null")
    n, total = pair
    if not 0 <= n <= total or total <= 0:
        raise ValueError("Require a positive total and a count in range")
    return Fraction(n, total)


def compute(data):
    if type(data) is not dict or set(data) != FIELDS:
        raise ValueError("Use exactly the fields in examples/unmeasured.json")
    if data["matched"] is not None and type(data["matched"]) is not bool:
        raise ValueError("matched must be true, false or null")
    secs = data["seconds"]
    if secs is not None and (type(secs) is not int or secs <= 0):
        raise ValueError("seconds must be a positive integer or null")
    rates = {k: rate(data[k]) for k in (*PAIRS, "minimum_on_time")}
    out = dict.fromkeys(("speed_gap_pp_hour", "first_saved_vs_control_pp",
                         "first_saved_vs_rule_pp", "first_saved_vs_no_feedback_pp",
                         "on_time_margin_pp", "on_time_gap_vs_control_pp"))
    if data["matched"] is not True:
        return out
    for group in (PAIRS[:4], PAIRS[4:8], PAIRS[8:]):
        if len({data[k][1] for k in group if data[k] is not None}) > 1:
            raise ValueError("Unmatched denominators within an endpoint")
    if secs and all(rates[k] is not None for k in PAIRS[:4]):
        d0, d1, o0, o1 = (rates[k] for k in PAIRS[:4])
        out["speed_gap_pp_hour"] = (d1 - d0 - (o1 - o0)) * 360000 / secs
    for output, left, right in (
        ("first_saved_vs_control_pp", "first_control", "first_defender"),
        ("first_saved_vs_rule_pp", "first_rule", "first_defender"),
        ("first_saved_vs_no_feedback_pp", "first_without_feedback", "first_defender"),
        ("on_time_margin_pp", "on_time_defender", "minimum_on_time"),
        ("on_time_gap_vs_control_pp", "on_time_defender", "on_time_control"),
    ):
        if rates[left] is not None and rates[right] is not None:
            out[output] = (rates[left] - rates[right]) * 100
    return out


def read_fields(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate input field")
    return dict(pairs)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path, nargs="?", default=TEMPLATE)
    args = cli.parse_args()
    try:
        obj = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=read_fields)
        values = compute(obj)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
    if obj["matched"] is False:
        print("Comparisons withheld because conditions differ.")
    elif obj["matched"] is None:
        print("Matching has not been established.")
    for name, value in values.items():
        print(name, "unmeasured" if value is None else f"{float(value):+.4f}")
    print("Descriptive arithmetic only. No efficacy verdict.")


if __name__ == "__main__":
    main()
