/-
Pair904.lean: two bodies that hang on one another by a pull like 1/r can't be two things apart (item 904).
Lean 4.33, core only.  Places are whole numbers here, two equal bodies: the sum s = x + y, the gap r = x - y.
A state that is split is f(x) g(y); a bound pair is C(s) B(r).  With logarithms: C(x+y) + B(x-y) = F(x) + G(y).
-/
namespace Pair904

/-- split means: the second step of B at any gap is the second step of C at any sum of the same evenness -/
theorem steps (C B F G : Int → Int) (h : ∀ x y, C (x + y) + B (x - y) = F x + G y) (x y : Int) :
    C (x + y + 1 + 1) - 2 * C (x + y + 1) + C (x + y) = B (x - y + 1) - 2 * B (x - y) + B (x - y - 1) := by
  have a := h x y
  have b := h (x + 1) (y + 1)
  have c := h (x + 1) y
  have d := h x (y + 1)
  have e1 : x + 1 + (y + 1) = x + y + 1 + 1 := by omega
  have e2 : x + 1 - (y + 1) = x - y := by omega
  have e3 : x + 1 + y = x + y + 1 := by omega
  have e4 : x + 1 - y = x - y + 1 := by omega
  have e5 : x + (y + 1) = x + y + 1 := by omega
  have e6 : x - (y + 1) = x - y - 1 := by omega
  rw [e1, e2] at b
  rw [e3, e4] at c
  rw [e5, e6] at d
  omega

/-- so B's second step is one and the same at all even gaps: only a spring's state (a square) can split -/
theorem only_springs (C B F G : Int → Int) (h : ∀ x y, C (x + y) + B (x - y) = F x + G y) (n : Int) :
    B (2 * n + 1) - 2 * B (2 * n) + B (2 * n - 1) = B 1 - 2 * B 0 + B (-1) := by
  have p := steps C B F G h n (-n)
  have q := steps C B F G h 0 0
  have e1 : n + -n = 0 := by omega
  have e2 : n - -n = 2 * n := by omega
  rw [e1, e2] at p
  simp at p q
  omega

/-- the lowest state of a pull like 1/r is e^(-k|r|): it never splits, whatever state the pair's middle is in -/
theorem never_split (k : Int) (hk : k ≠ 0) (C F G : Int → Int) :
    ¬ ∀ x y, C (x + y) + -(k * ((x - y).natAbs : Int)) = F x + G y := by
  intro h
  have t := only_springs C (fun r => -(k * (r.natAbs : Int))) F G h 1
  simp at t
  omega

end Pair904
#print axioms Pair904.steps
#print axioms Pair904.only_springs
#print axioms Pair904.never_split
