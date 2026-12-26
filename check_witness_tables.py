"""Compare the four generated Lean literal trees with the deposited grid.

This reader accepts only the constructor and reference syntax used in Witness*.lean.
It checks data agreement, independently of Lean elaboration and the rational replay.
"""
import json
from fractions import Fraction
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DECL = re.compile(r"^def (\w+) : NTree :=\s*", re.MULTILINE)
TOKEN = re.compile(r"\.node|\.leaf|[()]|\w+|[^\s]")


def flatten(source, root, depth):
    """Follow references in term order. Every internal node must be balanced."""
    declarations = list(DECL.finditer(source))
    if not declarations:
        raise ValueError("Missing tree definitions")
    trees = {}
    for i, decl in enumerate(declarations):
        name = decl[1]
        if name in trees:
            raise ValueError(f"Duplicate definition {name}")
        stop = declarations[i + 1].start() if i + 1 < len(declarations) else len(source)
        chunk = source[decl.end():stop].strip()
        if i + 1 == len(declarations):
            chunk = chunk.removesuffix("end RowMemoryBehrend.Cert").strip()
        tokens = iter(TOKEN.findall(chunk))

        def term():
            token = next(tokens, None)
            if token == "(":
                value = term()
                if next(tokens, None) != ")":
                    raise ValueError(f"Unbalanced parentheses in {name}")
                return value
            if token == ".leaf":
                number = next(tokens, "")
                if not number.isdecimal():
                    raise ValueError(f"Invalid leaf in {name}")
                return [int(number)]
            if token == ".node":
                left, right = term(), term()
                if len(left) != len(right):
                    raise ValueError(f"Unbalanced tree in {name}")
                return left + right
            if token not in trees:
                raise ValueError(f"Unexpected reference {token} in {name}")
            return trees[token]

        trees[name] = term()
        if next(tokens, None) is not None:
            raise ValueError(f"Trailing input in {name}")
    if len(trees.get(root, [])) != 1 << depth:
        raise ValueError(f"Missing or wrong-size root {root}")
    return trees[root]


def compare_tree(source, name, depth, expected):
    actual = flatten(source, name, depth)
    for i, (a, b) in enumerate(zip(actual, expected, strict=True)):
        if a != b:
            raise ValueError(f"{name}[{i}] is {a}, expected {b}")


def tables(w):
    """The final plateau knot closes the grid, outside the stored left endpoints."""
    s, s2, s3 = [0], [0], [0]
    for u, v in zip(w[:-2], w[1:-1], strict=True):
        s3.append(s3[-1] + 4*s2[-1] + 6*s[-1] + 3*u + v)
        s2.append(s2[-1] + 3*s[-1] + 2*u + v)
        s.append(s[-1] + u + v)
    return {"W": w[:-1], "S": s, "S2": s2, "S3": s3}


def load_ordinates():
    data = json.loads((ROOT / "witness_24576_e11.json").read_text(encoding="utf8"))
    n, w, unit = data["n"], data["w"], data["unit"]
    if (n, unit, len(w)) != (24576, 11 * 10**11, 32769):
        raise ValueError("Unexpected grid or witness scale")
    if any(type(x) is not int for x in w) or w[-1] != unit:
        raise ValueError("Expected integer ordinates and a final plateau value of one")
    return n, w, unit


def main():
    n, w, unit = load_ordinates()
    for suffix, expected in tables(w).items():
        path = ROOT / "lean/RowMemoryBehrend" / f"Witness{suffix}.lean"
        compare_tree(path.read_text(encoding="utf8"), suffix.lower() + "Tree", 15, expected)
        print(f"{path.name}: {len(expected)} matching leaves")
    margins = []
    relative = []
    for i in range(2395, 6346):
        right = (130*n + 85*(i-12288))*unit
        slack = right - 100*n*n*(w[i+1]-w[i])
        margins.append((slack, i))
        relative.append((Fraction(slack, right), i))
    if min(margins) != (17967231950796800, 4309):
        raise ValueError(f"Unexpected minimum slope margin {min(margins)}")
    if min(relative) != (Fraction(4876647893, 751845703125), 4344):
        raise ValueError(f"Unexpected minimum relative margin {min(relative)}")
    print(f"3951 slope cells checked, minimum margin {min(margins)[0]} at cell 4309")
    print(f"Minimum slack divided by right side {min(relative)[0]} at cell 4344")


if __name__ == "__main__":
    main()
