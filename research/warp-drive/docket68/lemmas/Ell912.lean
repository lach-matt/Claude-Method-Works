/-
Ell912.lean: one verdict for gravity and for ℓ (item 912).  Lean 4, core only.
R: whatever can be asked, numbers that add and multiply, the order of a product counting.  "Plain": it stands in any
order with
everything, so nothing hinders it from being settled.  "Quantum": some order counts.  D: change in time, a law
without jitter.
-/
open Lean.Grind
namespace Ell912
universe u
variable {R : Type u} [Ring R]

def br (x y : R) : R := x * y - y * x
def Plain (x : R) : Prop := ∀ y : R, x * y = y * x

/-- numbers read off the shape: made from the shape's own numbers S by sums, differences, products, and one over -/
inductive Read (S : R → Prop) : R → Prop
  | of {x} : S x → Read S x
  | one : Read S 1
  | sub {x y} : Read S x → Read S y → Read S (x - y)
  | mul {x y} : Read S x → Read S y → Read S (x * y)
  | over {x y} : Read S x → x * y = 1 → y * x = 1 → Read S y

/-- (A) ℓ READ OFF THE SHAPE.  If all the shape's numbers are plain, all that is read off it is plain ... -/
theorem plain_shape_plain_ell (S : R → Prop) (h : ∀ x, S x → Plain x) {l : R} (r : Read S l) : Plain l := by
  induction r with
  | of hx => exact h _ hx
  | one => intro y; grind
  | sub _ _ a b =>
    rename_i x z _ _
    intro y; have h1 := a y; have h2 := b y
    calc (x - z) * y = x * y - z * y := by grind
      _ = y * x - y * z := by rw [h1, h2]
      _ = y * (x - z) := by grind
  | mul _ _ a b =>
    rename_i x z _ _
    intro y; have h1 := a y; have h2 := b y
    calc x * z * y = x * (z * y) := by grind
      _ = x * (y * z) := by rw [h2]
      _ = (x * y) * z := by grind
      _ = (y * x) * z := by rw [h1]
      _ = y * (x * z) := by grind
  | over _ e1 e2 a =>
    rename_i x y _
    intro z; have h1 := a z
    calc y * z = y * z * (x * y) := by rw [e1]; grind
      _ = y * (z * x) * y := by grind
      _ = y * (x * z) * y := by rw [h1]
      _ = (y * x) * z * y := by grind
      _ = z * y := by rw [e2]; grind

/-- ... so if ℓ is quantum, gravity is: some number of the shape isn't plain. -/
theorem ell_quantum_gravity_quantum (S : R → Prop) {l : R} (r : Read S l) (q : ¬ Plain l) : ¬ ∀ x, S x → Plain x :=
  fun h => q (plain_shape_plain_ell S h r)

/-- what can be asked, done to a state: a state is a member of V -/
structure Acts {V : Type u} [AddCommGroup V] (act : R → V → V) : Prop where
  mul : ∀ x y v, act (x * y) v = act x (act y v)
  sub : ∀ x y v, act (x - y) v = act x v - act y v
/-- asked of this state, x has one sure answer: it does what a plain number a does -/
def Settled {V : Type u} (act : R → V → V) (x : R) (v : V) : Prop := ∃ a, Plain a ∧ act x v = act a v

/-- (A') GRAVITY QUANTUM, SO ℓ IS OPEN.  l: a reading of ℓ, p: a push of the shape, g = [l, p]: the quantum times the
reading's slope.
Were both settled in one state, g would leave nothing of that state; with a slope that can be undone, there is no
such state. -/
theorem never_both_read {V : Type u} [AddCommGroup V] {act : R → V → V} (A : Acts act) (l p g t : R) (v : V)
    (place : Settled act l v) (push : Settled act p v) (pair : br l p = g) (undo : t * g = 1) (one : act 1 v = v)
    (nil : act t 0 = 0) : v = 0 := by
  obtain ⟨a, pa, ha⟩ := place
  obtain ⟨b, pb, hb⟩ := push
  have h1 : act (l * p) v = act (b * a) v := by
    rw [A.mul, hb, ← A.mul, ← pb l, A.mul, ha, ← A.mul]
  have h2 : act (p * l) v = act (b * a) v := by
    rw [A.mul, ha, ← A.mul, ← pa p, A.mul, hb, ← A.mul, pa b]
  have h3 : act g v = 0 := by
    rw [← pair]; unfold br; rw [A.sub, h1, h2, AddCommGroup.sub_self]
  rw [← one, ← undo, A.mul, h3, nil]

/-- (B) AT ONE SPOT WITH NOTHING BUT GRAVITY IN IT the tie is  c * v = k :  c the bulk's constant, v the size there,
k minus gravity's own part, w = 1/v.
Plain gravity makes the constant plain, whatever the constant is. -/
theorem bare_spot (c v w k : R) (tie : c * v = k) (one : v * w = 1) (pw : Plain w) (pk : Plain k) : Plain c := by
  have e : c = k * w := by
    calc c = c * (v * w) := by rw [one]; grind
      _ = (c * v) * w := by grind
      _ = k * w := by rw [tie]
  intro y; have h1 := pw y; have h2 := pk y
  calc c * y = k * (w * y) := by rw [e]; grind
    _ = k * (y * w) := by rw [h1]
    _ = (k * y) * w := by grind
    _ = (y * k) * w := by rw [h2]
    _ = y * c := by rw [e]; grind

structure Law (D : R → R) : Prop where
  sub : ∀ x y, D (x - y) = D x - D y
  mul : ∀ x y, D (x * y) = D x * y + x * D y

theorem law_br {D : R → R} (l : Law D) (x y : R) : D (br x y) = br (D x) y + br x (D y) := by
  unfold br; rw [l.sub, l.mul, l.mul]; grind
theorem law_zero {D : R → R} (l : Law D) : D 0 = 0 := by
  have h := l.sub 0 0
  have e : (0 : R) - 0 = 0 := by grind
  rw [e] at h; grind

/-- (C) THE CONSTANT AS AN AMOUNT WITH A PUSH OF ITS OWN.  One energy, c * v + gravity's own.  v: the size of the
shape at a spot;
s: its slope; p: the shape's push there; c: the constant; T: its partner, which gathers size (D T = v).  c pulls the
shape by
c * s, f is all of gravity's own.  hg, hc: the two quanta, [v, p] = hg s and [T, c] = hc.  Shape and partner stay two
things.
THEN the two quanta are one, wherever the size has a slope: and it has one in every shape, at every spot. -/
theorem volume_tie {D : R → R} (l : Law D) (p v s c T f hg hc : R)
    (two : br p T = 0) (actP : D p = -(c * s + f)) (actT : D T = v)
    (sT : br s T = 0) (fT : br f T = 0) (qg : br v p = hg * s) (qc : br T c = hc) :
    hc * s = hg * s := by
  have h := law_br l p T
  rw [two, law_zero l, actP, actT] at h
  have e : br (-(c * s + f)) T + br p v = br T c * s - c * br s T - br f T - br v p := by unfold br; grind
  rw [e, sT, fT, qc, qg] at h
  clear e sT fT qg qc actP actT two
  grind

/-- so with a slope that can be undone (t = 1/s) the two quanta are the same number: both nought or neither. -/
theorem one_verdict {D : R → R} (l : Law D) (p v s c T f hg hc t : R)
    (two : br p T = 0) (actP : D p = -(c * s + f)) (actT : D T = v)
    (sT : br s T = 0) (fT : br f T = 0) (qg : br v p = hg * s) (qc : br T c = hc) (st : s * t = 1) : hc = hg := by
  have h := volume_tie l p v s c T f hg hc two actP actT sT fT qg qc
  calc hc = hc * (s * t) := by rw [st]; grind
    _ = (hc * s) * t := by grind
    _ = (hg * s) * t := by rw [h]
    _ = hg * (s * t) := by grind
    _ = hg := by rw [st]; grind

/-- (D) A BARE NUMBER: nothing pushes it, nothing gathers.  Then no order is broken by it, whatever gravity's quantum
hg is. -/
theorem bare_number {D : R → R} (l : Law D) (c : R) (pc : Plain c) (dc : D c = 0) (x : R) :
    br c x = 0 ∧ D (c * x) = c * D x := by
  refine ⟨by have := pc x; unfold br; grind, ?_⟩
  rw [l.mul, dc]; grind

/-- (E) ONE KIND OF LINE, CROSSING SHEETS: the filling is f0 + a on the one side of a sheet and f0 - a on the other. 
Its weight, the
square, is alike in the corners of two crossing sheets only if two of the three numbers' products are nought. -/
theorem one_line_one_sheet (f a b : Int) (h1 : (f + a + b) ^ 2 = (f - a + b) ^ 2) (h2 : (f + a + b) ^ 2 = (f + a - b)
    ^ 2)
    (h3 : (f + a + b) ^ 2 = (f - a - b) ^ 2) : f * a = 0 ∧ f * b = 0 ∧ a * b = 0 := by
  grind
/-- a line of its own for each sheet: the weights add up alike in all corners -/
theorem a_line_each (a b : Int) : a ^ 2 + b ^ 2 = (-a) ^ 2 + b ^ 2 ∧ a ^ 2 + b ^ 2 = a ^ 2 + (-b) ^ 2 := by grind

/-- (F) two flat universes in one bulk: the four counts have one sum of squares -/
theorem one_sum (k K m n1 n2 n3 m' n1' n2' n3' : Int) (hk : k ≠ 0) (flat : k * (m * m + n1 * n1 + n2 * n2 + n3 * n3) = K)
    (flat' : k * (m' * m' + n1' * n1' + n2' * n2' + n3' * n3') = K) :
    m * m + n1 * n1 + n2 * n2 + n3 * n3 = m' * m' + n1' * n1' + n2' * n2' + n3' * n3' :=
  Int.eq_of_mul_eq_mul_left hk (flat.trans flat'.symm)
end Ell912
