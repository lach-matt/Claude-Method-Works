/- Sides1053: the ways in which our plane's two sides come out alike (item 1053). Lean 4, core only. Amounts are whole numbers in units as fine as one likes.
   Not in Lean, and told so in SIDES-1053.md: every pull on the hole, every measured number, and that a law of the bulk is even. -/
namespace Sides1053

/-- 1. Bend squared, in sixths: strength times (standing energy + the rest). For any strengths and any rest there is a standing energy on the second side that makes the bends agree
    (strength 1 there), and only one. So the one-constant case is one member of a whole family. -/
theorem one_for_each (G1 e1 s1 s2 e2 : Int) : (1 * (e2 + s2) = G1 * (e1 + s1)) ↔ e2 = G1 * (e1 + s1) - s2 := by
  constructor <;> intro h <;> omega

/-- 2. Four pairs of sides with unlike constants and one bend (sixths): filling (it takes from the bend), a field's slope, strength, all three. -/
theorem four_examples : (1 : Int) * (12 + 0) = 1 * (13 + -1) ∧ 1 * (12 + 0) = 1 * (8 + 4) ∧ 1 * (12 + 0) = 2 * (6 + 0) ∧ 1 * (9 + 3) = 3 * (2 + 2) := by decide

/-- 3. A way home: from any member of the family one reaches the one-constant case by steps, and the bends agree at each: first the rest is traded back into standing energy on either side. -/
theorem way_home (e1 s1 e2 s2 : Int) (like : e1 + s1 = e2 + s2) (t u : Int) :
    (e1 + t) + (s1 - t) = (e2 + u) + (s2 - u) ∧ (e1 + s1) + 0 = (e2 + s2) + 0 := by constructor <;> omega

/-- 4. One law, even under a turn (the heavy field's sign, or a mirror): then every amount that hangs on the state is alike on both sides, however many amounts there are. -/
theorem even_law_many {State Name Val : Type} (amount : Name → State → Val) (turn : State → State)
    (even : ∀ s, (fun n => amount n (turn s)) = fun n => amount n s) (near_side far_side : State) (turned : far_side = turn near_side) :
    ∀ n, amount n far_side = amount n near_side := by intro n; rw [turned]; exact congrFun (even near_side) n

/-- The same for one amount. -/
theorem even_law {State Val : Type} (amount : State → Val) (turn : State → State) (even : ∀ s, amount (turn s) = amount s) (s : State) : amount s = amount (turn s) := (even s).symm

/-- 5. What hangs on a field that doesn't jump at our plane is alike there by itself. -/
theorem shared_value {Val Amount : Type} (amount : Val → Amount) (v1 v2 : Val) (joined : v1 = v2) : amount v1 = amount v2 := congrArg amount joined

/-- 6. Yet an amount may differ and no harm done, if the bend doesn't ask for it: here light's strength. -/
theorem unlike_and_harmless : ∃ (side1 side2 : Int × Int) (bend : Int × Int → Int), bend side1 = bend side2 ∧ side1 ≠ side2 :=
  ⟨(6, 1), (6, 3), fun s => s.1, rfl, by decide⟩

/-- 7. With a longer term one standing energy allows two bends ... -/
theorem one_constant_two_bends : ∃ x y : Int, 2 * (3 * x - x * x) = 2 * (3 * y - y * y) ∧ 0 < x ∧ 0 < y ∧ x ≠ y := ⟨1, 2, by decide⟩

/-- 7b. ... and at one of the two gravity's own waves weigh below nought (`x`, `y`: the bends squared; `a`: the longer term). Second reader. -/
theorem second_bend_weighs_below (a x y : Int) (same : 6 * x - 12 * a * (x * x) = 6 * y - 12 * a * (y * y)) (h : x ≠ y) : (1 - 4 * a * x) + (1 - 4 * a * y) = 0 := by
  have e : (x - y) * ((1 - 4 * a * x) + (1 - 4 * a * y)) = 0 := by grind
  cases Int.mul_eq_zero.mp e with
  | inl z => exact absurd (by omega) h
  | inr z => exact z

/-- 8. A trade between two unlike things that pull by other powers of the hole's size can't serve for two sizes: each has to vanish by itself. `x`, `y`: size to the third power. -/
theorem no_trade (A D x y : Int) (at_x : A * x + D = 0) (at_y : A * y + D = 0) (diff : x ≠ y) : A = 0 ∧ D = 0 := by
  have h : A * (x - y) = 0 := by rw [Int.mul_sub]; omega
  cases Int.mul_eq_zero.mp h with
  | inl a => subst a; simp at at_x; exact ⟨rfl, at_x⟩
  | inr b => exact absurd (by omega) diff

/-- 9. What the rows ask of the sides is less than likeness: that all they differ in, summed, pulls less than what draws the hole back. Like sides are the case nought. -/
theorem enough (lean_ most : Int) (some_ : 0 < most) (alike : lean_ = 0) : -most < lean_ ∧ lean_ < most := by omega
theorem and_not_needed : ∃ lean_ most : Int, -most < lean_ ∧ lean_ < most ∧ lean_ ≠ 0 := ⟨1, 2, by decide⟩

/-- 10. The lines made so many that they outdo it: the hold follows without the premise SIDES. -/
theorem lines_do_it (lean_ lines bend : Int) (outdo : lean_ < lines) (b : 0 ≤ bend) : lean_ < lines + bend := by omega

/-- 11. An unlike constant never fades: the same amount of growth is added to both squared bends. -/
theorem growth_leaves_it (k1 k2 H1 H2 : Int) : (k1 + H1) - (k2 + H1) = (k1 + H2) - (k2 + H2) := by omega

end Sides1053
