# Replication Guide — `RowMemoryBehrend`

Run the commands from the repository root in a clean checkout. The checksums use LF for text files. Keep the committed witness and receipt intact for comparison.

## 1. Prerequisites
- Lean 4 toolchain: `leanprover/lean4:v4.35.0` (pinned in `lean-toolchain`)
- Mathlib `v4.35.0` (pinned in `lake-manifest.json`)
- Python 3.10+ (standard library only; zero external dependencies)
- Optional: Tectonic or TeX Live (`pdflatex`) to recompile `paper/main.tex`
- Optional (for multi-kernel verification): `leanchecker`, `leanchecker-paranoid`, `leanexport`, `con-leche`, `con-ron`, and `nanoda_bin` built separately for compatibility with Lean `v4.35.0`

## 2. Reproduce the Lean proof and check its dependencies

The [trimming supplement](paper/TrimCut.pdf) can also be checked on its own. From the `lean/` directory, run `lake exe cache get`, `lake build RowMemoryBehrend.RowTowerVol` and `lake env lean TrimCut.lean`. Both reports must list only `propext`, `Classical.choice` and `Quot.sound`. The full replay below checks the two names and axiom sets automatically. From the repository root, `tectonic paper/TrimCut.tex` rebuilds the note.

From the repository root, verify the distribution first.

```bash
python3 -B -O scripts/check_manifest.py
sha256sum --strict --check CHECKSUMS.sha256
python3 -B emit_lean_witness_24576.py
python3 -B -m unittest test_evidence
(
  set -euo pipefail
  cd lean
  lake exe cache get
  bash ../replay_lean.sh
  lake env lean RowMemoryBehrend/VerifyAxioms.lean | tee axioms.log
  lake env lean TrimCut.lean | tee trim.log
  python3 ../check_axioms.py axioms.log --trim trim.log
  lake env lean AuditSolution.lean | tee solution.log
  python3 -B ../check_solution.py solution.log
)
```

The script builds independent certificate modules sequentially before building the real-valued bridge, the root library, the solution and the audit. This trades launch overhead for fewer simultaneous certificate elaborations. It does not set a guaranteed memory limit or change Palomar's execution profile.

The core audit checks five theorem types and prints 23 dependency reports. The Python check requires each named report exactly once with the three expected axioms. It rejects missing, duplicate and unexpected reports. It is a transcript check and must follow a successful Lean invocation.

The second transcript must include the three distinct solution theorems and only the same standard axioms. Run `python3 -B check_solution.py` from the root without a transcript to check the template and comparator names alone. Only the Lean command checks the proof terms. The statement file deliberately uses the solution as its only import.

## 3. Additional checker runs

These optional commands require external binaries on PATH and a locally prepared nanoda configuration. They describe the recorded checks and are separate from the CI proof job. Run this block in a fresh Bash subshell.
```bash
set -euo pipefail
cd lean
# Check every RowMemoryBehrend submodule with leanchecker and leanchecker-paranoid
for m in RowMemoryBehrend/*.lean; do
  mod="RowMemoryBehrend.$(basename "$m" .lean)"
  lake env leanchecker "$mod"
  lake env leanchecker-paranoid "$mod"
done

# Export full 23-declaration Mathlib + certificate proof closure (44,107 declarations)
lake env leanexport RowMemoryBehrend.VerifyAxioms -- \
  RowMemoryBehrend.exists_closedTrimTower_isLatticeBlock \
  RowMemoryBehrend.exists_rowTower_latticeBlock \
  RowMemoryBehrend.prop2A_shift_bound \
  RowMemoryBehrend.prop2B_zero_h_bound \
  RowMemoryBehrend.ord_Rstar_ge_lam_W \
  RowMemoryBehrend.mark_GHat_ge_lam_H \
  RowMemoryBehrend.subEigenNorm_valid \
  RowMemoryBehrend.witnessHyp_cert \
  RowMemoryBehrend.exists_rowMemory_latticeBlock \
  RowMemoryBehrend.rowMemory_const_lt_2505332611 \
  RowMemoryBehrend.rowMemory_natLog_lt_2085826218 \
  RowMemoryBehrend.behrend_row_memory_rothNumberNat \
  RowMemoryBehrend.behrend_row_memory_Icc_ThreeAPFree \
  RowMemoryBehrend.behrend_row_memory_natLog \
  RowMemoryBehrend.behrend_row_memory_asymptotic \
  RowMemoryBehrend.behrend_row_memory_odd_modulus \
  RowMemoryBehrend.beats_behrend4c_2505332615 \
  RowMemoryBehrend.beats_gu_pr840_2505333822 \
  RowMemoryBehrend.beats_signed_tower_25053376 \
  RowMemoryBehrend.beats_zachl111_25053379476 \
  RowMemoryBehrend.beats_strijker_250735 \
  RowMemoryBehrend.beats_signed_tower_25053376_asymptotic \
  RowMemoryBehrend.beats_behrend4c_2505332615_asymptotic \
  > export.ndjson

# Use bounded concurrency (--jobs=2) to keep peak RAM well within 16 GB on the 403.8 MB closure
con-ron --verified --jobs=2 export.ndjson
con-leche --verified --jobs=2 export.ndjson
# nanoda_bin config with permitted_axioms = ["propext", "Classical.choice", "Quot.sound"]
nanoda_bin nanoda_config.json
```

## 4. Replay the deposited witness and three negative controls
```bash
python3 -B check_witness_tables.py
python3 -B verify_row_memory_exact.py --check
```

The first command reconstructs the three prefix tables from the deposited ordinates. It follows the generated Lean constructor trees in reference order and checks all 131,072 leaves and the minimum affine-slope margin. Its parser recognizes the current generator's restricted syntax. A Lean build separately checks what those terms mean.

This compares the full result with [oracle_receipt.json](oracle_receipt.json), ignoring only elapsed time. It checks 22,641 ordinary nodes, two breakpoints and 21 mark knots. All three negative controls must fail for their recorded reasons. Inequalities use rational arithmetic. Decimal diagnostics use floating point.

The explicit `--controls` mode rewrites the receipt. Running without options regenerates a separate witness, `witness_24576.json`. Neither command is needed for a read-only check.

## 5. Recompile White Paper
```bash
mkdir -p build
tectonic --outdir build paper/main.tex
```

## Regenerating the four Lean data modules

The default invocation of [the generator](emit_lean_witness_24576.py) compares the four files byte for byte, including the serial imports. Use the optional flag --output-dir followed by a new directory name to write a separate copy. The generator rejects an existing destination. It emits only the four literal data modules. Proofs and the certificate checker are maintained as source files.

After adding or removing a tracked path, stage the change before running
`python3 -B scripts/check_manifest.py --write`. Review the resulting diff.
The read-only mode compares every tracked file except the checksum list with the sorted list of digests.
