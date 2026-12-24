module

import PalomarSolution

-- Checked against PalomarChallenge.lean by check_solution.py.

example :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤
        (rothNumberNat N : ℝ) :=
  @RowMemoryBehrend.Palomar.behrend_row_memory_rothNumberNat

#print axioms RowMemoryBehrend.Palomar.behrend_row_memory_rothNumberNat

example :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 N ∧ ThreeAPFree (A : Set ℕ) ∧
        (N : ℝ) * (2 : ℝ) ^ (-(2.505332611 : ℝ) * Real.sqrt (Real.logb 2 (N : ℝ))) ≤ (A.card : ℝ) :=
  @RowMemoryBehrend.Palomar.behrend_row_memory_Icc_ThreeAPFree

#print axioms RowMemoryBehrend.Palomar.behrend_row_memory_Icc_ThreeAPFree

example :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      (N : ℝ) * Real.exp (-(2.085826218 : ℝ) * Real.sqrt (Real.log (N : ℝ))) ≤
        (rothNumberNat N : ℝ) :=
  @RowMemoryBehrend.Palomar.behrend_row_memory_natLog

#print axioms RowMemoryBehrend.Palomar.behrend_row_memory_natLog
