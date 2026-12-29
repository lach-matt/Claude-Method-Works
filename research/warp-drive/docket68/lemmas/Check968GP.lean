/- Check968GP.lean (item 968, second reader GP). Lean 4 core only, no libraries.
   s = a universe's push, p = what pull is left at its plane, w = what its walls take of the bulk's
   bend, k = the bend. -/
namespace Check968GP

/-- Own push (387, 427), a fit in each (653) and one pull for the whole bulk (641): then the walls aren't alike. -/
theorem walls_differ (s t p q w v k : Int) (hp : 0 ≤ s) (hq : 0 ≤ t) (own : s ≠ t) (fit1 : s = p) (fit2 : t = q)
    (one1 : p*p + w = k) (one2 : q*q + v = k) : w ≠ v := by
  intro h
  subst h; subst fit1; subst fit2
  have e : s*s = t*t := by omega
  have : (s - t) * (s + t) = 0 := by grind
  rcases Int.mul_eq_zero.mp this with h | h
  · omega
  · omega

/-- And that road is open: pushes 3 and 4 under one bend 25. So "one bend" and "own push" don't shut each other out. -/
theorem both_hold : ∃ s t w v k : Int, s ≠ t ∧ s*s + w = k ∧ t*t + v = k ∧ 0 < w ∧ 0 < v :=
  ⟨3, 4, 16, 9, 25, by decide⟩

/-- Like sides of our own plane ask for one number on its own two sides; what the bend is elsewhere doesn't come in. -/
theorem like_sides_local (b c w k elsewhere : Int) (hb : 0 ≤ b) (hc : 0 ≤ c) (l : b*b + w = k) (r : c*c + w = k) :
    b = c := by
  have _ := elsewhere
  have : (b - c) * (b + c) = 0 := by grind
  rcases Int.mul_eq_zero.mp this with h | h <;> omega

/-- A filling that marks a rest keeps its energy, too, without being a plain constant: the premise the page leaves
  out. -/
theorem filling_with_a_rest : ∃ t x z : Int, t ≠ x ∧ 8*z = t + 3*x + 4*z := ⟨-6, -2, -3, by decide⟩

/-- Alike for every speed along our sky (t = x) and only then is it one. -/
theorem no_rest_one_push (x z : Int) (h : 8*z = 4*x + 4*z) : x = z := by omega

/-- The known kinds with the neutrinos' other hands: +4 and not +1; nought where the Higgs's tie is 1/6 and not 1/24. -/
theorem kinds_with_hands : (4 : Int) + 48 - 4*12 = 4 := by decide
theorem kinds_tied (xi : Rat) : 4*(1 - 6*xi) + 48 - 48 = 0 ↔ xi = 1/6 := by grind

/-- An edge at right angles is bare just when the extra term is nought; with any extra term it isn't. -/
theorem edge_not_bare (al k1 k2 : Rat) (h1 : k1 ≠ 0) (h2 : k2 ≠ 0) (ha : al ≠ 0) : 320*al*k1*k2 ≠ 0 := by
  intro h
  have h3 : al*k1*k2 = 0 := by grind
  have h4 : al*k1 = 0 ∨ k2 = 0 := by exact Rat.mul_eq_zero.mp h3
  rcases h4 with h4 | h4
  · rcases Rat.mul_eq_zero.mp h4 with h5 | h5
    · exact ha h5
    · exact h1 h5
  · exact h2 h4

end Check968GP
