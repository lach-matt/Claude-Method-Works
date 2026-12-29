/- Ends991.lean (item 991).  Lean 4, core only: three steps of the proof that use nothing on whether a way ends. -/
namespace Ends991

/-- Two parts of m each in a whole of T, with m over half of T, share something: so a ball with over half the room
meets its
    own image under every move that keeps the room, and no move carries it off. -/
theorem large_parts_meet (T m both : Nat) (big : T < 2 * m) (fit : m + m ≤ T + both) : 0 < both := by omega

/-- A step in size makes k rooms of one (k = p/q); a room v that is neither nought nor endless allows only k = 1. -/
theorem no_step_in_size (v p q : Nat) (hv : 0 < v) (h : p * v = q * v) : p = q := Nat.eq_of_mul_eq_mul_right hv h

/-- What rises by c > 0 at each turn never comes back to where it was, or lower: so a move that comes back near its start
    again and again can't go up the slope of a function, and no tip of our four is left. -/
theorem rises_never_returns (f : Nat → Int) (c : Int) (hc : 0 < c) (up : ∀ n, f (n + 1) = f n + c) (n : Nat) :
    f 0 < f (n + 1) := by
  induction n with
  | zero => have := up 0; omega
  | succ n ih => have := up (n + 1); omega

end Ends991
