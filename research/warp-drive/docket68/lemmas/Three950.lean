/- Three950.lean -- item 950: one field law for the walls.  Lean 4 core only. -/

/-- Never alone, 1.  A smooth slope that is nowhere under nought and touches nought at a place has no tilt there.
    (c: its tilt, d: its bend, at the spot m/n beside the place, times n squared.) -/
theorem touch_is_level (c d : Int) (h : ∀ m n : Int, 0 ≤ c * (m * n) + d * (m * m)) : c = 0 := by
  have h1 := h (-c) (d * d + 1)
  have e : c * (-c * (d * d + 1)) + d * (-c * -c) = -((c * c) * (d * d - d + 1)) := by grind
  rw [e] at h1
  have p : 0 < d * d - d + 1 := by
    rcases Int.le_total 1 d with k | k
    · have := Int.mul_le_mul_of_nonneg_right k (show (0 : Int) ≤ d by omega); omega
    · rcases Int.le_total 0 d with j | j
      · have : d = 0 ∨ d = 1 := by omega
        rcases this with z | z <;> subst z <;> decide
      · have : 0 ≤ d * d := Int.mul_nonneg_of_nonpos_of_nonpos j j; omega
  have q : 0 ≤ c * c := by
    rcases Int.le_total 0 c with j | j
    · exact Int.mul_nonneg j j
    · exact Int.mul_nonneg_of_nonpos_of_nonpos j j
  have r : c * c = 0 := by
    rcases Int.lt_or_le 0 (c * c) with j | j
    · have := Int.mul_pos j p; omega
    · omega
  rcases Int.mul_eq_zero.mp r with z | z <;> exact z

/-- Never alone, 2.  The field's weight at a rest place is 36 c^2 - 42 S f^2 c, c the tilt of its slope there.  So a
    field with weight, whose turns never push inward, has no rest place: every wall has a next one. -/
theorem never_alone (c d S f2 : Int) (h : ∀ m n : Int, 0 ≤ c * (m * n) + d * (m * m)) :
    36 * (c * c) - 42 * (S * (f2 * c)) = 0 := by
  have := touch_is_level c d h
  subst this; simp

/-- The other kind: where the tilt isn't nought the slope is under nought on one side: the next turn pushes inward. -/
theorem next_turn_undoes (c : Int) (hc : c ≠ 0) : c * 1 < 0 ∨ c * (-1) < 0 := by omega

/-- Down the row the slopes are 1, 3, 5, ..., so after n places the height is n^2 steps: the n-th has R^(n^2). -/
def height : Nat → Nat
  | 0 => 0
  | n + 1 => height n + (2 * n + 1)

theorem the_row : ∀ n, height n = n * n := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => show height n + (2 * n + 1) = (n + 1) * (n + 1); rw [ih]; grind

/-- One whole turn on, law A: height C + q u + b2(u), where a turn adds 2 u + 1 to b2 (a turn = 1).  With q less by 2
    and C moved, nothing has changed: the law doesn't know which wall is ours. -/
theorem one_turn_on (C q u b b' : Int) (turn : b' = b + 2 * u + 1) :
    (C - q + 1) + (q - 2) * (u + 1) + b' = C + q * u + b := by subst turn; grind

/-- The law's height is a square in each reach: two sheets with their numbers swapped give the same sum. -/
theorem no_sheet_is_special (k0 k1 k2 k3 v0 v1 v2 v3 : Int) :
    k1 * k1 * v1 + k0 * k0 * v0 + k3 * k3 * v3 + k2 * k2 * v2 =
      k0 * k0 * v0 + k1 * k1 * v1 + k2 * k2 * v2 + k3 * k3 * v3 := by omega

/-- Whatever comes back after a third of a turn (walls trade places) and after a half (our plane's sides do) comes back
    after a sixth; counted in sixths. -/
theorem back_after_a_sixth (f : Int → Int) (third : ∀ x, f (x + 2) = f x) (half : ∀ x, f (x + 3) = f x) :
    ∀ x, f (x + 1) = f x := by
  intro x
  have a := third (x + 1)
  have b := half x
  have e : x + 1 + 2 = x + 3 := by omega
  rw [e] at a
  rw [← a, b]

/-- With one wall unlike only the half is left, and that isn't enough. -/
theorem one_unlike_spoils : ∃ f : Int → Int, (∀ x, f (x + 3) = f x) ∧ ¬ ∀ x, f (x + 1) = f x := by
  refine ⟨fun x => if x % 3 = 0 then 1 else 0, ?_, ?_⟩
  · intro x
    have : (x + 3) % 3 = x % 3 := by omega
    simp [this]
  · intro h
    have := h 0
    simp at this

/-- One qubit or two places.  Bits on the narrowest universe's face: 0.1139 X^6 (here 1139 X^6 / 10^4, X in tenths of a
    grain).  From 5.6 grains on they are over 3,500. -/
theorem qubit_or_two (X : Nat) (h : 56 ≤ X) : 3500 * 10 ^ 4 * 10 ^ 6 ≤ 1139 * X ^ 6 := by
  have p : 56 ^ 6 ≤ X ^ 6 := Nat.pow_le_pow_left h 6
  have n : 3500 * 10 ^ 4 * 10 ^ 6 ≤ 1139 * 56 ^ 6 := by decide
  exact Nat.le_trans n (Nat.mul_le_mul_left 1139 p)

/-- Einstein's mark: bend squared 1008/X^4.  Under one from 5.64 grains on, never at the record's 3.43. -/
theorem einsteins_mark : 1008 * 100 ^ 4 ≤ 564 ^ 4 ∧ 7 * 343 ^ 4 < 1008 * 100 ^ 4 ∧ 100 * 1008 * 100 ^ 4 ≤ 1782 ^ 4 := by
  decide

/- broken copies, each of which must be refused
--BAD theorem b1 (c d : Int) (h : ∀ m : Int, 0 ≤ c * m + d * (m * m)) : c = 0 := by grind
--BAD theorem b2 (c d S f2 : Int) : 36 * (c * c) - 42 * (S * (f2 * c)) = 0 := by grind
--BAD theorem b3 (c : Int) : c * 1 < 0 ∨ c * (-1) < 0 := by omega
--BAD theorem b4 : ∀ n, height n = 2 * n := by intro n; induction n with | zero => rfl | succ n ih => simp
--+ [height, ih]; omega
--BAD theorem b5 (C q u b b' : Int) (turn : b' = b + 2 * u + 1) :
--+ (C - q + 1) + (q - 1) * (u + 1) + b' = C + q * u + b := by
--+ subst turn; grind
--BAD theorem b6 (f : Int → Int) (third : ∀ x, f (x + 2) = f x) :
--+ ∀ x, f (x + 1) = f x := by intro x; have a := third (x + 1); grind
--BAD theorem b7 : ∀ f : Int → Int, (∀ x, f (x + 3) = f x) → ∀ x, f (x + 1) = f x := by intro f h x; have a := h x; grind
--BAD theorem b8 (X : Nat) (h : 14 ≤ X) : 3500 * 10 ^ 4 * 10 ^ 6 ≤ 1139 * X ^ 6 := by
--+ exact Nat.le_trans (by decide : 3500 * 10 ^ 4 * 10 ^ 6 ≤ 1139 * 14 ^ 6) (Nat.mul_le_mul_left 1139
(Nat.pow_le_pow_left h 6))
--BAD theorem b9 : 1008 * 100 ^ 4 ≤ 343 ^ 4 := by decide
-/
