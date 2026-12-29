/-  Seen945: our weight on theirs (item 945).  Lean 4 core only, no axioms added.
    Premise, whose: one gravity, the bulk's (M, 785), so every universe reads one and the same list of weights, each in
    its own unit (its own weight = 1).  Numbers are rational; s stands for the root of R, their gravity over ours. -/
namespace Seen945

/-! ### 1. one list of weights, read in each one's own unit -/

/-- what universe j weighs, as i reads it: w j over w i -/
def reads (w : Nat → Rat) (i j : Nat) : Rat := w j / w i

/-- **theirs reads x here, ours reads 1/x there** -/
theorem turned_over (w : Nat → Rat) (i j : Nat) (hi : w i ≠ 0) (hj : w j ≠ 0) : reads w i j * reads w j i = 1 := by
  unfold reads; grind

/-- with a third, or many: every road through the list agrees -/
theorem by_way_of (w : Nat → Rat) (i j k : Nat) (hj : w j ≠ 0) :
    reads w i j * reads w j k = reads w i k := by
  unfold reads; grind

/-- it holds at every moment while all the weights change, each in its own way -/
theorem while_they_grow (w : Nat → Nat → Rat) (h : ∀ t i, w t i ≠ 0) (i j : Nat) :
    ∀ t, reads (w t) i j * reads (w t) j i = 1 := fun t => turned_over (w t) i j (h t i) (h t j)

/-- the limit on extra warmth, 0.107 of 7.45 kinds: ours is over 69 times any one that shares our gravity -/
theorem seventy (ours theirs : Rat) (h : theirs ≤ (107/7450) * ours) (hp : 0 < theirs) : 69 * theirs < ours := by
  grind

/-! ### 2. what breaks it: a second wave of gravity.  a, b: how high wave 1 stands on our plane and on theirs; c, d: wave
2.  Pull of ours on ours a²+c², of theirs on theirs b²+d², across ab+cd, both ways the same. -/

/-- what is lacking to "one over the other" is a square -/
theorem lack (a b c d : Rat) :
    (a*a + c*c) * (b*b + d*d) - (a*b + c*d) * (a*b + c*d) = (a*d - b*c) * (a*d - b*c) := by grind

theorem sq_nonneg' (x : Rat) : 0 ≤ x * x := by
  rcases Rat.le_total (a := 0) (b := x) with h | h
  · exact Rat.mul_nonneg h h
  · have := Rat.mul_nonneg (a := -x) (b := -x) (by grind) (by grind); grind

/-- **with more than one wave the two readings multiply to one or less, never more** -/
theorem never_more (a b c d : Rat) : (a*b + c*d) * (a*b + c*d) ≤ (a*a + c*c) * (b*b + d*d) := by
  have h := lack a b c d; have k := sq_nonneg' (a*d - b*c); grind

/-- and to just one only if the second wave stands as the first does: then it is one gravity again -/
theorem only_if_one (a b c d : Rat) (h : (a*a + c*c) * (b*b + d*d) = (a*b + c*d) * (a*b + c*d)) : a*d = b*c := by
  have k := lack a b c d
  have z : (a*d - b*c) * (a*d - b*c) = 0 := by grind
  rcases Rat.mul_eq_zero.mp z with e | e <;> grind

/-- two gravities, each kept to its plane: nothing is read of the other -/
theorem each_its_own (a d : Rat) : (a*0 + 0*d) = 0 := by grind

/-! ### 3. one amount, two readings (M, 786 and 787) -/

/-- **strength × reading² is one number; so counted in each one's own Planck energy the amount is the same** -/
theorem two_readings (s G E Eₙ Gₙ : Rat) (hE : Eₙ * s = E) (hG : Gₙ = s * s * G) : Gₙ * (Eₙ * Eₙ) = G * (E * E) := by
  grind

/-- a length over the own Planck length is the same number too -/
theorem lengths (s L l Lₙ lₙ : Rat) (h : Lₙ = s * L) (k : lₙ = s * l) : Lₙ * l = L * lₙ := by grind

/-- and the part an amount has in the whole: E over all, here and there -/
theorem same_part (s E all Eₙ allₙ : Rat) (h : Eₙ * s = E) (k : allₙ * s = all) : Eₙ * all = E * allₙ := by
  grind

/-- what it counts for beside their atoms does change: 1/s times as much, if an atom there weighs what it does here -/
theorem counts_for (s E m Eₙ : Rat) (h : Eₙ * s = E) (hs : s ≠ 0) : Eₙ / m = (1 / s) * (E / m) := by grind

/-- E over the warmth of the sky it falls into: their clocks drop out -/
theorem heat_part (s w E T Eₙ Tₙ : Rat) (h : Eₙ * s = E) (k : Tₙ * s = w * T) (hs : s ≠ 0) (hw : w ≠ 0) (hT : T ≠ 0) :
    (Eₙ / Tₙ) * w = E / T := by grind

/-- the books: E leaves ours and joins theirs; the whole stays, in our unit and in theirs, at one stroke -/
theorem books (ours theirs E s : Rat) :
    (ours - E) + (theirs + E) = ours + theirs ∧ (ours - E) / s + (theirs + E) / s = (ours + theirs) / s := by
  constructor <;> grind

/-! ### 4. ripples.  Both skies fall in one pull.  x, v: how far a ripple has grown and how fast; k: the drag of
growth. -/

structure Rip where
  x : Rat
  v : Rat

def next (k pull : Rat) (r : Rip) : Rip := ⟨r.x + r.v, k * r.v + pull⟩

def run (k pull : Nat → Rat) (r : Rip) : Nat → Rip
  | 0 => r
  | n + 1 => next (k n) (pull n) (run k pull r n)

/-- **where theirs differ from ours no pull ever feeds the difference**, whatever the weights -/
theorem unfed (k p : Nat → Rat) (a b : Rip) (h : a.v = b.v) :
    ∀ n, (run k p a n).v = (run k p b n).v ∧ (run k p a n).x - (run k p b n).x = a.x - b.x := by
  intro n
  induction n with
  | zero => exact ⟨h, rfl⟩
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    constructor
    · show k n * (run k p a n).v + p n = k n * (run k p b n).v + p n; rw [h1]
    · show (run k p a n).x + (run k p a n).v - ((run k p b n).x + (run k p b n).v) = a.x - b.x; rw [h1]; grind

/-! ### 5. at most one can be the warm one, and at most one the full one -/
theorem one_heavy (a b rest : Rat) (h : 0 ≤ rest) (ha : b + rest < a) (hb : a + rest < b) : False := by grind

end Seen945
