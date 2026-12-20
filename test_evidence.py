"""Exercise evidence parsing independently of compilation. Run with python -m unittest."""
from pathlib import Path
import re
import unittest

import check_axioms


class TestEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parent
        cls.receipt = (root / "AXIOMS.txt").read_text(encoding="utf8")
        src = (root / "lean/RowMemoryBehrend/VerifyAxioms.lean").read_text(encoding="utf8")
        cls.names = re.findall(r"^#print axioms (\S+)$", src, re.MULTILINE)
        cls.lines = cls.receipt.strip().splitlines()

    def test_deposited_report(self):
        check_axioms.check(self.receipt, self.names)
        check_axioms.check("\n".join(reversed(self.lines)), self.names)

    def test_wrapped_reports(self):
        wrapped = self.receipt.replace(", ", ",\n ")
        check_axioms.check(wrapped, self.names)
        with self.assertRaises(ValueError):
            check_axioms.check(wrapped.replace("Quot.sound", "sorryAx", 1), self.names)
        with self.assertRaises(ValueError):
            check_axioms.check(wrapped + "\n'Extra' depends on axioms: [", self.names)

    def test_reject_incomplete_replaced_and_duplicate(self):
        for bad in ["", "\n".join(self.lines[1:]), self.receipt + "\n" + self.lines[0],
                    self.receipt.replace(self.names[0], "Other.result")]:
            with self.subTest(text=bad[:50]), self.assertRaises(ValueError):
                check_axioms.check(bad, self.names)

    def test_reject_unexpected_dependency(self):
        for token in ["sorryAx", "Lean.ofReduceBool", "Other.axiom", "propext, Quot.sound"]:
            with self.subTest(token=token), self.assertRaises(ValueError):
                check_axioms.check(self.receipt.replace("propext", token, 1), self.names)

    def test_incomplete_source_cannot_shrink_the_audit(self):
        with self.assertRaises(ValueError):
            check_axioms.check("\n".join(self.lines[1:]), self.names[1:])


class TestSolution(unittest.TestCase):
    def test_statement_pins(self):
        from check_solution import expected, LEAN
        names, source = expected()
        self.assertEqual((LEAN / "AuditSolution.lean").read_text(encoding="utf8"), source)
        self.assertEqual(len(names), 3)
        self.assertNotIn("import PalomarChallenge", source)

    def test_solution_reports(self):
        from check_solution import expected
        names, _ = expected()
        rows = [f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" for name in names]
        check_axioms.check("\n".join(rows), names, count=3)
        for bad in ([], rows[:-1], rows + rows[:1], rows[1:] + rows[1:2],
                    [rows[0].replace("propext", "sorryAx"), *rows[1:]]):
            with self.assertRaises(ValueError):
                check_axioms.check("\n".join(bad), names, count=3)
