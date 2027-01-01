/- Second reader of item 1016, both roads.  Lean core only.
   check_fourderives_1016.py --lean checks it, and that six false copies are refused. -/
namespace CheckFourDerives1016

/-- No line of light ends, so the three slopes of its field round any three ways add to nought.  Where no part of the field
    points across (both parts nought along our ways), our part can't change across: the field is alike at every depth. -/
theorem alike_across (dy_Fmn dm_Fny dn_Fym : Int) (no_end : dy_Fmn + dm_Fny + dn_Fym = 0)
    (h1 : dm_Fny = 0) (h2 : dn_Fym = 0) : dy_Fmn = 0 := by omega

/-- A filling in which light weighs m and a fading hold are two sides of one sum.  A, A1: the filling's lines and their
    slope at a depth; w: the slope of the fading's root.  chi is the fading's field. -/
def chi (A A1 w : Int) : Int := A1 - w * A
/-- the slope of chi, by the filling's law (A1' = (q2 + m2) A) and w' = m2 - w² -/
theorem slope_of_chi (A A1 w q2 m2 : Int) :
    (q2 + m2) * A - ((m2 - w * w) * A + w * A1) = q2 * A - w * chi A A1 w := by
  unfold chi; grind
/-- and the slope of that slope: chi obeys the fading's own law, at every fineness q2 -/
theorem twin_obeys_its_law (A A1 w q2 m2 : Int) :
    q2 * A1 - ((m2 - w * w) * chi A A1 w + w * (q2 * A - w * chi A A1 w))
      = (q2 + w * w - (m2 - w * w)) * chi A A1 w := by
  unfold chi; grind

/-- The roof on light's room, in whole steps: of T steps, none deeper than the hold's greatest lets it, the sum of squares
    of what is left is at least T³/3.  (squares T = 1² + ... + T².) -/
def squares : Nat → Nat
  | 0 => 0
  | n + 1 => squares n + (n + 1) * (n + 1)
theorem six_squares (T : Nat) : 6 * squares T = T * (T + 1) * (2 * T + 1) := by
  induction T with
  | zero => rfl
  | succ n ih => simp only [squares, Nat.mul_add, ih]; grind
theorem room_has_a_roof (T : Nat) : 3 * squares T ≥ T * T * T := by
  have h := six_squares T
  have e : T * (T + 1) * (2 * T + 1) = 2 * (T * T * T) + 3 * (T * T) + T := by grind
  rw [e] at h
  generalize T * T * T = a at *
  generalize T * T = b at *
  omega

/-- What four give of light is one quotient: bulk strength and room k times larger leave our strength as it is. -/
theorem quotient_only (a1 r1 k : Int) : a1 * (k * r1) = (k * a1) * r1 := by grind

/-- A sky with matter in it: size f = E - rho s, pace n = E + 2 rho s at a depth (plain matter thins as the cube of the
    size).  They part by three times rho s: nought only where there is no matter. -/
theorem matter_parts_pace_from_size (E rho s f n : Int) (hf : f = E - rho * s) (hn : n = E + 2 * (rho * s)) :
    n - f = 3 * (rho * s) := by
  subst hf; subst hn; generalize rho * s = m; omega

end CheckFourDerives1016
