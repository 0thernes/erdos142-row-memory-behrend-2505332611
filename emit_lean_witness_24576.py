#!/usr/bin/env python3
"""Reconstruct the four Lean data modules from the deposited ordinates.

The proof modules are maintained separately. With no options this compares
bytes in memory. The export mode creates a fresh directory and never edits
an existing file. Use check_witness_tables.py for the structural replay.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from check_witness_tables import load_ordinates, tables

ROOT = Path(__file__).resolve().parent
MODULES = ROOT / "lean" / "RowMemoryBehrend"
TITLES = {
    "W": "Piecewise-Linear Witness Values `w[0..32767]`",
    "S": "First Prefix Sums `sums[0..32767]`",
    "S2": "Second Prefix Sums `sums2[0..32767]`",
    "S3": "Third Prefix Sums `sums3[0..32767]`",
}


def build_tree_expr(vals: list[int], lo: int, hi: int) -> str:
    if hi - lo == 1:
        v = vals[lo]
        return f"(.leaf ({v}))" if v < 0 else f"(.leaf {v})"
    mid = (lo + hi) // 2
    return f"(.node {build_tree_expr(vals, lo, mid)} {build_tree_expr(vals, mid, hi)})"


def tree_module(mod_name: str, def_name: str, vals: list[int], doc: str) -> bytes:
    if len(vals) != 32768:
        raise ValueError("A depth-15 tree needs 32768 leaves")
    previous = {"WitnessS": "WitnessW", "WitnessS2": "WitnessS", "WitnessS3": "WitnessS2"}
    imports = [f"import RowMemoryBehrend.{previous[mod_name]}"] if mod_name in previous else []
    lines = [
        "module",
        "",
        "public import RowMemoryBehrend.CertCore",
        *imports,
        "",
        f"/-! # {doc} (`RowMemoryBehrend.{mod_name}`) -/",
        "",
        "@[expose] public section",
        "",
        "",
        "set_option autoImplicit false",
        "set_option relaxedAutoImplicit false",
        "set_option maxRecDepth 200000",
        "",
        "namespace RowMemoryBehrend.Cert",
        "",
    ]
    # 16 chunks of 2048 = 2^11
    for c in range(16):
        lo = c * 2048
        hi = (c + 1) * 2048
        # Further split each 2048 chunk into 8 subchunks of 256 = 2^8 to limit term depth
        for s in range(8):
            slo = lo + s * 256
            shi = slo + 256
            expr = build_tree_expr(vals, slo, shi)
            lines.append(f"def {def_name}_{c}_{s} : NTree :=\n  {expr}")
        lines.append(
            f"def {def_name}_{c} : NTree :=\n"
            f"  .node (.node (.node {def_name}_{c}_0 {def_name}_{c}_1) (.node {def_name}_{c}_2 {def_name}_{c}_3))\n"
            f"        (.node (.node {def_name}_{c}_4 {def_name}_{c}_5) (.node {def_name}_{c}_6 {def_name}_{c}_7))"
        )
    lines.append(
        f"def {def_name} : NTree :=\n"
        f"  .node (.node (.node (.node {def_name}_0 {def_name}_1) (.node {def_name}_2 {def_name}_3))\n"
        f"               (.node (.node {def_name}_4 {def_name}_5) (.node {def_name}_6 {def_name}_7)))\n"
        f"        (.node (.node (.node {def_name}_8 {def_name}_9) (.node {def_name}_10 {def_name}_11))\n"
        f"               (.node (.node {def_name}_12 {def_name}_13) (.node {def_name}_14 {def_name}_15)))"
    )
    lines.append("")
    lines.append("end RowMemoryBehrend.Cert")
    lines.append("")
    return "\n".join(lines).encode("utf-8")


def render() -> dict[str, bytes]:
    _, w, _ = load_ordinates()
    arrays = tables(w)
    return {
        f"Witness{suffix}.lean": tree_module(
            "Witness" + suffix, suffix.lower() + "Tree", arrays[suffix], title
        )
        for suffix, title in TITLES.items()
    }


def reproduce(output: Path | None = None) -> None:
    modules = render()
    if output is None:
        for name, data in modules.items():
            if (MODULES / name).read_bytes() != data:
                raise ValueError(f"{name} differs from the regenerated module")
        print("Reproduced all four Lean data modules byte for byte")
        return
    output.mkdir(exist_ok=False)
    for name, data in modules.items():
        with (output / name).open("xb") as f:
            f.write(data)
    print(f"Wrote four data modules to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, help="new directory for the four data modules")
    args = parser.parse_args()
    reproduce(args.output_dir)
