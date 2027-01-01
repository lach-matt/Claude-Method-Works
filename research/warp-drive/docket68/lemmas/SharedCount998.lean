/- SHAREDCOUNT-998: the count of what two sides share, step by step. Lean 4, core only.
   h: shared bits in whole numbers. A step is either something that one side does alone, or one bit's worth of stuff
   that passes from one side to the other. The two facts on entropies that the steps use (what is shared can't grow by
   what a side does alone; one bit that passes changes it by one at the most) are mathematics, recalled, and tried by
   numbers in sharedcount_998.py, c03 and c04. -/

inductive Run : Nat → Nat → Nat → Prop
  | nil (h : Nat) : Run h h 0
  | alone {h a b c : Nat} (r : Run h a c) (le : b ≤ a) : Run h b c
  | pass  {h a b c : Nat} (r : Run h a c) (up : b ≤ a + 1) (dn : a ≤ b + 1) : Run h b (c + 1)

/-- Whatever each side does alone, and however often: no more than was there at first and what has passed. -/
theorem no_more {h e c : Nat} (r : Run h e c) : e ≤ h + c := by
  induction r with
  | nil => omega
  | alone _ le ih => omega
  | pass _ up _ ih => omega

/-- In one known state at first, and nothing passes: nought for good. -/
theorem nought_stays {e : Nat} (r : Run 0 e 0) : e = 0 := by
  have := no_more r; omega

/-- The same with nothing lost: what a side does alone changes nothing. -/
inductive Whole : Nat → Nat → Nat → Prop
  | nil (h : Nat) : Whole h h 0
  | alone {h a c : Nat} (r : Whole h a c) : Whole h a c
  | pass  {h a b c : Nat} (r : Whole h a c) (up : b ≤ a + 1) (dn : a ≤ b + 1) : Whole h b (c + 1)

theorem within {h e c : Nat} (r : Whole h e c) : e ≤ h + c ∧ h ≤ e + c := by
  induction r with
  | nil => omega
  | alone _ ih => exact ih
  | pass _ up dn ih => omega

/-- Three parts in one known state: hole H, partners P, glow G. From the plain sum rule for each pair of them. -/
theorem three (H P G : Int) (a : H ≤ P + G) (b : P ≤ H + G) (c : G ≤ H + P) :
    H ≤ P + G ∧ P - G ≤ H ∧ G - P ≤ H := by omega

/-- Told and shared fit in the room together: if all N are shared, nothing is left to tell. -/
theorem full_tells_nothing (room told shared : Nat) (r : told + shared ≤ room) (f : shared = room) : told = 0 := by omega

/-- A full hole shares with the partners alone half of (room + partners - glow); doubled, to stay whole. -/
theorem partners_part (N k g x y : Int) (px : x = N + k - g) (gx : y = N + g - k) : x + y = 2 * N := by omega
