"""Quant-Grade / Visual Lab | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(owner, records):
    if owner != "desk-A" or records is None:
        return "Unavailable", [("Ledger", "Missing or wrong owner", False)]
    terminal = {"stop", "target", "timeout"}
    valid = all((kind in terminal and type(amount) is int) or
                (kind in {"skip", "missing"} and amount is None) for kind, amount in records)
    if not valid:
        return "Invalid record", [("Scoring contract", "Unexpected return", False)]
    scored = [value for kind, value in records if kind in terminal]
    recent = [v for kind, v in records[-20:] if kind in terminal]
    rows = [
        ("Attempts", str(len(records)), True),
        ("Scored lifetime", str(len(scored)), bool(scored)),
        ("Scored in last 20", str(len(recent)), bool(recent)),
        ("Recent sum", f"{sum(recent)} cents" if recent else "No score", bool(recent)),
    ]
    if not scored:
        return ("Empty" if not records else "No scored attempts"), rows
    return f"Mean {sum(scored)/len(scored):+.2f} cents", rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
