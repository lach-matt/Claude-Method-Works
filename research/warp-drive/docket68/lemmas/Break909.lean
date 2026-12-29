/-
Break909.lean: "never at rest", the steps that need no norm, checked by Lean 4, core only (item 909).
R: numbers that add and multiply as the real or complex ones do.  V: the states, any set with a sum and a stretch.
q, p: the height and the push of one wave (or of one wave held to a patch).  Nothing here knows gravity.
-/
open Lean.Grind
namespace Break909
universe u v
variable {R : Type u} [CommRing R] {V : Type v}

/-- Height and push both settled, at any values whatever: there is no such state.  j is i times the least grain. -/
theorem never_both (zero : V) (sub : V → V → V) (st : R → V → V) (q p : V → V) (j a b : R) (w : V)
    (sub_self : ∀ x, sub x x = zero) (stst : ∀ s t x, st s (st t x) = st (s * t) x)
    (qlin : ∀ s x, q (st s x) = st s (q x)) (plin : ∀ s x, p (st s x) = st s (p x))
    (pair : ∀ x, sub (q (p x)) (p (q x)) = st j x) (grain : ∀ x, st j x = zero → x = zero)
    (hq : q w = st a w) (hp : p w = st b w) : w = zero := by
  apply grain
  have h := pair w
  rw [hp, hq, qlin, plin, hq, hp, stst, stst] at h
  have e : b * a = a * b := by grind
  rw [e, sub_self] at h
  exact h.symm

omit [CommRing R] in
/-- Push nought at one moment and nought again at another, s being the sine of the swing between: no such state. -/
theorem never_twice (zero : V) (sub : V → V → V) (st : R → V → V) (q p : V → V) (j c s : R) (w : V)
    (sub_self : ∀ x, sub x x = zero) (st0 : ∀ r, st r zero = zero) (sub0 : ∀ x, sub zero x = zero → x = zero)
    (q0 : q zero = zero) (p0 : p zero = zero) (busy : ∀ x, st s x = zero → x = zero)
    (pair : ∀ x, sub (q (p x)) (p (q x)) = st j x) (grain : ∀ x, st j x = zero → x = zero)
    (now : p w = zero) (later : sub (st c (p w)) (st s (q w)) = zero) : w = zero := by
  rw [now, st0] at later
  have hq : q w = zero := busy _ (sub0 _ later)
  apply grain
  have h := pair w
  rw [now, hq, q0, p0, sub_self] at h
  exact h.symm

omit [CommRing R] in
/-- The energy tie: were the whole alike for every shape (no push of the shape at all), the rest of the tie would have
to give one and the same number for two shapes of unlike bend.  Then there is no whole. -/
theorem not_alike {S : Type u} (zero : V) (st : R → V → V) (rho : V → V) (bend : S → R) (Psi : S → V)
    (apart : ∀ a b x, a ≠ b → st a x = st b x → x = zero) (alike : ∀ h k, Psi h = Psi k)
    (tie : ∀ h, rho (Psi h) = st (bend h) (Psi h)) (h k : S) (unlike : bend h ≠ bend k) : ∀ g, Psi g = zero := by
  intro g
  have h1 := tie h
  have h2 := tie k
  rw [alike h g] at h1
  rw [alike k g] at h2
  exact apart _ _ _ unlike (h1.symm.trans h2)

#print axioms never_both
#print axioms never_twice
#print axioms not_alike
end Break909
