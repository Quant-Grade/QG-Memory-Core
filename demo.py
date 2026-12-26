"""Quant-Grade / Memory Core | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(base, pending, current, indexed, checkpoint):
    if not pending > base or min(base, indexed, current, checkpoint) < 0:
        raise ValueError("invalid revision")
    safe = current in (base, pending)
    checks = [
        ("Correction", f"r{base} to r{pending}", True),
        ("Current document", f"r{current}", safe),
        ("Search index", f"r{indexed}", indexed == current),
        ("Mission position", f"Checkpoint {checkpoint}", True),
    ]
    if not safe:
        return "Keep competing edit", checks
    if current == base:
        return "Finish publication", checks
    if current != indexed:
        return "Rebuild index", checks
    return "Ready to read", checks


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
