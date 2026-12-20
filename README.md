# Row-memory lower bounds for three-term progression-free sets

**Author:** Alexander Stephen Donahue — Independent Researcher, Spokane, Washington, USA  
**ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648) · **GitHub:** [0thernes](https://github.com/0thernes) · **Contact:** `0_0@0thernes.art`  
**License:** Apache-2.0

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Claim map](CLAIMS.md) · [Replay](REPLICATION.md) · [Scope](LIMITATIONS.md)

The original 37-file core audit excludes the [challenge template](lean/PalomarChallenge.lean), whose three placeholders specify the comparison targets. The [separate solution](lean/PalomarSolution.lean) supplies the proofs. The [solution audit](lean/AuditSolution.lean) imports only the solution, checks it against all three template propositions and prints each axiom list. The [verifier](check_solution.py) compares the propositions with the template and the names with the comparator configuration. A successful run establishes local statement and dependency checks. Registry acceptance and independent review remain separate.

## Summary

For all sufficiently large $N$ the formalized bound is

$r_3(N) \ge N\,2^{-2.505332611\sqrt{\log_2 N}}.$

The Lean 4.35.0 project uses Mathlib's `rothNumberNat` and `ThreeAPFree`. The threshold is existential. The table summarizes the statements in [Main.lean](lean/RowMemoryBehrend/Main.lean). The numerical comparisons use the fixed constants shown in each row.

[Reproduction guide](REPLICATION.md) · [Statement checks](lean/RowMemoryBehrend/VerifyAxioms.lean) · [Scope and limitations](LIMITATIONS.md) · [Research paper](paper/main.pdf)

| Theorem (`RowMemoryBehrend.Main`) | Statement summary | Comparison at the indicated parameters |
|---|---|---|
| `behrend_row_memory_rothNumberNat` | `∃ N₀, ∀ N ≥ N₀, N * 2 ^ (-2.505332611 * √(log₂ N)) ≤ rothNumberNat N` | Improves on `0TH-DISC-018` (`2.505332615*` Python), Gu PR `#840` (`2.505333822*` Python), `0TH-DISC-019` (`2.5053376` Lean), `ZachL111` (`2.5053379476` Python), and `dhrstrijker` (`2.50735` Lean) |
| `behrend_row_memory_Icc_ThreeAPFree` | `∃ N₀, ∀ N ≥ N₀, ∃ A ⊆ Finset.Icc 1 N, ThreeAPFree (A : Set ℕ) ∧ N * 2 ^ (-2.505332611 * √(log₂ N)) ≤ A.card` | Verbatim `{1,…,N}` `ThreeAPFree` form |
| `behrend_row_memory_natLog` | `∃ N₀, ∀ N ≥ N₀, N * Real.exp (-2.085826218 * √(Real.log N)) ≤ rothNumberNat N` | Improves on `0TH-DISC-018` (`2.085826309*`) and `0TH-DISC-019` (`2.0858304`) |
| `behrend_row_memory_asymptotic` | `∀ C > 2.505332611, ∃ N₀, ∀ N ≥ N₀, N * 2 ^ (-C * √(log₂ N)) ≤ rothNumberNat N` | Full strict asymptotic family |
| `behrend_row_memory_odd_modulus` | `∀ odd m ≥ 3, ∃ N₀, ∀ n ≥ N₀, ∃ A ⊆ (ZMod m)^n, ThreeAPFreeZMod m n A ∧ (0.58051834 * m)^n ≤ A.card` | Improves on `0TH-DISC-019` (`0.580517 * m`) and `dhrstrijker` (`0.58002 * m`) |
| `beats_behrend4c_2505332615_asymptotic`, `beats_signed_tower_25053376_asymptotic` | Strict asymptotic domination over `2.505332615` and `2.5053376` | Direct formal comparison theorems |

## Proof structure

1. **Full Four-Region One-Row-Memory Torus Tower in Lean 4 + Mathlib (`RowTowerGeom.lean`, `RowTowerVol.lean`):** Seam-free shifted coordinates $X_0 \in (0.09, 0.95) \subset (0,1)$, Lemmas 1–3, compact closed $\delta$-trimmed lattice block (`IsLatticeBlock (2^d)`), exact Haar-measure positive integral recursion `rowOp`, and explicit quadratic trimming loss bound $\operatorname{vol}(K_{d+1} \setminus \bar{K}_{d+1,\delta}) \le 10(d+1)^2\delta$ (bypassing Dominated Convergence).
2. **Sharpened 1D Reduction, One-Sided Chord Bound, and Closed-Form Mark Concavity (`ReductionCore.lean`, `ChordLemma.lean`, `MarkConcavity.lean`):** Propositions 2A–2B with affine slope envelope $W'(s) \le \frac{13}{10} + \frac{17}{20}s$, one-sided chord bound ($K_{\mathrm{curv}} = 5/2$) across $22{,}641$ grid nodes + $2$ non-grid breakpoints, and closed-form second derivatives $\Psi''(b) \le -1/32$ and $\Psi_\Delta''(b) \le 1/200$ establishing strict concavity across all $20$ mark pieces ($21$ knots).
3. **24-Module Zero-Mathlib Pure-Kernel Certificate (`CertCore.lean`, `WitnessW/S/S2/S3.lean`, `WitnessChecks.lean`, `MarkChecks.lean`, `Cert00..15.lean`, `CertAll.lean`):** Depth-15 ($32{,}768$-leaf) balanced `NTree` witness & prefix-sum tables, $58$-digit exact common denominator (`D_ORD`), $O(N)$ lockstep walks, and zero-`native_decide` pure-kernel `decide` proofs bridged to real piecewise polynomials $(W, P, H, J)$ in `BridgeCore.lean` & `PiecewiseBridge.lean`.
4. **Genuine Formalization Bug Caught by Lean's Kernel:** While proving the bridge to `WitnessHyp.W_affine_slope`, Lean rejected an initial integer slope check in `WitnessChecks.lean` that omitted one factor of $n = 24{,}576$ (`100 * nC * diff` vs. `100 * nC * nC * diff`); correcting it and re-verifying all `3,951/3,951` affine-slope cells (worst cell `i = 4309`, relative margin `2.704e-7`) eliminated a silent $24{,}576\times$ slack that an unbridged script would have missed.

## Evidence and reproduction

The [recorded audit](MULTI_KERNEL_AUDIT.json) describes an earlier local run. The tools share dependencies and their counts refer to different checks. A successful local replay does not imply external certification. At [935a6ab](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/commit/935a6abc80b40e8382ab6f988d7acf672a24936c) the [GitHub runner shut down](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/actions/runs/50245259819) during compilation and [Palomar preflight](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/actions/runs/50245268491) reported an out-of-memory termination. Neither run completed verification.


- The five statement checks use Lean examples. A separate transcript records the dependencies of the 23 named declarations.
- Each of the 23 declarations in [AXIOMS.txt](AXIOMS.txt) uses only `propext`, `Classical.choice` and `Quot.sound`.
- **Reported tool results for Lean `v4.35.0` (`MULTI_KERNEL_AUDIT.json`):**
  1. `lean.exe` (`VerifyAxioms`): **PASS** (`rc=0`, `9.44s`, `23/23` std axioms).
  2. `leanchecker.exe`: **PASS** (`36/36` submodules `rc=0`, `1,206.26s` total; `VerifyAxioms` `7.67s`).
  3. `leanchecker-paranoid.exe`: **PASS** (`36/36` submodules `rc=0`, `1,506.38s` total; `VerifyAxioms` `7.84s`).
  4. `con-leche.exe --verified --jobs=2`: **PASS** (`rc=0`, `729.85s`, `accepted 44107 declarations (--verified)` on the full `403.8 MB` / `7,680,490`-line Mathlib + certificates export, SHA-256 `e5da78b533608d6d...`).
  5. `con-ron.exe --verified --jobs=2`: **PASS** (`rc=0`, `367.17s`, `accepted 44107 declarations (--verified)` on the full `403.8 MB` export).
  6. `nanoda_bin.exe` (Rust, strict `permitted_axioms = ["propext", "Classical.choice", "Quot.sound"]`): **PASS** (`rc=0`, `1,259.46s`, `Checked 46018 declarations with no typechecker errors`).
  - *Honest Windows probe:* `lean4lean.exe` fails on Windows elan `v4.35.0` with upstream `.olean` `incompatible header`.
- **Rational witness replay (`verify_row_memory_exact.py`, `oracle_receipt.json`):** Re-verifies `witness_24576_e11.json` (`sha256: 5c4e67bbf13bf09d2c5b2b6e0583b02a421d582326117925c494e79471f4ad90`), `22,641/22,641` ordinary nodes (`min_ord_margin_over_aux = 3.322e-14`), `2/2` breakpoints, `21/21` mark knots (`min_mark_ratio = 0.5805183451901506`), and rejects `3/3` adversarial negative controls (`status: PASS`).
- **White Paper:** `paper/main.pdf` (AMS-LaTeX, 7 pages, compiled via Tectonic with zero overfull hboxes and visually audited page-by-page).

## Scope

Erdős problem #142 remains open. The proof concerns three-term progressions and the stated odd-modulus model. Its numerical comparisons do not establish priority, optimality or a current ranking. The Python replay checks the deposited witness separately from the Lean proof.
