module

public import Mathlib.Combinatorics.Additive.AP.Three.Defs
public import Mathlib.Analysis.SpecialFunctions.Log.Base
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import RowMemoryBehrend.Main

/-!
# Palomar Solution Surface: End-to-End Behrend 4c Record (`C₂ = 2.505332611`, `Cₑ = 2.085826218`)

Discharges all three verbatim Mathlib targets from `PalomarChallenge.lean` with zero `sorry`,
zero `admit`, zero `native_decide`, and standard axioms `[propext, Classical.choice, Quot.sound]`.
-/

@[expose] public section

namespace RowMemoryBehrend.Palomar

theorem behrend_row_memory_rothNumberNat :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤
        (rothNumberNat N : ℝ) :=
  RowMemoryBehrend.behrend_row_memory_rothNumberNat

theorem behrend_row_memory_Icc_ThreeAPFree :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 N ∧ ThreeAPFree (A : Set ℕ) ∧
        (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤ (A.card : ℝ) :=
  RowMemoryBehrend.behrend_row_memory_Icc_ThreeAPFree

theorem behrend_row_memory_natLog :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * Real.exp (-(2.085826218 : ℝ) * Real.sqrt (Real.log (N : ℝ))) ≤
        (rothNumberNat N : ℝ) :=
  RowMemoryBehrend.behrend_row_memory_natLog

end RowMemoryBehrend.Palomar
