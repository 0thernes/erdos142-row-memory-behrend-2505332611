module

public import Mathlib.Combinatorics.Additive.AP.Three.Defs
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Challenge: a row-memory Behrend-type lower bound for `rothNumberNat`

Three statements of one eventual lower bound for the Roth number `r₃(N)`, the largest size of a
subset of `{0, …, N-1}` with no non-trivial three-term arithmetic progression (Mathlib's
`rothNumberNat`). Only Mathlib definitions are used (`rothNumberNat`, `ThreeAPFree`,
`Finset.Icc`, `Real.logb`, `Real.exp`, `Real.sqrt`, `Real.log`); no project definitions appear.

* `behrend_row_memory_rothNumberNat`: for all sufficiently large `N`,
  `N · 2^(-2.505332611 · √(log₂ N)) ≤ r₃(N)`. In the normalisation
  `r₃(N) ≥ N · 2^(-(C + o(1)) √(log₂ N))` this gives `C ≤ 2.505332611`.
* `behrend_row_memory_Icc_ThreeAPFree`: the same bound witnessed by an explicit
  `ThreeAPFree` subset of `Finset.Icc 1 N`.
* `behrend_row_memory_natLog`: the natural-log form `N · exp(-2.085826218 · √(log N)) ≤ r₃(N)`.

The threshold `N₀` is existential. The constants are fixed decimal literals coerced to `ℝ`.
-/

@[expose] public section

namespace RowMemoryBehrend.Palomar

/-- Verbatim Mathlib `rothNumberNat` lower bound with base-2 Behrend constant `C₂ = 2.505332611`. -/
theorem behrend_row_memory_rothNumberNat :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤
        (rothNumberNat N : ℝ) := by
  sorry

/-- Verbatim Mathlib `Finset.Icc 1 N` + `ThreeAPFree` lower bound with `C₂ = 2.505332611`. -/
theorem behrend_row_memory_Icc_ThreeAPFree :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 N ∧ ThreeAPFree (A : Set ℕ) ∧
        (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤ (A.card : ℝ) := by
  sorry

/-- Verbatim Mathlib `rothNumberNat` natural-log lower bound with `Cₑ = 2.085826218`. -/
theorem behrend_row_memory_natLog :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * Real.exp (-(2.085826218 : ℝ) * Real.sqrt (Real.log (N : ℝ))) ≤
        (rothNumberNat N : ℝ) := by
  sorry

end RowMemoryBehrend.Palomar
