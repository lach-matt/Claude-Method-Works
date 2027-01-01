/- CheckSides1053: second reader of SIDES-1053 (item 1053). Lean 4, core only. Not in Lean, and told so in the page: every pull, every measured number, and that a law of the bulk is one. -/
namespace CheckSides1053

/-- 1. Strength drops out of a mirrored shape: each side's step is its strength's weight times one table, so any two weights give what their sum gives. -/
theorem any_two_strengths (w1 w2 X : Int) : w1 * X + w2 * X = (w1 + w2) * X := (Int.add_mul w1 w2 X).symm

/-- 2. Of the two bends that one constant allows with a longer term, one has gravity's waves weigh below nought: what they weigh is nought in sum (`x`, `y`: the bends squared). -/
theorem second_bend_weighs_below (a x y : Int) (same : 6 * x - 12 * a * (x * x) = 6 * y - 12 * a * (y * y)) (h : x ≠ y) : (1 - 4 * a * x) + (1 - 4 * a * y) = 0 := by
  have e : (x - y) * ((1 - 4 * a * x) + (1 - 4 * a * y)) = 0 := by grind
  cases Int.mul_eq_zero.mp e with
  | inl z => exact absurd (by omega) h
  | inr z => exact z

def times {α : Type} (f : α → α) : Nat → α → α
  | 0, s => s
  | k + 1, s => f (times f k s)

/-- 3. States that the law doesn't tell apart are alike in every amount at once, after any number of turns: none (one state), one (a mirror, a turned field), or many (places of rest in a ring). -/
theorem not_told_apart {State Name Val : Type} (amount : Name → State → Val) (turn : State → State) (one_law : ∀ n s, amount n (turn s) = amount n s) :
    ∀ (k : Nat) (s : State) (n : Name), amount n (times turn k s) = amount n s := by
  intro k s n
  induction k with
  | zero => rfl
  | succ k ih => exact (one_law n (times turn k s)).trans ih

/-- 4. Home, but a step off: a field that is an angle can be back at its place while a filling tied to it has gone one step, and then an amount that hangs on the filling is unlike. -/
theorem home_but_a_step_off : ∃ (place : Nat → Nat) (filling : Nat → Int) (weigh : Int → Int), place 0 = place 4 ∧ weigh (filling 0) ≠ weigh (filling 4) :=
  ⟨fun t => t % 4, fun t => 1 + t / 4, fun q => q * q, by decide⟩

/-- 5. A trade that serves one width needn't serve the next; so "alike at every width" says more than "alike now". -/
theorem one_width_isnt_every : ∃ A D x y : Int, A * x + D = 0 ∧ A * y + D ≠ 0 := ⟨1, -1, 1, 2, by decide⟩

end CheckSides1053
