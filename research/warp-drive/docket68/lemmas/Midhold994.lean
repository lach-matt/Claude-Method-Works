/- MIDHOLD-994, section 1: what holds for every way light may fade.
   g: what an area of plane with lines on it weighs, over the bare plane; s = b^2; t = s times the slope of g at s.
   A plane that answers its lines at least cost has g concave in s, so 1 = g 0 ≤ g - t, and the slope is at most 1/2.
   Across the lines the plane pulls with g - 2 t. -/
theorem across_at_least (g t s : Rat) (concave : 1 ≤ g - t) (slope : 2 * t ≤ s) : 2 - s ≤ 2 * (g - 2 * t) := by grind
theorem no_short_ripple (g t s : Rat) (concave : 1 ≤ g - t) (slope : 2 * t ≤ s) (weak : s < 2) : 0 < g - 2 * t := by
  grind
theorem plain_reaches_it (s : Rat) (h : s = 2) : (1 + s / 2) - 2 * (s / 2) = 0 := by grind
/- one shape's pull on the hole sums u - 2 (u - b u') N, N between 0 and 1: plain light's is the larger at both ends -/
theorem plain_pulls_hardest (g t s N : Rat) (concave : 1 ≤ g - t) (most : g ≤ 1 + s / 2)
    (end_ : N = 0 ∨ N = 1) : g - 2 * (g - 2 * t) * N ≤ (1 + s / 2) - 2 * ((1 + s / 2) - s) * N := by
  rcases end_ with h | h <;> subst h <;> grind
/- near planes, weak lines: the hold is k (P^2 - 2 z^2), z half the distance -/
theorem near_planes (P z h k : Rat) (hold : h = k * (P * P - 2 * (z * z))) (k0 : 0 < k) : 0 < h ↔ 2 * (z * z) < P * P := by
  subst hold
  constructor
  · intro q
    have := (Rat.mul_pos_iff_of_pos_left k0).mp q
    grind
  · intro q
    exact Rat.mul_pos k0 (by grind)
