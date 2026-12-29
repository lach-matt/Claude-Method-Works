/- Points36.lean -- item 983, N: the algebra behind POINTS36-983.md.  Lean 4 core only, no library.
   Run: lean Points36.lean   (points36_983.py --lean also runs the broken copies, which have to be refused) -/

/-- the bulk of eight as nine numbers: N and M (two rays, N.M = 1), our four (time first), three along the shell -/
def dotI (a b : List Int) : Int :=
  match a, b with
  | [a0, a1, a2, a3, a4, a5, a6, a7, a8], [b0, b1, b2, b3, b4, b5, b6, b7, b8] =>
      a0*b1 + a1*b0 - a2*b2 + a3*b3 + a4*b4 + a5*b5 + a6*b6 + a7*b7 + a8*b8
  | _, _ => 0

/-- the turn of two feet, on an arrow -/
def turnOf (a b v : List Int) : List Int := List.zipWith (fun x y => x * dotI b v - y * dotI a v) a b

/-- the wave's own arrow; twice the spot; twice the way in/out at it -/
def N : List Int := [1, 0, 0, 0, 0, 0, 0, 0, 0]
def spot : List Int := [-1, 2, 0, 0, 0, 0, 0, 0, 0]
def inout : List Int := [1, 2, 0, 0, 0, 0, 0, 0, 0]
def others : List (List Int) :=
  [[0,0,1,0,0,0,0,0,0], [0,0,0,1,0,0,0,0,0], [0,0,0,0,1,0,0,0,0], [0,0,0,0,0,1,0,0,0],
   [0,0,0,0,0,0,1,0,0], [0,0,0,0,0,0,0,1,0], [0,0,0,0,0,0,0,0,1]]
def nought : List Int := [0, 0, 0, 0, 0, 0, 0, 0, 0]

/-- the spot lies in the bulk, in/out stands on it, and their difference is the wave's arrow -/
theorem set_up : dotI spot spot = -4 ∧ dotI inout inout = 4 ∧ dotI inout spot = 0 ∧
    List.zipWith (· - ·) inout spot = N.map (2 * ·) := by decide

/-- every turn with a foot on in/out tips the wave: there are seven -/
theorem seven_tip : others.length = 7 ∧ ∀ e ∈ others, turnOf inout e N ≠ nought ∧ turnOf inout e spot = nought :=
    by decide

/-- no other turn does -/
theorem others_keep : ∀ e ∈ others, ∀ f ∈ others, turnOf e f N = nought ∧ turnOf e f spot = nought := by decide

/-- the count: a place, a lean along the shell, a turn round the way down; a lean along in/out, a turn of in/out; the
ten -/
theorem the_count : (1 + 3) + 12 + 3 + 4 + 3 = 26 ∧ 26 + 10 = 36 ∧ (1 + 3) + 3 + 10 = 17 ∧ 12 + 4 + 3 = 19 := by decide

/-- flat skies on one wave: how far in or over the sheets lie (a, a') isn't in their products -/
theorem height_not_in_products (a a' t1 t2 t3 s1 s2 s3 : Int) :
    dotI [a, 0, 0, 0, 0, 0, t1, t2, t3] [a', 0, 0, 0, 0, 0, s1, s2, s3] = t1*s1 + t2*s2 + t3*s3 := by
  simp [dotI]

/-- a lean along the shell keeps the height at every spot of the sky -/
theorem lean_level (k1 k2 y1 y2 a1 a2 x : Int) (level : k1*a1 + k2*a2 = 0) :
    k1*(y1 + a1*x) + k2*(y2 + a2*x) = k1*y1 + k2*y2 := by
  have h : k1*(y1 + a1*x) + k2*(y2 + a2*x) = k1*y1 + k2*y2 + (k1*a1 + k2*a2)*x := by grind
  rw [h, level]; simp

/-- a lean of the sheet is a mixed part of gravity: marks that run along the leaning sheet show just a, once each way -/
theorem lean_is_mixed (a x y : Int) : -(x*x) + (y + a*x)*(y + a*x) = (a*a - 1)*(x*x) + 2*a*(x*y) + y*y := by grind

/-- the ruler's way in a room is a half ring: its pace stands over the straight line between the two ends' -/
theorem half_ring (R c a b x : Int) :
    (b - a)*(R - (x - c)*(x - c)) = (b - x)*(R - (a - c)*(a - c)) + (x - a)*(R - (b - c)*(b - c)) +
        (b - a)*((x - a)*(b - x)) := by grind

/-- so it never comes higher on the wave than the higher end (Z^2 = 1/height, up to the bend) -/
theorem ruler_goes_low (R c a b x lo : Int) (hab : a < b) (hx : a ≤ x) (hy : x ≤ b)
    (ha : lo ≤ R - (a - c)*(a - c)) (hb : lo ≤ R - (b - c)*(b - c)) : lo ≤ R - (x - c)*(x - c) := by
  have h := half_ring R c a b x
  have h1 := Int.mul_le_mul_of_nonneg_left ha (show 0 ≤ b - x by omega)
  have h2 := Int.mul_le_mul_of_nonneg_left hb (show 0 ≤ x - a by omega)
  have h3 : 0 ≤ (b - a)*((x - a)*(b - x)) :=
    Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (by omega))
  have h4 : (b - x)*lo + (x - a)*lo = (b - a)*lo := by grind
  exact Int.le_of_mul_le_mul_left (a := b - a) (by omega) (by omega)

/-- light's straight way never dips under the lower end: a pace that is a sum of slopes bends one way -/
theorem light_goes_high (k s t : Nat) (p q : Int) :
    k * (s*p + t*q : Int).natAbs ≤ s * (k * p.natAbs) + t * (k * q.natAbs) := by
  have h := Int.natAbs_add_le (s*p) (t*q)
  rw [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_natCast] at h
  calc k * (s*p + t*q : Int).natAbs ≤ k * (s * p.natAbs + t * q.natAbs) := Nat.mul_le_mul_left k h
    _ = s * (k * p.natAbs) + t * (k * q.natAbs) := by grind

/-- along a crest no way is shortest: a small step aside of slope e, over a length 2 s, costs s e e and saves k s s e -/
theorem never_along_a_crest (k s e : Int) (hs : 0 < s) (he : 0 < e) (small : e < k*s) : 2*(s*e*e) < 2*(k*s*s*e) := by
  have h1 : 0 < s*e := Int.mul_pos hs he
  have h2 := Int.mul_lt_mul_of_pos_left small h1
  have h3 : s*e*(k*s) = k*s*s*e := by grind
  omega

/-- a wide README at another height: own size w r, own gravity w w G; told from here it weighs what ours does -/
theorem wide_is_ours (w G r E E' : Int) (hw : w ≠ 0) (hG : G ≠ 0) (h : E*G = r) (h' : E'*(w*w*G) = w*r) : E'*w = E := by
  have h1 : (w*G)*(E'*w) = (w*G)*E := by rw [← h] at h'; grind
  exact Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero hw hG) h1

/-- no two places are more than alike, and they are alike just when every wave swings at both by one ratio -/
theorem alike_at_most (a b c d : Int) : (a*c + b*d)*(a*c + b*d) + (a*d - b*c)*(a*d - b*c) = (a*a + b*b)*(c*c + d*d)
    := by grind

theorem alike_iff (a b c d : Int) (h : (a*c + b*d)*(a*c + b*d) = (a*a + b*b)*(c*c + d*d)) : a*d = b*c := by
  have h0 := alike_at_most a b c d
  have h1 : (a*d - b*c)*(a*d - b*c) = 0 := by omega
  have h2 : a*d - b*c = 0 := by rcases Int.mul_eq_zero.mp h1 with h | h <;> exact h
  omega

/-- signs of the two light marks: a quarter on (black, inside), a quarter back (white, inside), both ways to the other
side -/
def quarter_on : Int × Int := (-1, 1)
def quarter_back : Int × Int := (1, -1)
theorem black_and_white : (quarter_on.1*quarter_back.1, quarter_on.2*quarter_back.2) = (-1, -1)
    ∧ quarter_on ≠ quarter_back ∧
    (quarter_on.1*quarter_on.2 < 0) ∧ (quarter_back.1*quarter_back.2 < 0) := by decide
