/- CHECK-POLEFIELDS-1011: the second reader's short exact steps (Lean core only, nothing imported).
   Lines and round trips are whole numbers. -/
namespace CheckPoleFields1011

/-- Light the only circle left, with a part p of it on a circle of the set's own: k round trips shrink only if k is
    nought. So no line of light ends. -/
theorem only_light_left (k p : Int) (hp : p ≠ 0) (shrinks : k * p = 0) : k = 0 := by
  rcases Int.mul_eq_zero.mp shrinks with h | h
  · exact h
  · exact absurd h hp

/-- A second light left beside it: t round trips of the turned part, x of the circle, and only x is kept. Then there are
    round trips that shrink and carry light's lines. -/
theorem a_second_light_lets_lines_end : ∃ t x : Int, x = 0 ∧ 1 * t + 1 * x ≠ 0 := ⟨1, 0, rfl, by decide⟩

/-- A skin slid along a hidden way with no end crossing it: the same net at every depth. -/
theorem slides (net : Nat → Int) (h : ∀ n, net (n + 1) = net n) : ∀ n, net n = net 0
  | 0 => rfl
  | n + 1 => by rw [h n, slides net h n]
/-- So a light that is alone at a rim has nought there and everywhere: a set broken at a rim alone makes no end. -/
theorem rim_makes_none (net : Nat → Int) (h : ∀ n, net (n + 1) = net n) (rim : net 0 = 0) (n : Nat) : net n = 0 := by
  rw [slides net h n, rim]
/-- One light in both skies: an end reads the same in the one (0) and in the other (n), and not turned round. -/
theorem same_sign_in_both (net : Nat → Int) (h : ∀ n, net (n + 1) = net n) (n : Nat) (one : net 0 = 1) : net n ≠ -1 := by
  rw [slides net h n, one]; decide
/-- A hole that ends at depth d in a light that runs on past it keeps nothing: past it the skin closes. -/
theorem thin_hole_keeps_none (net : Nat → Int) (h : ∀ n, net (n + 1) = net n) (d : Nat) (past : net d = 0) : net 0 = 0 := by
  rw [← slides net h d, past]

/-- Separate prices a x^4 + b x^2 + c, alike for (5, 0) and (3, 4), two places of one length: then a = 0. -/
theorem alike_prices_are_squares (a b c : Int)
    (h : (a * 625 + b * 25 + c) + c = (a * 81 + b * 9 + c) + (a * 256 + b * 16 + c)) : a = 0 := by omega
/-- And a plain square b x^2 has no second place of rest, so no sheet. -/
theorem a_square_has_one_rest (b x : Int) (hb : 0 < b) (rest : b * (x * x) = 0) : x * x = 0 := by
  rcases Int.mul_eq_zero.mp rest with h | h
  · omega
  · exact h
/-- One price by length alone with two places of rest that are parted: length nought, and length 2. -/
def price (s : Int) : Int := s * ((s - 4) * (s - 4))
theorem one_field_can_do_both : price 0 = 0 ∧ price 4 = 0 ∧ 0 < price 1 ∧ 0 < price 2 ∧ 0 < price 3 := by decide

/-- A tie by a shift: what leaves a skin is the other field's own, for light's runs round the rims cancel. -/
theorem shift_tie (rims other out : Int) (closed : rims = 0) (h : out = rims + other) : out = other := by omega

/-- Nine quark pairs of 1/6 can't sum to nought; one new pair of -9/6 mends it. So "can't be added" is for known kinds. -/
theorem known_kinds_alone : 9 * 1 ≠ (0 : Int) ∧ 9 * 1 + 1 * (-9) = (0 : Int) := by decide

/-- TURNED without a pointer doesn't give ENDS. -/
structure World where
  turned : Bool
  pointer : Bool
  ends : Bool
  law : turned = true → pointer = true → ends = true
theorem turned_alone_is_too_little : ∃ w : World, w.turned = true ∧ w.ends = false :=
  ⟨⟨true, false, false, by decide⟩, rfl, rfl⟩
theorem with_a_pointer (w : World) (a : w.turned = true) (b : w.pointer = true) : w.ends = true := w.law a b
end CheckPoleFields1011
