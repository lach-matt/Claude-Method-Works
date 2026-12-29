/- Print961.lean -- item 961, direction D: the algebra under the page.  Lean 4 core only. -/

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with p | p
  · exact Int.mul_nonneg p p
  · exact Int.mul_nonneg_of_nonpos_of_nonpos p p

theorem sq_pos (x : Int) (h : x ≠ 0) : 0 < x * x := by
  rcases Int.lt_or_gt_of_ne h with p | p
  · exact Int.mul_pos_of_neg_of_neg p p
  · exact Int.mul_pos p p

/-- Two arrows in the second group's plane may be square to each other; a third square to both is nought.
    So at most two walls of the largest theory cross at right angles with pull equal to charge. -/
theorem no_third_square (a b c d e f : Int) (h1 : a * a + b * b ≠ 0) (h2 : c * c + d * d ≠ 0)
    (h3 : a * c + b * d = 0) (h4 : a * e + b * f = 0) (h5 : c * e + d * f = 0) : e = 0 ∧ f = 0 := by
  have det : (a * d - b * c) * (a * d - b * c) = (a * a + b * b) * (c * c + d * d) := by grind
  have hd : a * d - b * c ≠ 0 := by
    intro z
    rw [z] at det
    have : (a * a + b * b) * (c * c + d * d) = 0 := by rw [← det]; rfl
    rcases Int.mul_eq_zero.mp this with k | k
    · exact h1 k
    · exact h2 k
  have e1 : (a * d - b * c) * e = 0 := by grind
  have e2 : (a * d - b * c) * f = 0 := by grind
  exact ⟨(Int.mul_eq_zero.mp e1).resolve_left hd, (Int.mul_eq_zero.mp e2).resolve_left hd⟩

/-- Charges on two different lines with square arrows break print's rule for one room: (p,0) and (0,q) need pq = 0. -/
theorem one_arrow (p q : Int) (hp : p ≠ 0) (hq : q ≠ 0) : p * q - 0 * 0 ≠ 0 := by
  intro h
  have : p * q = 0 := by omega
  rcases Int.mul_eq_zero.mp this with k | k
  · exact hp k
  · exact hq k

/-- With one number w for all sheets a corner has w² = a² + b²; the step 2w is then more than sheet a's pull 2a.
    So with pull = step each square sheet needs a number of its own. -/
theorem one_number_too_few (a b w : Int) (hb : b ≠ 0) (h : w * w = a * a + b * b) :
    (2 * a) * (2 * a) < (2 * w) * (2 * w) := by
  have := sq_pos b hb
  have e1 : (2 * a) * (2 * a) = 4 * (a * a) := by grind
  have e2 : (2 * w) * (2 * w) = 4 * (w * w) := by grind
  omega

/-- With a number of its own for each, turning one sheet's number round changes no corner's bend. -/
theorem own_numbers (a b c d : Int) : (-a) * (-a) + b * b + c * c + d * d = a * a + b * b + c * c + d * d := by grind

/-- Where the number falls by a whole step at every sheet, a row of like sheets ends: it can't stay above nought. -/
theorem row_ends (v s : Nat → Int) (hs : ∀ n, s (n + 1) ≤ s n) (hv : ∀ n, v (n + 1) = v n + s n) (h0 : s 0 ≤ -1) :
    ∃ n, v n ≤ 0 := by
  have low : ∀ n, s n ≤ -1 := by
    intro n
    induction n with
    | zero => exact h0
    | succ n ih => have := hs n; omega
  have fall : ∀ n : Nat, v n ≤ v 0 - (n : Int) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => have a := hv n; have b := low n; omega
  refine ⟨(v 0).toNat, ?_⟩
  have := fall (v 0).toNat
  omega

/-- The force on the one-number field is V itself (V = e^-phi times a number c): at rest c = 0, so V = 0. -/
theorem rest_means_nought (c : Int) (rest : -c = 0) : c = 0 := by omega

/- broken copies: each must be refused -/
--BAD theorem b1 (a b c d e f : Int) (h2 : c * c + d * d ≠ 0) (h4 : a * e + b * f = 0) (h5 : c * e + d * f = 0) :
--+ e = 0 ∧ f = 0 := by grind
--BAD theorem b2 (p q : Int) (hp : p ≠ 0) : p * q ≠ 0 := by grind
--BAD theorem b3 (a b w : Int) (h : w * w = a * a + b * b) : (2 * a) * (2 * a) < (2 * w) * (2 * w) := by
--+ have := sq_nonneg b; grind
--BAD theorem b4 (a b c d : Int) : (-a) * a + b * b + c * c + d * d = a * a + b * b + c * c + d * d := by grind
--BAD theorem b5 (v s : Nat → Int) (hs : ∀ n, s (n + 1) ≤ s n) (hv : ∀ n, v (n + 1) = v n + s n) (h0 : s 0 ≤ 0) :
--+ ∃ n, v n ≤ 0 := row_ends v s hs hv (by omega)
--BAD theorem b6 (c d : Int) (rest : d - c = 0) : c = 0 := by omega
