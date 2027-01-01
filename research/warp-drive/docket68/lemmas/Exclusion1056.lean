/- Exclusion and the nought on a sheet (item 1056). Core only. -/
namespace Exclusion1056

/-- One law for a mirror and for a swap: what turns its sign under a move is nought wherever the move moves nothing. -/
theorem one_law {A : Type} (m : A → A) (f : A → Int) (odd : ∀ x, f (m x) = - f x) (x : A) (h : m x = x) : f x = 0 := by
  have h1 := odd x
  rw [h] at h1
  omega

/-- The swap of two alike things: never both in one state. -/
theorem excluded {A : Type} (f : A × A → Int) (odd : ∀ a b, f (b, a) = - f (a, b)) (a : A) : f (a, a) = 0 :=
  one_law (fun p => (p.2, p.1)) f (fun p => odd p.1 p.2) (a, a) rfl

/-- The mirror at a sheet: nought on it. -/
theorem nought_on_the_sheet (f : Int → Int) (odd : ∀ x, f (-x) = - f x) : f 0 = 0 :=
  one_law (fun x => -x) f odd 0 rfl

/-- Two alike things in the four hidden ways: their swap turns all four, and the product of the four doesn't turn. -/
theorem g_is_even (a b c d : Int) : (-a) * (-b) * (-c) * (-d) = a * b * c * d := by
  simp [Int.neg_mul, Int.mul_neg]

theorem one_mirror_turns_g (a b c d : Int) : (-a) * b * c * d = - (a * b * c * d) := by
  simp [Int.neg_mul]

/-- N alike things on a line: the lowest excluded wave is never of the fourth degree. -/
theorem never_four (n : Nat) : n * (n - 1) ≠ 2 * 4 := by
  intro h
  by_cases h4 : n ≤ 3
  · have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by omega
    rcases this with r | r | r | r <;> subst r <;> simp at h
  · have a : 4 ≤ n := by omega
    have b : 3 ≤ n - 1 := by omega
    have c : 4 * 3 ≤ n * (n - 1) := Nat.mul_le_mul a b
    omega

/-- Two beside a wall: two walls and two meetings. -/
theorem two_beside_a_wall : 2 * 2 = 4 ∧ 3 * 2 / 2 + 1 = 4 ∧ 1 + 1 + 1 + 1 = 4 := by decide

/-- The product can't tell which field is which; the hand can, and two alike slopes leave none (two ways). -/
theorem product_is_blind (a b c d : Int) : c * b + d * a = a * d + b * c := by
  rw [Int.mul_comm c b, Int.mul_comm d a]; omega
theorem hand_is_not (a b c d : Int) : c * b - d * a = - (a * d - b * c) := by
  rw [Int.mul_comm c b, Int.mul_comm d a]; omega
theorem two_alike_fields_hold_nothing (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm a b]; omega

/-- Unlike signs at the ends need a nought between; (the other way round fails: `a_nought_is_not_enough`). -/
theorem a_nought_between (f : Nat → Int) (n : Nat) (a : f 0 < 0) (b : 0 < f n) : ∃ i, f i ≤ 0 ∧ 0 < f (i + 1) := by
  induction n with
  | zero => omega
  | succ k ih =>
    by_cases h : 0 < f k
    · exact ih h
    · exact ⟨k, by omega, b⟩
theorem a_nought_is_not_enough : ∃ f : Int → Int, f 0 = 0 ∧ ∀ x, 0 ≤ f x :=
  ⟨fun _ => 0, rfl, fun _ => Int.le_refl 0⟩

/-- Only the ends count: steps along a way add up to last less first. -/
def steps (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => steps f n + (f (n + 1) - f n)
theorem only_the_ends (f : Nat → Int) (n : Nat) : steps f n = f n - f 0 := by
  induction n with
  | zero => simp [steps]
  | succ k ih => simp [steps, ih]; omega
/-- Matter's law comes home with the field: as many of either hand. -/
theorem home_holds_none (f : Nat → Int) (n : Nat) (h : f n = f 0) : steps f n = 0 := by
  rw [only_the_ends]; omega
/-- It comes home turned: an odd number of kinds never leaves nought. -/
theorem turned_leaves_one (kinds plus : Int) (odd : kinds % 2 = 1) : (kinds - plus) - plus ≠ 0 := by omega
/-- The field turns on and on: next sheets have unlike hands all the same. -/
theorem next_has_the_other_hand (m : Nat → Int) (turned : ∀ t, m (t + 1) = - m t) (t : Nat) :
    m (t + 2) - m (t + 1) = - (m (t + 1) - m t) := by
  have a := turned t; have b : m (t + 2) = - m (t + 1) := turned (t + 1)
  omega

/-- Sixteen: four places, each full or empty; as many of one hand as of the other. -/
def filled (n : Nat) : Nat := n % 2 + n / 2 % 2 + n / 4 % 2 + n / 8 % 2
theorem sixteen : (List.range 5).map (fun k => ((List.range 16).filter (fun n => filled n == k)).length) = [1, 4, 6, 4, 1] := by decide
theorem eight_and_eight : ((List.range 16).filter (fun n => filled n % 2 == 0)).length = 8 := by decide

/-- The count of kinds in the glow, times eight. -/
theorem kinds : 8 * 28 + 7 * 90 = 854 ∧ 854 * 100 = 8 * 10675 := by decide

end Exclusion1056
