/- CheckFelt912.lean: small algebra for the second reading of FELT-912.  Lean 4, core only. -/
namespace CheckFelt912

/-- 638's own shape is a sum.  One pull in a sum: the part down the depth is alike everywhere.
So unlike walls ask for a sheet that leans -/
theorem sum_shape (f g : Int → Int) (K : Int) (one : ∀ z w, f z + g w = K) : ∀ z z', f z = f z' := by
  intro z z'; have a := one z 0; have b := one z' 0; omega

/-- l differs only if the pull or the walls do -/
theorem something_differs (K K' a a' b b' : Int) (h : b * b + 3 * (a * a) = K) (h' : b' * b' + 3 * (a' * a') = K')
    (unlike : b * b ≠ b' * b') : K ≠ K' ∨ a * a ≠ a' * a' := by
  by_cases k : K = K'
  · right; intro e; apply unlike; omega
  · exact Or.inl k

/-- four rooms round the edge where a leaning sheet meets a wall: the pushes close, whatever the slopes -/
theorem edge_closes (x y z t : Int) : (x - y) + (y - z) + (z - t) + (t - x) = 0 := by omega

/-- one and the same wall, slope a before the edge and a' after: its push steps, so the edge carries the difference -/
theorem wall_steps (a a' : Int) (h : a ≠ a') : 2 * a' - 2 * a ≠ 0 := by omega

/-- our plane of n + 1 steps (push s each) against n steps with two sheets of push t: what is missing afterwards -/
theorem short_after (n s t : Int) : (n + 1) * s - (n * s + 2 * t) = s - 2 * t := by
  have e : (n + 1) * s = n * s + s := by grind
  omega

/-- a neutral plane has like pulls, but only up to the first sheet that has a charge -/
theorem alike_up_to_a_sheet (q e : Int) (h : e ≠ 0) (h2 : e ≠ -2 * q) : (q + e) * (q + e) ≠ q * q := by
  intro k
  have f : e * (e + 2 * q) = 0 := by grind
  rcases Int.mul_eq_zero.mp f with g | g
  · exact h g
  · omega

/-- a tie g(u) that is even gives our plane no charge -/
theorem even_is_neutral (g : Int → Int) (even : ∀ u, g (-u) = g u) (u : Int) : g u - g (-u) = 0 := by
  rw [even]; omega
end CheckFelt912
