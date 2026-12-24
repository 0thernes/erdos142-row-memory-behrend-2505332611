"""Bind the three Palomar targets to the solution and audit the checked proof terms."""
import argparse
from pathlib import Path
import json
import re

from check_axioms import check

ROOT = Path(__file__).resolve().parent
LEAN = ROOT / "lean"


def expected():
    config = json.loads((LEAN / "comparator.json").read_text(encoding="utf8"))
    if (config["challenge_module"], config["solution_module"]) != ("PalomarChallenge", "PalomarSolution"):
        raise ValueError("Comparator module names changed")
    if sorted(config["permitted_axioms"]) != sorted(["propext", "Classical.choice", "Quot.sound"]):
        raise ValueError("Comparator axiom allowance changed")
    template = (LEAN / "PalomarChallenge.lean").read_text(encoding="utf8")
    entries = re.findall(r"^theorem (\w+)\s*:\s*(.*?)\s*:= by\s+sorry\b", template, re.M | re.S)
    names = ["RowMemoryBehrend.Palomar." + name for name, _ in entries]
    if len(set(names)) != 3 or names != config["theorem_names"] or "namespace RowMemoryBehrend.Palomar" not in template:
        raise ValueError("Three distinct template statements must match comparator.json")
    # Typecheck each extracted proposition with only the solution imported.
    blocks = ["module", "import PalomarSolution", "-- Checked against PalomarChallenge.lean by check_solution.py."]
    for name, (_, typ) in zip(names, entries):
        blocks.append(f"example :\n    {typ} :=\n  @{name}\n\n#print axioms {name}")
    return names, "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcript", nargs="?", type=Path)
    args = parser.parse_args()
    names, source = expected()
    if source != (LEAN / "AuditSolution.lean").read_text(encoding="utf8"):
        raise ValueError("Statement mismatch between template and audit file")
    if args.transcript:
        check(args.transcript.read_text(encoding="utf8"), names, count=3)
        print("Verified three solution dependency reports.")
    else:
        print("Three statement pins match. Run Lean to check their proofs.")


if __name__ == "__main__":
    main()
