/- CheckHome1061: the second reader's finite part (SAMESTATE-1061, TRUEMIRROR-1061, M's 1065). Lean 4, core only.
   Not in Lean, and told so on the page: every amount, and that our plane is a full turn. -/
namespace CheckHome1061

/-- 1. Like sides and lines enough for our plane's thickness give what the hole asks: drawn back harder than all that draws it off. -/
theorem like_sides_do (lean thick lines : Nat) (alike : lean = 0) (enough : thick < lines) : lean + thick < lines := by omega
/-- 1b. And not the other way: there is a world with unlike sides in which the hole is held all the same. -/
theorem needn't_be_alike : ∃ lean thick lines : Nat, lean + thick < lines ∧ ¬ (lean = 0) := ⟨3, 1, 5, by decide, by decide⟩
/-- 1c. One state on both sides gives like sides, and like sides don't give one state: HOME says more than SIDES. -/
theorem home_says_more : (∀ (S : Type) (amount : S → Nat) (near far : S), near = far → amount near = amount far) ∧
    ∃ (amount : Nat → Nat) (near far : Nat), amount near = amount far ∧ near ≠ far :=
  ⟨fun _ _ _ _ h => by rw [h], fun _ => 7, 0, 1, rfl, by decide⟩

/-- 2. Rooms 0 to 15, one bit a way; bit 3 is ours. Here less there, over all rooms. -/
def side (V : Nat → Int) : Int := (V 0 + V 1 + V 2 + V 3 + V 4 + V 5 + V 6 + V 7) - (V 8 + V 9 + V 10 + V 11 + V 12 + V 13 + V 14 + V 15)
/-- 2a. A layout that keeps itself when all four ways are turned over (s, d and g alone) has sides alike as wholes in every function of it, gravity's roots too. -/
theorem even_layout (V f : Nat → Int) (g : Int → Int) (even : ∀ s < 16, V (s ^^^ 15) = V s) (hf : f = fun s => g (V s)) : side f = 0 := by
  have h0 : V 15 = V 0 := even 0 (by decide); have h1 : V 14 = V 1 := even 1 (by decide); have h2 : V 13 = V 2 := even 2 (by decide)
  have h3 : V 12 = V 3 := even 3 (by decide); have h4 : V 11 = V 4 := even 4 (by decide); have h5 : V 10 = V 5 := even 5 (by decide)
  have h6 : V 9 = V 6 := even 6 (by decide); have h7 : V 8 = V 7 := even 7 (by decide)
  subst hf; simp only [side, h0, h1, h2, h3, h4, h5, h6, h7]; omega
/-- 2b. No part with our way's sign alone, yet unlike once squares count: another way's p and a d of both. -/
def sg (i s : Nat) : Int := if s / 2 ^ i % 2 = 0 then 1 else -1
def noP (s : Nat) : Int := sg 2 s + sg 3 s * sg 2 s
theorem no_p_isnt_enough : side noP = 0 ∧ side (fun s => noP s * noP s) ≠ 0 := by decide
/-- 2c. An f puts our way's sign on the rooms as a p does: 2 x³ − r² x with r² = 4. -/
theorem f_counts_too : ∀ x ∈ [(1 : Int), -1], 2 * x ^ 3 - 4 * x = -2 * x := by decide

/-- 3. Eight weights for matter tied to four fields, charge kept: w < 4 the field's own, w ≥ 4 its partner. Mirror a turns weight a and the three partners of the others. -/
def turned (w a : Nat) : Bool := if w < 4 then w == a else w - 4 != a
theorem none_for_four : ∀ w < 8, ∃ a < 4, turned w a = true := by decide
theorem one_for_three : ∃ w < 8, ∀ a < 3, turned w a = false := by decide

/-- 4. What ends the own field's reach counts turns, (n − t)²: with n kept it is another state, with n one on it is home. -/
theorem home_with_one_more (n t : Int) : (n + 1 - (t + 1)) * (n + 1 - (t + 1)) = (n - t) * (n - t) := by
  have h : n + 1 - (t + 1) = n - t := by omega
  rw [h]
theorem not_home_if_kept : ∃ n t : Int, (n - (t + 1)) * (n - (t + 1)) ≠ (n - t) * (n - t) := ⟨0, 0, by decide⟩
/-- 5. Print's law in eight: with a field f along our four directions its partner g steps at each turn. -/
theorem partner_steps (f g t : Int) (h : f ≠ 0) : g - f * (t + 1) ≠ g - f * t := by
  rw [Int.mul_add]; omega

end CheckHome1061
