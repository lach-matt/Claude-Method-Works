/- CHECK-WEIGHT-910, the algebra (Lean 4, core only; all whole numbers, so every ratio of them too).
   A spot near the face: (T, X), X > 0 ours, X < 0 beyond; the hole's clock pushes it by (X, T).
   A place round the hole: (a, b, c, d), d the depth.  -/
/-- light's own product stays under the clock's push (first order): 2 T dT = 2 X dX -/
theorem product_kept (T X : Int) : X * T - T * X = 0 := by grind
/-- a whole push (c, s), c^2 - s^2 = 1, keeps X^2 - T^2: a law that hangs on it alone is left as it is -/
theorem push_keeps (T X c s : Int) (h : c * c - s * s = 1) :
    (c * X + s * T) * (c * X + s * T) - (s * X + c * T) * (s * X + c * T) = X * X - T * T := by grind
/-- opposite points one, TIME KEPT: (T, X) -> (T, -X).  The clock comes out turned round: no move of the sewn whole -/
def J (p : Int × Int) : Int × Int := (p.1, -p.2)
def clock (p : Int × Int) : Int × Int := (p.2, p.1)
theorem time_kept_turns_clock (p : Int × Int) : J (clock p) = (-(clock (J p)).1, -(clock (J p)).2) := by
  simp [J, clock]
/-- opposite points one, TIME TURNED: (T, X) -> (-T, -X).  The clock stays the clock -/
def Jt (p : Int × Int) : Int × Int := (-p.1, -p.2)
theorem time_turned_keeps_clock (p : Int × Int) : Jt (clock p) = clock (Jt p) := by simp [Jt, clock]
/-- half a turn (a, d) -> (-a, -d) takes our plane d = g onto n's d = -g; what our sky shows is a mirror: one way over,
    and the lines' count over a ball, a triple product, changes its sign -/
theorem half_turn (a b c g : Int) : ((-a, b, c, -g) : Int × Int × Int × Int).2.2.2 = -g := rfl
def tri (x y z u v w p q r : Int) : Int := x * (v * r - w * q) - y * (u * r - w * p) + z * (u * q - v * p)
theorem mirror_turns_count (x y z u v w p q r : Int) : tri (-x) y z (-u) v w (-p) q r = -tri x y z u v w p q r := by
  unfold tri; grind
/-- a turn of our sky (a -> b, b -> -a) leaves the middle d = 0 between the planes where it is: the cut keeps turns -/
theorem turn_keeps_cut (a b c d : Int) (h : d = 0) : ((b, -a, c, d) : Int × Int × Int × Int).2.2.2 = 0 := h
#print axioms push_keeps
#print axioms time_kept_turns_clock
#print axioms mirror_turns_count
