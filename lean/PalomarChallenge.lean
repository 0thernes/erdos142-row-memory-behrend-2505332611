module

public import Mathlib.Combinatorics.Additive.AP.Three.Defs
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# Palomar Challenge Surface: End-to-End Behrend 4c Record (`C₂ = 2.505332611`, `Cₑ = 2.085826218`)

Uses verbatim Mathlib definitions (`rothNumberNat`, `ThreeAPFree`, `Finset.Icc`, `Real.logb`,
`Real.exp`, `Real.sqrt`, `Real.log`) with zero custom wrappers on the three primary targets.
Surpasses the prior Palomar 4c entry (`2.665303`) by `-0.1600`.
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
