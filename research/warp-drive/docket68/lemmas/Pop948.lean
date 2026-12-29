/-  Pop948: a crowd of universes beside us, over all values (item 948).  Lean 4 core only, no axioms added.
    Weights are whole numbers, in a unit as small as you like.  One step down halves a gravity's R, so what lies there
    weighs a quarter as much (R squared, exact by `POP-948.md`, 1).  Put in by hand: one gravity for all, each held. -/
namespace Pop948

/-! ### 1. any universe whatever may lie beside us, if it lies deep enough -/

theorem lt_two_pow (w : Nat) : w < 2 ^ w := by
  induction w with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

theorem lt_four_pow (w : Nat) : w < 4 ^ w := by
  induction w with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

/-- own weight w (any at all), limit L: from some depth k on, w / 4^k is within the limit -/
theorem room_for_any (w L : Nat) (hL : 0 < L) : ∃ k, w ≤ L * 4 ^ k :=
  ⟨w, Nat.le_trans (Nat.le_of_lt (lt_four_pow w)) (Nat.le_mul_of_pos_left _ hL)⟩

/-- and deeper still it stays so -/
theorem deeper_too (w L k d : Nat) (h : w ≤ L * 4 ^ k) : w ≤ L * 4 ^ (k + d) :=
  Nat.le_trans h (Nat.mul_le_mul_left L (Nat.pow_le_pow_right (by decide) (Nat.le_add_right k d)))

/-- no last one: member k is four times as heavy by its own measure as the one before, each lies one step deeper,
    each weighs the same here, and no two are alike -/
theorem endless_and_unlike (L : Nat) (hL : 0 < L) :
    (∀ k, 4 ^ k ≤ L * 4 ^ k) ∧ (∀ i j, i < j → 4 ^ i < 4 ^ j) :=
  ⟨fun _ => Nat.le_mul_of_pos_left _ hL, fun _ _ h => Nat.pow_lt_pow_right (by decide) h⟩

/-! ### 2. a row of twins ends; one heat for all doesn't -/

/-- n twins in a row, each 71 times lighter here than the one before; the unit is the last one's weight -/
def row : Nat → Nat
  | 0 => 0
  | n + 1 => row n + 71 ^ n

theorem row_sum (n : Nat) : 70 * row n + 1 = 71 ^ n := by
  induction n with
  | zero => decide
  | succ k ih => show 70 * (row k + 71 ^ k) + 1 = 71 ^ (k + 1); rw [Nat.pow_succ]; omega

/-- however long the row, all of it together weighs under a seventieth of our own sky (71 ^ n in that unit) -/
theorem row_ends (n : Nat) : 70 * row n < 71 ^ n := by have := row_sum n; omega

/-- alike as read from here: past any limit, whatever each weighs -/
theorem one_heat_no_end (w L : Nat) (hw : 0 < w) : ∃ n, L < n * w :=
  ⟨L + 1, Nat.lt_of_lt_of_le (Nat.lt_succ_self L) (Nat.le_mul_of_pos_right _ hw)⟩

/-! ### 3. a limit on the crowd and a limit on each -/

def total : List Nat → Nat
  | [] => 0
  | x :: l => x + total l

theorem crowd_limit_is_each_ones (l : List Nat) (L : Nat) (h : total l ≤ L) : ∀ x ∈ l, x ≤ L := by
  induction l with
  | nil => intro x hx; cases hx
  | cons a t ih =>
    intro x hx
    have ht : a + total t ≤ L := h
    cases hx with
    | head => omega
    | tail _ hm => exact ih (by omega) x hm

/-- but not the other way about -/
theorem each_ones_is_not_the_crowds : ∃ (l : List Nat) (L : Nat), (∀ x ∈ l, x ≤ L) ∧ L < total l :=
  ⟨[1, 1], 1, by decide, by decide⟩

/-- warmth and matter never cancel -/
theorem no_hiding (l : List Nat) (h : total l = 0) : ∀ x ∈ l, x = 0 := by
  intro x hx
  have := crowd_limit_is_each_ones l 0 (by omega) x hx
  omega

def signed : List Int → Int
  | [] => 0
  | x :: l => x + signed l

/-- pushes can: as many as you like, each as big as you like -/
theorem pushes_may_cancel (p : Int) (hp : 0 < p) (n : Nat) :
    ∃ l : List Int, l.length = 2 * n ∧ (∀ x ∈ l, x = p ∨ x = -p) ∧ signed l = 0 := by
  induction n with
  | zero => exact ⟨[], rfl, (by intro x hx; cases hx), rfl⟩
  | succ k ih =>
    obtain ⟨l, h1, h2, h3⟩ := ih
    refine ⟨p :: -p :: l, ?_, ?_, ?_⟩
    · show l.length + 1 + 1 = 2 * (k + 1); omega
    · intro x hx
      cases hx with
      | head => exact Or.inl rfl
      | tail _ hx => cases hx with
        | head => exact Or.inr rfl
        | tail _ hx => exact h2 x hx
    · show p + (-p + signed l) = 0; omega

/-! ### 4. what goes against it: by weight a crowd can't be told from one -/

theorem one_does_for_many (l : List Nat) : ∃ x : Nat, total [x] = total l := ⟨total l, Nat.add_zero _⟩

end Pop948
