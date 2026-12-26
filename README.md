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

## Why the separation hypothesis matters

At the valid state $(647/1536,0,1,0)$, a tower of depth one has volume $1/4$ and its closed trim is empty for every $\delta>0$. No linear estimate $C\delta$ with a fixed constant can bound this loss at all sufficiently small scales. The initial state of the construction satisfies the required separation.

[Proof in Lean](lean/TrimCut.lean) · [One-page derivation](paper/TrimCut.pdf) · [LaTeX](paper/TrimCut.tex) · [Corrections](ERRATA.md)

## Proof structure

1. **Geometry and volume.** [RowTowerGeom](lean/RowMemoryBehrend/RowTowerGeom.lean) gives a compact trimmed lattice block with dilation $2^d$ in dimension $d+1$. [RowTowerVol](lean/RowMemoryBehrend/RowTowerVol.lean) proves the integral recursion and bounds the volume removed by $10(d+1)^2\delta$ for a valid state with $0<\delta\le 1/20$ and $\lvert b(t)x-1/2\rvert\ge\delta$. The initial state satisfies this separation condition.
2. **Interpolation.** [ChordLemma](lean/RowMemoryBehrend/ChordLemma.lean) uses the curvature bound $5/2$ on the ordinary sheet. At the 22,641 grid nodes the auxiliary rate supplies the slack. The two non-grid breakpoints use a direct margin of $5/(16n^2)$ above $\lambda W$. On each of the 20 mark pieces, [MarkConcavity](lean/RowMemoryBehrend/MarkConcavity.lean) proves continuity on the closed interval and $M''\le0$ on its interior. Hence the 21 knot checks suffice.
3. **Integer certificates.** Four depth-15 trees store the witness and its three prefix tables. The kernel checks the finite inequalities by reduction. [BridgeCore](lean/RowMemoryBehrend/BridgeCore.lean) and [PiecewiseBridge](lean/RowMemoryBehrend/PiecewiseBridge.lean) relate them to the real piecewise polynomials $(W,P,H,J)$. The [table generator](emit_lean_witness_24576.py) reproduces the four Lean data modules from the deposited ordinates.
4. **Slope bounds.** The affine test in [WitnessChecks](lean/RowMemoryBehrend/WitnessChecks.lean) requires two factors of $n=24{,}576$. One converts differences to slopes and the other clears the grid denominator. Across 3,951 cells the minimum integer slack is 17,967,231,950,796,800 at cell 4,309. The smallest ratio of slack to the right side is $4876647893/751845703125$ at cell 4,344. See the [correction and regression tests](ERRATA.md).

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
- **White paper** · [Revised PDF](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Corrections and evidence](ERRATA.md)

The [regular build](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/actions/runs/51945323429) and [mechanical preflight](https://github.com/0thernes/erdos142-row-memory-behrend-2505332611/actions/runs/51945323741) both completed successfully on revision d7067e1 after its data imports were serialized. Those runs cover that revision alone.

## Sources, credit and AI assistance

- **Construction.** The torus sets with one row of memory, $K_d(x,t,\sigma,h)\subset\mathbb T^d$, are Alex Gu's ([Gu2026](https://github.com/FireflySentinel/optimization-constants-llm-experiment/tree/313f0c257094b1c48ebd01b0a9d8598ae73de5a9/behrend-constant), catalogue value $2.505333822^*$). This project re-optimises the parameters (grid $n=24{,}576$, certified rate $\lambda = 116103669/200000000$), adds the separation hypothesis needed for the trimming estimate, and proves every step in Lean, including the passage from the torus to integer intervals.
- **Background.** Behrend (1946, [doi:10.1073/pnas.32.12.331](https://doi.org/10.1073/pnas.32.12.331)); Elkin (2011, [doi:10.1007/s11856-011-0061-1](https://doi.org/10.1007/s11856-011-0061-1)); Green and Wolf (2010, [doi:10.1007/978-0-387-68361-4_9](https://doi.org/10.1007/978-0-387-68361-4_9)), whose random-dilation lattice-block transfer is the model for [LatticeBridge.lean](lean/RowMemoryBehrend/LatticeBridge.lean); Elsholtz, Hunter, Proske and Sauermann ([arXiv:2406.12290](https://arxiv.org/abs/2406.12290)); Elsholtz and Roth ([arXiv:2611.40206](https://arxiv.org/abs/2611.40206)); and the normalisation of [constant 4c](https://github.com/teorth/optimizationproblems/blob/main/constants/4c.md) in the Tao–Davis–Ivanisvili catalogue.
- **Related formalizations.** 555tery's independent Lean proof of $C_{4c}\le 2\sqrt{\log_2(250/73)}\approx 2.665303$ ([PALOMAR-2026-12-13-000020](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000020&version=1)); Mathlib's `rothNumberNat`, `ThreeAPFree` and Behrend file supply the definitions.
- **Novelty.** No literature search beyond the catalogue and the works cited here was performed, so novelty is not claimed. The catalogue records smaller, unformalized and self-archived values of $C_{4c}$, including $2.505331884734^*$ by the same author.
- **AI assistance.** AI agents (Gemini and Claude, through Google Antigravity) made substantive contributions to the parameter search, the Lean proofs and the verification scripts, under the direction of the human author. OpenAI GPT through ChatGPT Dot audited the final packaging, statement pins and replay. The author reviewed the statements against Mathlib's definitions and the catalogue normalisation and is responsible for the submission.

## Scope

Erdős problem #142 remains open. The proof concerns three-term progressions and the stated odd-modulus model. Its numerical comparisons do not establish priority, optimality or a current ranking. The Python replay checks the deposited witness separately from the Lean proof.
