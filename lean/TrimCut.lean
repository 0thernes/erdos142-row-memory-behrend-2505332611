module

public import RowMemoryBehrend.RowTowerVol

/-!
# Why the trimming estimate assumes separation from the cut

At depth one, x = 647/1536 gives b(0)x = 1/2. Both branches disappear
under every positive trim. Before trimming, the two integration intervals
in rowOp have lengths 1/2 and 1/4, and the base volume is 1/3.
-/

set_option autoImplicit false

@[expose] public section

namespace RowMemoryBehrend
open MeasureTheory Set

/-- A valid state on the cut loses volume 1/4, exceeding the proposed
bound 10(d+1)²δ at d = 1 and δ = 1/1000. -/
theorem trimming_cut_counterexample :
    validState (647 / 1536) 0 1 0 ∧
    (0 : ℝ) < 1 / 1000 ∧ (1 : ℝ) / 1000 ≤ 1 / 20 ∧
    bFun 0 * (647 / 1536) = 1 / 2 ∧
    (∀ δ : ℝ, 0 < δ → inClosedTrimTower 1 δ (647 / 1536) 0 1 0 = ∅) ∧
    volume (inRowTower 1 (647 / 1536) 0 1 0) = ENNReal.ofReal (1 / 4) ∧
    ENNReal.ofReal (10 * ((1 : ℝ) + 1) ^ 2 * (1 / 1000)) <
      volume (inRowTower 1 (647 / 1536) 0 1 0 \
        inClosedTrimTower 1 (1 / 1000) (647 / 1536) 0 1 0) := by
  have hv : validState (647 / 1536) 0 1 0 := by
    norm_num [validState, isValidSigma, LC, RC, TC, κC]
  have hcut : bFun 0 * (647 / 1536) = 1 / 2 := by
    norm_num [bFun, BC]
  have hempty (δ : ℝ) (hδ : 0 < δ) :
      inClosedTrimTower 1 δ (647 / 1536) 0 1 0 = ∅ := by
    apply Set.eq_empty_of_forall_notMem
    intro X hX
    rw [inClosedTrimTower] at hX
    rcases hX.1 with h | h <;> linarith
  have hvol : volume (inRowTower 1 (647 / 1536) 0 1 0) = ENNReal.ofReal (1 / 4) := by
    rw [volume_inRowTower_succ 0 hv]
    congr 1
    have hbase : (ENNReal.ofReal (1 / 3)).toReal = 1 / 3 :=
      ENNReal.toReal_ofReal (by norm_num)
    simp only [volume_inRowTower_zero, hbase, rowOp, setIntegral_const,
      Real.volume_real_Ioo, smul_eq_mul]
    norm_num [xChildLow, xChildHigh, pFun, tNext, uFun, bFun, BC, TC, gC,
      min_def, max_def]
  refine ⟨hv, by norm_num, by norm_num, hcut, hempty, hvol, ?_⟩
  rw [hempty _ (by norm_num), Set.sdiff_empty, hvol]
  exact (ENNReal.ofReal_lt_ofReal_iff (by norm_num)).2 (by norm_num)

/-- No linear bound works uniformly over all valid states, even if one
restricts the allowed trim parameter to an arbitrarily small interval. -/
theorem trimming_cut_no_uniform_linear_bound (C δ₀ : ℝ) (hC : 0 < C) (hδ₀ : 0 < δ₀) :
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ min δ₀ (1 / 20) ∧
      ENNReal.ofReal (C * δ) <
        volume (inRowTower 1 (647 / 1536) 0 1 0 \
          inClosedTrimTower 1 δ (647 / 1536) 0 1 0) := by
  obtain ⟨_, _, _, _, hempty, hvol, _⟩ := trimming_cut_counterexample
  let δ : ℝ := min δ₀ (min (1 / 20) (1 / (8 * C)))
  have hδ : 0 < δ := lt_min hδ₀ (lt_min (by norm_num) (by positivity))
  have hsmall : δ ≤ min δ₀ (1 / 20) :=
    le_min (min_le_left _ _) ((min_le_right _ _).trans (min_le_left _ _))
  have hbound : δ ≤ 1 / (8 * C) := (min_le_right _ _).trans (min_le_right _ _)
  have hmul : δ * (8 * C) ≤ 1 := (le_div_iff₀ (by positivity)).mp hbound
  refine ⟨δ, hδ, hsmall, ?_⟩
  rw [hempty δ hδ, Set.sdiff_empty, hvol]
  exact (ENNReal.ofReal_lt_ofReal_iff (by norm_num)).2 (by linarith [hmul])

end RowMemoryBehrend

#print axioms RowMemoryBehrend.trimming_cut_counterexample
#print axioms RowMemoryBehrend.trimming_cut_no_uniform_linear_bound
