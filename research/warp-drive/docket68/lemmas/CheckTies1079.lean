/-! CheckTies1079: what Ties1079 leaves to a comment: that the three springs' numbers can't come from two unshared ends.
Units: twice a spread; each end by itself has x * p at least 1. Unshared (one product): the spread of the difference of
places is x1 + x2, of the sum of pushes p1 + p2. The springs of the page have 2/3 and 2. Core Lean only. -/
theorem sum_two {u v : Rat} (hu : 0 < u) (hv : 0 < v) (h : 1 ≤ u * v) : 2 ≤ u + v := by
  refine Rat.not_lt.mp fun hlt => ?_
  have a : 0 < 2 - (u + v) := by grind
  have b : 0 < 2 + (u + v) := by grind
  have c : 0 < (2 - (u + v)) * (2 + (u + v)) := Rat.mul_pos a b
  have d : 0 ≤ (u - v) * (u - v) := by
    rcases (Rat.le_total : u ≤ v ∨ v ≤ u) with h1 | h1
    · have e : 0 ≤ v - u := by grind
      have := Rat.mul_nonneg e e
      grind
    · have e : 0 ≤ u - v := by grind
      exact Rat.mul_nonneg e e
  grind
/-- Two unshared ends: the two spreads multiplied are at least 4. -/
theorem unshared_bound {x1 x2 p1 p2 : Rat} (a : 0 < x1) (b : 0 < x2) (c : 0 < p1) (d : 0 < p2)
    (h1 : 1 ≤ x1 * p1) (h2 : 1 ≤ x2 * p2) : 4 ≤ (x1 + x2) * (p1 + p2) := by
  have k : 1 ≤ (x1 * p2) * (x2 * p1) := by
    have m1 : 0 ≤ x1 * p1 - 1 := by grind
    have m2 : 0 ≤ x2 * p2 - 1 := by grind
    have := Rat.mul_nonneg m1 m2
    grind
  have s := sum_two (Rat.mul_pos a d) (Rat.mul_pos b c) k
  grind
/-- The page's case: 2/3 and 2. No two unshared ends have it. -/
theorem three_springs_share : ¬ ∃ x1 x2 p1 p2 : Rat, 0 < x1 ∧ 0 < x2 ∧ 0 < p1 ∧ 0 < p2 ∧ 1 ≤ x1 * p1 ∧ 1 ≤ x2 * p2 ∧
    x1 + x2 = 2 / 3 ∧ p1 + p2 = 2 := by
  rintro ⟨x1, x2, p1, p2, a, b, c, d, h1, h2, hx, hp⟩
  have := unshared_bound a b c d h1 h2
  rw [hx, hp] at this
  grind
#print axioms three_springs_share
