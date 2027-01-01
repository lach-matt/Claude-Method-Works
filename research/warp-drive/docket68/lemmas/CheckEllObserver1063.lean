/-! CheckEllObserver.lean (second reader, item 1063).  Lean 4 core only.  Amounts are whole numbers of a tiny step.
  place_sets_reach      : in one bulk (strength g5) two places of one own gravity have one reach, unlike gravity unlike reach
  not_one_for_all       : so l, meant as 942 means it, is not one number for all observers beside a named thing
  own_reach_is_one      : and told in own reach it is 1 for everybody
  across_reads_alike_iff: who goes across at 3/5 of light's pace reads the same bend just if it is alike both ways there
  trace_for_who_crosses : the sum over time and the way across is one for that mover, too
  three_tellings        : our Planck length in atoms known: l in atoms is one just if the grain in atoms is one
  shorter_mends         : a hole far narrower than the shorter of reach and bend is so beside both; beside the reach alone it needn't be
-/
namespace CheckEllObserver

theorem place_sets_reach (g5 g g' r r' : Nat) (h5 : 0 < g5) (a : g * r = g5) (b : g' * r' = g5) : g = g' ↔ r = r' := by
  constructor
  · intro e; subst e
    have hg : 0 < g := Nat.pos_of_ne_zero (fun z => by subst z; simp at a; omega)
    exact Nat.eq_of_mul_eq_mul_left hg (a.trans b.symm)
  · intro e; subst e
    have hr : 0 < r := Nat.pos_of_ne_zero (fun z => by subst z; simp at a; omega)
    exact Nat.eq_of_mul_eq_mul_right hr (a.trans b.symm)

/-- reach over the same atom as a cross product: n = reach / atom told as reach = n * atom -/
theorem not_one_for_all : ¬ ∀ g5 g g' r r' atom n n' : Nat, 0 < atom → g * r = g5 → g' * r' = g5 → r = n * atom → r' = n' * atom → n = n' := by
  intro h
  exact absurd (h 12 2 1 6 12 1 6 12 (by decide) rfl rfl rfl rfl) (by decide)

theorem own_reach_is_one (r n : Nat) (h : 0 < r) (a : r = n * r) : n = 1 :=
  (Nat.eq_of_mul_eq_mul_right h ((Nat.one_mul r).trans a)).symm

/-- 16 times the bend read by who crosses (steps 5, 3 over 4): 25 par - 9 per -/
theorem across_reads_alike_iff (par per : Int) : 25 * par - 9 * per = 16 * par ↔ par = per := by omega

theorem trace_for_who_crosses (p q : Int) : -(25 * p + 9 * q) + (9 * p + 25 * q) = 16 * (-p + q) := by omega

theorem cube_one (a b : Nat) (h : a ^ 3 = b ^ 3) : a = b := by
  rcases Nat.lt_trichotomy a b with l | e | l
  · exact absurd h (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by decide)))
  · exact e
  · exact absurd h.symm (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by decide)))

/-- grain^3 = l * lP^2, all told in our atoms; p2 = lP^2 is known -/
theorem three_tellings (l l' g g' p2 : Nat) (hp : 0 < p2) (a : g ^ 3 = l * p2) (b : g' ^ 3 = l' * p2) : g = g' ↔ l = l' := by
  constructor
  · intro e; subst e; exact Nat.eq_of_mul_eq_mul_right hp (a.symm.trans b)
  · intro e; subst e; exact cube_one g g' (a.trans b.symm)

/-- far narrower: k times the width is still under it -/
theorem shorter_mends (k w reach bend : Nat) : (k * w < min reach bend ↔ k * w < reach ∧ k * w < bend) ∧
    (∃ w reach bend : Nat, 100 * w < reach ∧ ¬ 100 * w < bend) := by
  constructor
  · omega
  · exact ⟨1000, 130000000, 1, by decide, by decide⟩

end CheckEllObserver
#print axioms CheckEllObserver.place_sets_reach
#print axioms CheckEllObserver.three_tellings
#print axioms CheckEllObserver.shorter_mends
