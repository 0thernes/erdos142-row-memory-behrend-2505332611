"""Check the exact declaration inventory and permitted axiom set in a Lean transcript."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
REPORT = re.compile(
    r"^[ \t]*'([^'\n]+)' depends on axioms:\s*\[([^\[\]]*)\][ \t]*$", re.MULTILINE
)


def check(text, expected, *, count=23):
    if len(expected) != count or len(set(expected)) != len(expected):
        raise ValueError(f"Expected {count} distinct #print axioms commands")
    seen = set()
    # Lean wraps longer dependency lists across lines.
    matches = list(REPORT.finditer(text))
    if len(matches) != text.count("depends on axioms"):
        raise ValueError("Malformed axiom report")
    for match in matches:
        name, names = match.groups()
        axioms = [item.strip() for item in names.split(",")]
        if len(axioms) != len(ALLOWED) or set(axioms) != ALLOWED:
            raise ValueError(f"Unexpected axiom list for {name}: {names}")
        if name in seen:
            raise ValueError(f"Duplicate report for {name}")
        seen.add(name)
    if seen != set(expected):
        raise ValueError(f"Declaration mismatch: {sorted(seen ^ set(expected))}")


TRIM_TARGETS = (
    "RowMemoryBehrend.trimming_cut_counterexample",
    "RowMemoryBehrend.trimming_cut_no_uniform_linear_bound",
)


def check_trim(text):
    source = (ROOT / "lean/TrimCut.lean").read_text(encoding="utf-8")
    declared = re.findall(r"^#print axioms (\S+)$", source, re.MULTILINE)
    if declared != list(TRIM_TARGETS):
        raise ValueError("Expected the two trimming declarations in TrimCut.lean")
    check(text, TRIM_TARGETS, count=len(TRIM_TARGETS))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcript", type=Path)
    parser.add_argument("--trim", type=Path, help="Lean transcript for TrimCut.lean")
    args = parser.parse_args()
    if args.trim:
        check_trim(args.trim.read_text(encoding="utf-8"))
        print("Verified both trimming reports")
    source = (ROOT / "lean/RowMemoryBehrend/VerifyAxioms.lean").read_text(encoding="utf-8")
    expected = re.findall(r"^#print axioms (\S+)$", source, re.MULTILINE)
    check((ROOT / "AXIOMS.txt").read_text(encoding="utf-8"), expected)
    check(args.transcript.read_text(encoding="utf-8"), expected)
    print(f"Verified {len(expected)} distinct axiom reports")
