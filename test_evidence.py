"""Exercise evidence parsing independently of compilation. Run with python -m unittest."""
from pathlib import Path
import re
import unittest

import check_axioms
from check_witness_tables import compare_tree, tables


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
