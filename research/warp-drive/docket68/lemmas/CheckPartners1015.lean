/-! CHECK-PARTNERS-1015 (item 1015), second reader: short proofs, core Lean. -/
namespace CheckPartners1015

/-- print's array of 2012: the electron goes with b alone, so its share with d (or s) is nought, and so is the charge way
that print is said to have forgotten -/
theorem other_way_is_nought (de mub : Int) (h : de = 0) : de * mub = 0 := by
  subst h; exact Int.zero_mul mub

/-- leaving it out changes no floor: the sum of both ways is the one way -/
theorem sum_is_one_way (one de mub : Int) (h : de = 0) : one + de * mub = one := by
  rw [other_way_is_nought de mub h]; exact Int.add_zero one

/-- the W (charge 6 sixths, weak share 6 sixths) has no hypercharge -/
theorem w_has_none (charge share : Int) (h : charge = 6) (k : share = 6) : charge - share = 0 := by omega

/-- R (6 sixths), X (4 sixths) and the five's two (8 less 3, 2 and 3) have some -/
theorem partners_have : (6 : Int) - 0 ≠ 0 ∧ (4 : Int) - 0 ≠ 0 ∧ (8 : Int) - 3 = 5 ∧ (2 : Int) + 3 = 5 := by decide

/-- a floor that holds with fewer measurements holds with more -/
theorem more_limits_never_lower (a b c : Nat) (h : c = max a b) : a ≤ c := by
  subst h; exact Nat.le_max_left a b

/-- the lesser of two floors is no floor of both -/
theorem greater_rules (a b : Nat) (h : b ≤ a) : max a b = a := Nat.max_eq_left h

/-- a print's tie: if the product of three ratios is one, and two are one, the third is -/
theorem third_ratio (r1 r2 r3 : Int) (h : r1 * r2 * r3 = 1) (h2 : r2 = 1) (h3 : r3 = 1) : r1 = 1 := by
  subst h2; subst h3; simpa using h

end CheckPartners1015
