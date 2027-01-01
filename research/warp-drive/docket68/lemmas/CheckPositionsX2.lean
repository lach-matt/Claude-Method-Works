/-! CheckPositionsX2.lean -- item 1031, second reader of B and C. Lean 4 core only. Whole numbers in any one ruler. -/
namespace CheckPositionsX2

/-- Round the edge of a wall the steps of the bulk's constant add to nought: where the wall steps it, something else has to
    step it back. So a wall that steps the constant has no free end. -/
theorem no_free_end (a b c d : Int) (wall : b - a ≠ 0) : ¬ (c - b = 0 ∧ d - c = 0 ∧ a - d = 0) := by omega

/-- Three pulls that meet in a line close a triangle. A wall that pulls more than our plane's two sides together can't end on it. -/
theorem no_end_on_ours (w p s t : Nat) (soft : 2 * p < w) (hs : s ≤ p) (ht : t ≤ p) : ¬ w ≤ s + t := by omega

/-- Still states of a field of matter at a crossing: its turn across the one sheet times its turn across the other. -/
def stands (p w : Int) : Int := p * w
/-- Matter that feels no turn at our plane stands nowhere on it, whatever the wall does. -/
theorem none_on_ours (w : Int) : stands 0 w = 0 := by simp [stands]
/-- Matter that feels both stands there, and its hand is turned if the wall's turn is. -/
theorem some_on_ours (p w : Int) (hp : p ≠ 0) (hw : w ≠ 0) : stands p w ≠ 0 := Int.mul_ne_zero hp hw
theorem other_hand (p w : Int) : stands p (-w) = - stands p w := by simp [stands, Int.mul_neg]

/-- One field that goes round once and comes back: what hangs on it turns an even number of times. So what turns at n's plane
    turns at ours or somewhere else, too. -/
theorem even_round (a b c : Bool) : xor (xor a b) (xor (xor b c) (xor c a)) = false := by cases a <;> cases b <;> cases c <;> rfl

/-- Charged kinds of spin one half and nought all push light's strength one way: none of them can hide another. -/
theorem none_cancels (q r : Int) (hq : q ≠ 0) : 0 < q * q + r * r := by
  have h1 : 0 < q * q := by
    rcases Int.lt_or_gt_of_ne hq with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  have h2 : 0 ≤ r * r := by
    rcases Int.le_total 0 r with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

/-- k sheets laid, each at rest, and our sky flat: k + 1 conditions. With k distances that can move, one fit is left. -/
theorem one_fit_left (k : Nat) : (k + 1) - k = 1 := by omega

/-- Heavy hydrogen at 5.1, in 1e-5 MeV, light's share 100000 or 63000: the electron is swallowed by the plain one only. -/
theorem heavy_hydrogen_stays : 129333 - 25000 < 117530 ∧ 117530 + 209000 < 129333 - 25000 + 222457 ∧ 117530 + 209000 < 129333 - 15750 + 222457 := by decide

end CheckPositionsX2
