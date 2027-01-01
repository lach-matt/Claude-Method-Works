/- Ell996.lean (item 996, part L).  Lean 4, core only.  The steps of the three readings of l that are algebra. -/
namespace Ell996

/-- Far in, minus a quarter of the distance squared answers an even draw, whatever the number n of hidden ways. -/
theorem same_for_any_ways (n : Int) : 2 * n - 2 * (n + 2) = -4 := by omega

/-- Four bends at any angles (aa ... dd: their squares; ab ... cd: how far two lean to each other).  Summed over the eight
    pairs of opposite corners the leanings drop out: on the mean the bulk's bend squared is the four squares added. -/
theorem corners_mean (aa bb cc dd ab ac ad bc bd cd : Int) :
    (aa + bb + cc + dd + 2 * (ab + ac + ad + bc + bd + cd)) + (aa + bb + cc + dd + 2 * (ab + ac - ad + bc - bd - cd))
    + (aa + bb + cc + dd + 2 * (ab - ac + ad - bc + bd - cd)) + (aa + bb + cc + dd + 2 * (ab - ac - ad - bc - bd + cd))
    + (aa + bb + cc + dd + 2 * (-ab + ac + ad - bc - bd + cd)) + (aa + bb + cc + dd + 2 * (-ab + ac - ad - bc + bd - cd))
    + (aa + bb + cc + dd + 2 * (-ab - ac + ad + bc - bd - cd)) + (aa + bb + cc + dd + 2 * (-ab - ac - ad + bc + bd + cd))
    = 8 * (aa + bb + cc + dd) := by omega

/-- So one of the four bends is at most half the bulk's own: the longest reach is two bend lengths or more (932). -/
theorem pixel_at_any_angle (w x y z K : Int) (h : w + x + y + z ≤ K) :
    4 * w ≤ K ∨ 4 * x ≤ K ∨ 4 * y ≤ K ∨ 4 * z ≤ K := by omega

/-- The balance reads the four squares added; the longest way's square w is at most that and at least a quarter of it. -/
theorem longest_way (w x y z : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) (a : x ≤ w) (b : y ≤ w) (c : z ≤ w) :
    w ≤ w + x + y + z ∧ w + x + y + z ≤ 4 * w := by omega

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with j | j
  · exact Int.mul_nonneg j j
  · exact Int.mul_nonneg_of_nonpos_of_nonpos j j

/-- Two sides that bend evenly, with reaches P and Q: push length, room and balance stand in this order. -/
theorem push_room_balance (P Q : Int) :
    4 * (P * Q) ≤ (P + Q) * (P + Q) ∧ (P + Q) * (P + Q) ≤ 4 * (P * P - P * Q + Q * Q) := by
  have h := sq_nonneg (P - Q)
  constructor <;> grind

/-- And they are one number only if the two sides are alike. -/
theorem one_only_if_alike (P Q : Int) (h : (P + Q) * (P + Q) = 4 * (P * Q)) : P = Q := by
  have k : (P - Q) * (P - Q) = 0 := by grind
  rcases Int.mul_eq_zero.mp k with j | j <;> omega

/-- 942's stretch: grain and walls by s, l by s cubed: our gravity doesn't notice (g: the grain). -/
theorem stretch (g a l s : Rat) : (g * s) ^ 6 * (l * a ^ 3) = g ^ 6 * ((l * s ^ 3) * (a * s) ^ 3) := by grind

/-- A law that tells our field's swing and width in grains notices: l then goes as the grain, and a stretch that also
    takes l by s cubed is none (m: l times the swing squared). -/
theorem field_law_sees (s m : Int) (hs : 0 < s) (hm : 0 < m) (both : s * s * s * m = s * m) : s = 1 := by
  have h1 : s * s * s = s := Int.eq_of_mul_eq_mul_right (by omega) both
  have h2 : s * s = 1 := Int.eq_of_mul_eq_mul_right (by omega) (show s * s * s = 1 * s by omega)
  rcases Int.lt_trichotomy s 1 with j | j | j
  · omega
  · exact j
  · have := Int.mul_le_mul (show (2 : Int) ≤ s by omega) (show (2 : Int) ≤ s by omega) (by omega) (by omega)
    omega

/-- A pace that never climbs less than k a step lies over the straight line of slope k: so the room is at most what the
    bend beside us says. -/
theorem over_first_slope (F : Nat → Int) (k : Int) (up : ∀ n, F n + k ≤ F (n + 1)) : ∀ n : Nat, F 0 + k * n ≤ F n := by
  intro n
  induction n with
  | zero => simp
  | succ n ih => have h := up n; have e : k * ((n + 1 : Nat) : Int) = k * n + k := by push_cast; grind
                 rw [e]; omega

def total : List Int → Int
  | [] => 0
  | x :: r => x + total r
def squares : List Int → Int
  | [] => 0
  | x :: r => x * x + squares r
def size : List Int → Int
  | [] => 0
  | _ :: r => 1 + size r

theorem about_any (x : Int) : ∀ l : List Int, 0 ≤ squares l - 2 * (x * total l) + size l * (x * x) := by
  intro l
  induction l with
  | nil => simp [squares, total, size]
  | cons y r ih => have h := sq_nonneg (y - x); simp only [squares, total, size]; grind

/-- A field's swing squared is at most its width times its slope squared, summed: so a given swing in a given width
    makes at least so much push, and the reach has a top, not a floor. -/
theorem swing_width : ∀ l : List Int, total l * total l ≤ size l * squares l := by
  intro l
  induction l with
  | nil => simp [squares, total, size]
  | cons y r ih => have h := about_any y r; simp only [squares, total, size]; grind

end Ell996
