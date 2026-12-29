-- Item 971, second reader DE: the algebra under the check (Lean 4, core only)

/-- what goes through a sphere round a place is all that can change the weight read on it -/
def after (before inn out : Int) : Int := before + inn - out

/-- if E is out in the end and nothing below nought stays, then E lay inside before, or came in through the sphere -/
theorem lay_or_came (E before inn left : Int) (books : after before inn E = left) (plain : 0 ≤ left) :
    E ≤ before + inn := by
  unfold after at books; omega

/-- without "plain" nobody need have laid anything there: a debt of E stays behind -/
theorem or_a_debt (E : Int) : after 0 0 E = -E := by
  unfold after; omega

/-- the end of a hole by steps of any size, with things falling in on the way -/
def given (w inn : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => given w inn n + (w n + inn n - w (n + 1))
def fell (inn : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => fell inn n + inn n

theorem any_ending_fed (w inn : Nat → Int) (n : Nat) : given w inn n = w 0 + fell inn n - w n := by
  induction n with
  | zero => simp [given, fell]
  | succ k ih => simp only [given, fell, ih]; omega

/-- one hole on two planes: what comes out on both sides together is what went in; both can't have it all -/
theorem one_hole (E ours theirs : Int) (pos : 0 < E) (books : ours + theirs = E) : ¬ (ours = E ∧ theirs = E) := by omega

/-- the three paces of gravity's fronts by a hole, c_T = 3 - 2A twice, c_V = A twice, c_S = 2A - 1: all one only if A = 1 -/
theorem one_cone (A : Int) : (3 - 2 * A = 1 ∧ 2 * A - 1 = 1) ↔ A = 1 := by omega
theorem shifts_cancel (A : Int) : 2 * ((3 - 2 * A) - 1) + 2 * (A - 1) + ((2 * A - 1) - 1) = 0 := by omega

/-- with the next term a ≥ 0 no hole's size-number r*r + 2a falls under 2a, however small it is -/
theorem least_weight (r a : Int) : 2 * a ≤ r * r + 2 * a := by
  have h : 0 ≤ r * r := by
    rcases Int.le_total 0 r with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega
