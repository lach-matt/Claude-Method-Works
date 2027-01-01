/- Hollow1042.lean: short proofs behind HOLLOW-1042.md (item 1042). Core only.
   Whole numbers stand for amounts in any unit, as small as one likes. -/

/-- A thing that still lines draw: the slopes of its slope add up to nought or less, so it never rests in all three ways. -/
theorem drawn_never_rests (a b c q : Int) (law : a + b + c = -q) (hq : 0 ≤ q) :
    ¬ (0 < a ∧ 0 < b ∧ 0 < c) := by omega

/-- Lines in the strip, by weight: a across, b flat, c pressed in along, d electric along. N: the pull that is asked.
    Three times (weight + push along) is 6a + 4b + 2c + 4d. If that is nought there is no pull. -/
theorem lines_cannot_fill (a b c d N : Nat) (pull : a + b = N + c + d)
    (alike : 6 * a + 4 * b + 2 * c + 4 * d = 0) : N = 0 := by omega

/-- And it is never under four thirds of the pull. -/
theorem least_unlike (a b c d N : Nat) (pull : a + b = N + c + d) :
    4 * N ≤ 6 * a + 4 * b + 2 * c + 4 * d := by omega

/-- The sky between two empty ends: the number that climbs by all (weight + push) starts at or over nought and ends at
    or under it. So nothing that weighs in that way fills a still sky. -/
theorem no_still_sky (left right fill : Int) (climb : right = left + fill) (l : 0 ≤ left) (r : right ≤ 0)
    (f : 0 < fill) : False := by omega

/-- The gap itself: an even pull against a push that falls as 1/gap². Farther out the pull wins. -/
theorem rests_outward (D D' e f : Nat) (rest : e * (D * D) = f) (he : 0 < e) (h : D < D') :
    f < e * (D' * D') := by
  have h2 : D * D < D' * D' := Nat.mul_self_lt_mul_self h
  have h3 : e * (D * D) < e * (D' * D') := Nat.mul_lt_mul_of_pos_left h2 he
  omega

/-- Farther in the push wins. -/
theorem rests_inward (D D' e f : Nat) (rest : e * (D * D) = f) (he : 0 < e) (h : D' < D) :
    e * (D' * D') < f := by
  have h2 : D' * D' < D * D := Nat.mul_self_lt_mul_self h
  have h3 : e * (D' * D') < e * (D * D) := Nat.mul_lt_mul_of_pos_left h2 he
  omega

#print axioms lines_cannot_fill
#print axioms no_still_sky
