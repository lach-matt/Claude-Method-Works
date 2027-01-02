/- Item 1067: a long hole with two ends. Core Lean only. Whole numbers; an amount is counted in some small unit.
   P: a half's push outward. T: how hard the long hole draws. t: how long it lasts. -/
namespace LongHole1067

/-- a half that got no push from elsewhere runs towards the other half when the neck goes -/
theorem loose_halves_run_together (T t : Int) (hT : 0 < T) (ht : 0 < t) : 0 - T * t < 0 := by
  have := Int.mul_pos hT ht; omega

/-- to go apart for good a half has to have been given more than the long hole took -/
theorem apart_asks_a_push (P T t : Int) (h : 0 < P - T * t) : T * t < P := by omega

/-- nothing from outside: what one half gains the other loses, so they can't both run off -/
theorem not_both_apart (p q : Int) (h : p + q = 0) (hp : p < 0) : 0 < q := by omega

/-- lines: as many run into the neck as out of it, so the neck has none of its own, and the ends have the same with
    the sign turned -/
theorem neck_none_ends_opposite (l k r into out : Int) (hk : k = into - out) (h : into = out) (w : l + k + r = 0) :
    k = 0 ∧ l = -r := by omega

/-- two skies: each plane has one end only, and no line leaves a plane, so no end keeps any -/
theorem one_end_a_plane_keeps_none (ours ns : Int) (h1 : ours = 0) (h2 : ns = 0) : ours = 0 ∧ ns = 0 := ⟨h1, h2⟩

/-- stirred whole: two ends of u bits with m = n - 2u between them share pairs only if they hold over half -/
theorem ends_tied_iff (u n : Int) : 0 < (2 * u) - (n - 2 * u) ↔ n < 4 * u := by omega

/-- the fastest that two halves get tied, squared, is 27/256: for p/q the inside's place over the edge -/
theorem tie_pace (p q : Int) : 27 * q^4 - 256 * (p^3 * (q - p)) = (3*q - 4*p)^2 * (3*q^2 + 8*(p*q) + 16*p^2) := by grind

theorem tie_pace_reached : 256 * ((3:Int)^3 * (4 - 3)) = 27 * 4^4 := by decide

/-- a pull can't draw a still thread out of a round hole unless 8 F >= r: the thread has a = 4 F, and room asks
    a r <= 2 F r + a a  (all over two pi) -/
theorem draw_asks (F r : Int) (hF : 0 < F) (h : 4*F*r ≤ 2*F*r + (4*F)*(4*F)) : r ≤ 8 * F := by
  have h1 : F * (2 * r) ≤ F * (16 * F) := by grind
  have := Int.le_of_mul_le_mul_left h1 hF; omega

/-- what is sure: the middle can't know of its ends before light from there comes. If an endless one parts at t at a
    place s from the middle, one whose ends are farther than t + s parts there, too -/
theorem sure_if_long (L t s : Int) (h : 2 * (t + s) < L) : 2 * t < L - 2 * s := by omega

end LongHole1067
