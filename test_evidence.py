"""Exercise evidence parsing independently of compilation. Run with python -m unittest."""
from pathlib import Path
import re
import unittest

import check_axioms
from check_witness_tables import compare_tree, tables


class TestTrimming(unittest.TestCase):
    def test_trim_reports(self):
        lines = [f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                 for name in check_axioms.TRIM_TARGETS]
        report = "\n".join(lines)
        check_axioms.check_trim(report)
        for bad in ("", lines[0], report.replace("propext", "sorryAx"),
                    report.replace("Quot.sound", "Quot.sound, Lean.trustCompiler"),
                    report + "\n" + lines[0]):
            with self.subTest(report=bad), self.assertRaises(ValueError):
                check_axioms.check_trim(bad)

    def test_cut_volume(self):
        """Recalculate both branches using widths in y, before the affine maps."""
        from fractions import Fraction as Q
        x, b, g = Q(647, 1536), Q(768, 647), Q(-768, 4529)
        half = Q(1, 2)
        self.assertEqual(b*x, half)
        u = (b-g)*x/2
        p = max(0, min(u-Q(1, 4), -g*x/2))
        low = min(half+p, half+u) - p
        high = min(Q(3, 4)+p, half+u) - (half+p)
        self.assertEqual((low, high), (half, Q(1, 4)))
        untrimmed = (low+high)*Q(1, 3)
        self.assertEqual(untrimmed, Q(1, 4))
        delta = Q(1, 1000)
        self.assertLess(abs(b*x-half), delta)
        self.assertGreater(untrimmed, 40*delta)


class TestManuscript(unittest.TestCase):
    def test_chi_coefficients(self):
        """Check the sign convention and both denominators where they are printed."""
        import json
        root = Path(__file__).resolve().parent
        lean = root / "lean" / "RowMemoryBehrend"
        tex = (root / "paper" / "main.tex").read_text(encoding="utf8")
        params = (lean / "Params.lean").read_text(encoding="utf8")
        cert = (lean / "CertCore.lean").read_text(encoding="utf8")
        witness = json.loads((root / "witness_24576_e11.json").read_text(encoding="utf8"))
        for sign, name, num, den in [("-", "Neg", 4147, 100000), ("+", "Pos", 311, 2500)]:
            with self.subTest(sign=sign):
                self.assertEqual(witness["chi_" + name.lower()], [num, den])
                self.assertIn(f"def χ{name}C : ℝ := ({num} : ℝ) / {den}", params)
                self.assertIn(f"def qChi{name} : QInt := ⟨{num}, {den}⟩", cert)
                pattern = r"\\chi_" + re.escape(sign) + r"\s*=\s*\\frac\{(\d+)\}\{(\d+)\}"
                self.assertEqual(re.findall(pattern, tex), [(str(num), str(den))])


class TestEmitter(unittest.TestCase):
    def test_exact_data_and_safe_destination(self):
        from tempfile import TemporaryDirectory
        from emit_lean_witness_24576 import MODULES, reproduce
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "regenerated"
            reproduce(target)
            expected = {"WitnessW.lean", "WitnessS.lean", "WitnessS2.lean", "WitnessS3.lean"}
            self.assertEqual({p.name for p in target.iterdir()}, expected)
            for name in expected:
                self.assertEqual((target / name).read_bytes(), (MODULES / name).read_bytes())
            marker = target / "WitnessW.lean"
            marker.write_bytes(b"preserve this data")
            with self.assertRaises(FileExistsError):
                reproduce(target)
            self.assertEqual(marker.read_bytes(), b"preserve this data")


class TestWitnessTables(unittest.TestCase):
    tree = """def pair : NTree := .node (.leaf 2) (.leaf 5)
def root : NTree := .node pair (.node (.leaf 7) (.leaf 9))
end RowMemoryBehrend.Cert"""

    def test_order_and_shape(self):
        compare_tree(self.tree, "root", 2, [2, 5, 7, 9])
        for bad in [self.tree.replace(".leaf 5", ".leaf 6"),
                    self.tree.replace(".node pair (.node (.leaf 7) (.leaf 9))",
                                      ".node (.node (.leaf 7) (.leaf 9)) pair"),
                    self.tree.replace(".node pair", ".node (.leaf 1)"),
                    self.tree.replace(".node pair", ".node unknown")]:
            with self.subTest(source=bad), self.assertRaises(ValueError):
                compare_tree(bad, "root", 2, [2, 5, 7, 9])

    def test_prefixes_stop_at_last_left_endpoint(self):
        self.assertEqual(tables([2, 5, 7, 9]), {
            "W": [2, 5, 7], "S": [0, 7, 19],
            "S2": [0, 9, 47], "S3": [0, 11, 111],
        })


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
        self.assertTrue(source.startswith("module\n\nimport PalomarSolution\n"))

    def test_solution_reports(self):
        from check_solution import expected
        names, _ = expected()
        rows = [f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" for name in names]
        check_axioms.check("\n".join(rows), names, count=3)
        for bad in ([], rows[:-1], rows + rows[:1], rows[1:] + rows[1:2],
                    [rows[0].replace("propext", "sorryAx"), *rows[1:]]):
            with self.assertRaises(ValueError):
                check_axioms.check("\n".join(bad), names, count=3)
