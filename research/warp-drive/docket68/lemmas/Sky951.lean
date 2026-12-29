/-
Sky951.lean: the algebra of SKY-951 (items 951 and 954).  Lean 4, core only.  Whole numbers stand for amounts told in a
fine enough unit.  Dotted amounts (dr) are changes a moment.
-/
namespace Sky951

/-- (1) THE SHEET ADDS NO NEW THING.  K2: our plane's bend outward, summed and squared; S: its parts squared and summed;
s2: how unlike it is in different ways, squared; R: our sky's own bend; u = 1/l².  Gauss's rule with his law across the
plane, and what "unlike" means: then K2 is a number, our sky's bend, and the unlikeness.  Nothing else. -/
theorem sheet_adds_only (K2 S R u s2 : Int) (gauss : K2 - S = R + 12 * u) (parts : 4 * S = K2 + 4 * s2) :
    3 * K2 = 48 * u + 4 * R + 4 * s2 := by omega

/-- (2) in bare room the bend outward is alike in all ways: two numbers are left -/
theorem bare_sheet (K2 S R u : Int) (gauss : K2 - S = R + 12 * u) (parts : 4 * S = K2) :
    3 * K2 = 48 * u + 4 * R := by omega

/-- (3) BEND TWICE IS SILENT where dark energy alone bends the sky: each part of the bend L, its sum 4 L, no slopes.
Twice what (bend)² adds there: nought. -/
theorem bend_twice_silent (R L : Int) (sum : R = 4 * L) : 2 * (2 * R * L) - R * R = 0 := by subst sum; grind

/-- (4) ANY AMOUNT FITS.  A sky obeys his law with a trembling that weighs A whatever A is: push = -weight keeps energy
by itself.  So the law can't tell how much. -/
theorem any_amount_fits (A H : Int) : 0 = -(3 * H * (A + -A)) := by grind

/-- and it can't fade: a push of minus the weight means no change at all -/
theorem it_cannot_fade (w p H dw : Int) (kept : dw = -(3 * H * (w + p))) (law : p = -w) : dw = 0 := by
  subst law; grind

/-- (5) ONE DEPTH: the bulk's weight on our sky has no trace (w = 3 p), so with r = weight x size⁴ and its change
r' = dw + 4 H w (a part of size⁴): nought.  The fourth power, whatever lies below and however it moves. -/
theorem fourth_power (w p H dw : Int) (no_trace : w = 3 * p) (kept : dw = -(3 * H * (w + p))) :
    dw + 4 * (H * w) = 0 := by subst no_trace; subst kept; grind

/-- (6) EIGHT: one term more, X, the hidden ways' tides among themselves -/
theorem one_term_more (w p H dw X : Int) (trace : w - 3 * p = X) (kept : dw = -(3 * H * (w + p))) :
    dw + 4 * (H * w) = H * X := by
  have e : w = X + 3 * p := by omega
  subst e; subst kept; grind

/-- (7) and X is just that: each hidden way's tide has no sum, t i over our ways + the other hidden ways = 0 -/
theorem trace_is_hidden (t1 t2 t3 t4 c12 c13 c14 c23 c24 c34 : Int) (a : t1 + c12 + c13 + c14 = 0)
    (b : t2 + c12 + c23 + c24 = 0) (c : t3 + c13 + c23 + c34 = 0) (d : t4 + c14 + c24 + c34 = 0) :
    t1 + t2 + t3 + t4 = -(2 * (c12 + c13 + c14 + c23 + c24 + c34)) := by omega

/-- (8) ONLY WHAT PRESSES ON OUR PLANE COUNTS.  lP: reach x press.  Thinning as size^(-n): the press is told. -/
theorem press_tells (n w H dw lP : Int) (grows : 0 < H) (law : dw + 4 * (H * w) = -(2 * (H * lP)))
    (thins : dw = -(n * (H * w))) : (4 - n) * w = -(2 * lP) := by
  have e : H * ((4 - n) * w) = H * (-(2 * lP)) := by subst thins; grind
  exact Int.eq_of_mul_eq_mul_left (by omega) e

/-- untouched: heat, and nothing but heat -/
theorem untouched_is_heat (n w : Int) (weighs : 0 < w) (no_press : (4 - n) * w = -(2 * 0)) : n = 4 := by
  have h : (4 - n) * w = 0 := by omega
  rcases Int.mul_eq_zero.mp h with h | h <;> omega

/-- to weigh as matter does (n = 3) it has to be held by something that pulls on our plane -/
theorem matter_needs_a_pull (w lP : Int) (weighs : 0 < w) (m : (4 - 3) * w = -(2 * lP)) : lP < 0 := by omega

/-- (9) WHAT WE SHED ISN'T LOST: our plane loses 2 q, the bulk's weight on our sky gains it, but for press and what is
over (o = 2 q x weight/push, h = 2 H l P) -/
theorem shed_goes_on (dm dd q o h : Int) (ours : dm = -(2 * q)) (theirs : dd = 2 * q + o - h) : dm + dd = o - h := by
  omega

/-- (10) HEAT'S LAWS.  T, S: warmth and disorder told by our clock and metre; A = size.  T A and S A³ stay (one warmth by
the bulk's clock; nothing makes disorder): so weight + push, their product, goes as the fourth power. -/
theorem heat_gives_the_fourth (T S A t s : Int) (law0 : T * A = t) (law2 : S * (A * A * A) = s) :
    (T * S) * (A * A * A * A) = t * s := by subst law0; subst law2; grind

/-- and law 1 then parts it: weight = 3 k + c, push = k - c, k from (10): heat, and a dark energy -/
theorem heat_and_a_constant (w p k c : Int) (sum : w + p = 4 * k) (law1 : w = 3 * k + c) : p = k - c := by omega

end Sky951
