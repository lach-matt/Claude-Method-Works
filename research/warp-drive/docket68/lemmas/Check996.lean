/- Check996.lean: second reading of PLANCK-996 and ELL-996 (item 996).  Lean 4, core only.
   Whole numbers stand for amounts told in a fine enough unit; Rat where something is divided. -/
namespace Check996

/-- Rooms of one grain share gravity's one wave.  What the rooms with a universe in them have is at most the whole. -/
def whole : List (Bool × Nat) → Nat
  | [] => 0
  | (_, x) :: t => x + whole t
def seated : List (Bool × Nat) → Nat
  | [] => 0
  | (true, x) :: t => x + seated t
  | (false, _) :: t => seated t

theorem seated_rooms_at_most_the_whole : ∀ l, seated l ≤ whole l := by
  intro l
  induction l with
  | nil => exact Nat.le_refl 0
  | cons a t ih =>
    obtain ⟨b, x⟩ := a
    cases b <;> simp only [seated, whole] <;> omega

/-- So a share is a room's and no universe's: count it once for each universe in the room, and enough of them pass any
    whole. -/
theorem shares_arent_the_universes (V s : Nat) (hs : 0 < s) : ∃ n, V < n * s :=
  ⟨V + 1, Nat.lt_of_lt_of_le (Nat.lt_succ_self V) (Nat.le_mul_of_pos_right (V + 1) hs)⟩

/-- A weight's pull far off and far in, (r² + 3p²/2)(r² + p²)^(-3/2), p the depth by light's count: put into the law all
    that is left is this, times p^0 (r² + p²)^(-5/2); it is nought for every number of hidden ways. -/
theorem far_field_solves (r p : Int) :
    24 * (p * p) + 16 * (r * r) + 2 * (2 * (r * r) + 3 * (p * p)) - 10 * (2 * (r * r) + 3 * (p * p)) = 0 := by grind

/-- Four sheets at right angles: the whole weight over the weight of the slice through our place is the reach itself. -/
theorem slice_gives_the_reach (a b c d : Rat) : 16 * (a * b * c * d) / 120 = a * (8 * (b * c * d) / 60) := by grind

/-- 811 and 814 are one fact.  L: own length squared, h: the height, N2: the count of beats on one and the same way,
    squared, with N2 L = s h.  Lengths squared go as the heights just when the counts are alike. -/
theorem one_fact_two_tellings (L L' h h' N2 N2' s : Int) (hs : s ≠ 0) (hh : h ≠ 0) (hh' : h' ≠ 0) (hL : L ≠ 0)
    (one : N2 * L = s * h) (two : N2' * L' = s * h') : L * h' = L' * h ↔ N2 = N2' := by
  have a : (N2 * L) * (s * h') = (N2' * L') * (s * h) := by rw [one, two]; grind
  constructor
  · intro e
    have b : N2 * (s * (L * h')) = N2' * (s * (L * h')) := by
      have c : N2 * (s * (L * h')) = N2' * (s * (L' * h)) := by grind
      rw [c, e]
    exact Int.eq_of_mul_eq_mul_right (Int.mul_ne_zero hs (Int.mul_ne_zero hL hh')) b
  · intro e
    subst e
    have hN : N2 ≠ 0 := by
      intro z; rw [z, Int.zero_mul] at one
      exact (Int.mul_ne_zero hs hh) one.symm
    have b : (N2 * s) * (L * h') = (N2 * s) * (L' * h) := by grind
    exact Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero hN hs) b

/-- Own time squared at a hidden place that one keeps to: whether a hidden way is a way (s = 1) or a second time
    (s = -1) isn't heard.  So the count needs no word on how many times the bulk has. -/
theorem second_time_unheard (s w t x : Int) : w * (t * t - x * x - s * (0 * 0)) = w * (t * t - x * x - 1 * (0 * 0)) := by
  simp

/-- Who moves along a hidden way as well counts no more than who keeps to one place. -/
theorem who_moves_in_counts_no_more (t x y : Int) : t * t - x * x - y * y ≤ t * t - x * x := by
  have : 0 ≤ y * y := by
    rcases Int.le_total 0 y with j | j
    · exact Int.mul_nonneg j j
    · exact Int.mul_nonneg_of_nonpos_of_nonpos j j
  omega

/-- A pace that only steepens, seen from its top, never comes down again: so gravity's walker is drawn home everywhere. -/
theorem drawn_home (F : Nat → Int) (top : F 0 ≤ F 1) (steepens : ∀ n, F (n + 1) - F n ≤ F (n + 2) - F (n + 1)) :
    ∀ n, F n ≤ F (n + 1) := by
  intro n
  induction n with
  | zero => exact top
  | succ n ih => have := steepens n; show F (n + 1) ≤ F (n + 2); omega

/-- "l is 12 widths over the swing squared" is exact if the width is told as the swing squared over the slopes squared
    and summed (k); l k = 12 is the field's law. -/
theorem width_as_told (S w k l : Rat) (told : S = w * k) (law : l * k = 12) : l * S = 12 * w := by grind

end Check996
