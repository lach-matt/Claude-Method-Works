/- Item 968, part P.  Lean 4 core only.  Numbers are whole numbers or fractions; bends and pushes are told as bends. -/
namespace Find968P

/-- Beside a plane of any push s, in a bulk of bend p, the depth factor (times p) is pC - sS; what is left,
    slope squared less bend squared, is s^2 - p^2 at every depth.  Every push has its sky. -/
theorem every_push_has_its_sky (s p C S : Rat) (h : C * C - S * S = 1) :
    (p * S - s * C) * (p * S - s * C) - (p * C - s * S) * (p * C - s * S) = s * s - p * p := by grind

/-- Print's sum over a closed whole, line by line (n = 4): it uses only W'' = p^2 W and W'^2 = p^2 W^2 + H,
    and those hold for every push.  So a total of nought picks none. -/
theorem total_nought_picks_no_push (W W1 W2 p H : Rat) (h1 : W1 * W1 = p * p * W * W + H) (h2 : W2 = p * p * W) :
    3 * W * W * (W1 * W1) + W * W * W * W2 = 4 * (p * p) * (W * W * W * W) + 3 * H * (W * W) := by grind

/-- Stuff that draws (r of push, P of pressure, 3P no less than -r) only pulls the sky in harder than the misfit
  alone. -/
theorem stuff_only_shortens (s r P : Int) (hs : 0 ≤ s) (hr : 0 ≤ r) (hP : 0 ≤ r + 3 * P) :
    (s + r) * (s + r) - s * s ≤ 3 * (s + r) * (r + P) := by
  have a : 0 ≤ (s + r) * (r + 3 * P) := Int.mul_nonneg (by omega) hP
  have b : 0 ≤ r * r := Int.mul_nonneg hr hr
  grind

/-- Across a sheet of n directions whose bend jumps by 2i in each, mean bends adding up to T (their squares to Q):
    the bulk's bend steps by (n-1) x jump x T.  Any shape of the sheet, any number of directions. -/
theorem step_is_jump_times_mean (n i T Q : Rat) :
    ((T + n * i) * (T + n * i) - (Q + 2 * i * T + n * i * i)) - ((T - n * i) * (T - n * i) - (Q - 2 * i * T + n * i * i))
      = 4 * (n - 1) * i * T := by grind

/-- So for a sheet with a push the bend is one on both sides just when its mean bend is nought. -/
theorem one_bend_iff_even (i T : Int) (hi : i ≠ 0) : 4 * 6 * i * T = 0 ↔ T = 0 := by
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h | h
    · omega
    · exact h
  · intro h; simp [h]

/-- A filling with the same amounts at every depth and along every wall, alike along our sky:
    keeping its energy in the four hidden ways makes all its pushes one.  It is the plain constant. -/
theorem even_filling_is_plain (x z a b c : Int)
    (hz : 4 * (x - z) + (a - z) + (b - z) + (c - z) = 0) (ha : 4 * (x - a) + (z - a) + (b - a) + (c - a) = 0)
    (hb : 4 * (x - b) + (z - b) + (a - b) + (c - b) = 0) (hc : 4 * (x - c) + (z - c) + (a - c) + (b - c) = 0) :
    x = z ∧ z = a ∧ a = b ∧ b = c := by omega

/-- Like walls and unlike bends of our two planes: the bulk's bend can't be one.  "One bend for the whole bulk" and
    "each cell its own push behind like walls" shut each other out. -/
theorem never_both (b b' w K : Int) (hb : 0 ≤ b) (hb' : b < b') (h : b * b + 3 * w = K) : b' * b' + 3 * w ≠ K := by
  intro h'
  have : b * b < b' * b' := by
    have h1 : b * b ≤ b * b' := Int.mul_le_mul_of_nonneg_left (by omega) hb
    have h2 : b * b' < b' * b' := Int.mul_lt_mul_of_pos_right hb' (by omega)
    omega
  omega

/-- One strength of gravity in the bulk of five, G l = G5: unlike gravity is unlike l. -/
theorem own_gravity_own_l (g g' l l' G5 : Int) (h5 : G5 ≠ 0) (h : g * l = G5) (h' : g' * l' = G5) (hg : g ≠ g') :
    l ≠ l' := by
  intro e; subst e
  have : (g - g') * l = 0 := by grind
  rcases Int.mul_eq_zero.mp this with h0 | h0
  · omega
  · apply h5; rw [← h, h0]; simp

/-- Heavy sheets: with tension T and step D (in units with 4D < 3T^2) the outer bend of a bubble, D/(3T) - T/4, is under
    nought, and in a flat sky no bubble has that. -/
theorem heavy_sheets_hold_flat (T D : Int) (h : 4 * D < 3 * T * T) : ¬ (0 ≤ 4 * D - 3 * T * T) := by omega

/-- With whole steps of one sort the misfit is start + step x number: it is nought only if the step divides the start. -/
theorem one_sort_seldom_fits (start step n : Int) (h : start + step * n = 0) : step ∣ start := ⟨-n, by grind⟩

end Find968P
