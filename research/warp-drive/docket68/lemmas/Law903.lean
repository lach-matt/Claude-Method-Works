/-
Law903.lean: what "joined" and "never joined" mean, checked by Lean 4, core only (item 903).
R: any numbers that add and multiply as the real or the complex ones do.  V: the ways the whole can be, any set with a
sum and a stretch.  H: the law.  Q: a total.  Nothing here knows gravity: these are the general steps of the page.
-/
open Lean.Grind
namespace Law903
universe u v

/-- the law applied k times -/
def steps {V : Type v} (H : V → V) : Nat → V → V
  | 0, x => x
  | k + 1, x => H (steps H k x)

section Kept
variable {R : Type u} [CommRing R] {V : Type v}

omit [CommRing R] in
/-- A total that the law keeps stays what it was, however often the law is applied. -/
theorem total_stays (st : R → V → V) (H Q : V → V) (a : R) (A : V)
    (lin : ∀ s x, H (st s x) = st s (H x)) (keep : ∀ x, Q (H x) = H (Q x)) (hA : Q A = st a A) (k : Nat) :
    Q (steps H k A) = st a (steps H k A) := by
  induction k with
  | zero => exact hA
  | succ k ih => simp only [steps, keep, ih, lin]

/-- Never joined: two arrangements with unlike kept totals, by any number of steps.  B reads off the share of the
second one. -/
theorem never (st : R → V → V) (H Q : V → V) (B : V → R) (a b : R) (A : V)
    (nodiv : ∀ x y : R, x * y = 0 → x = 0 ∨ y = 0) (unlike : a - b ≠ 0)
    (lin : ∀ s x, H (st s x) = st s (H x)) (keep : ∀ x, Q (H x) = H (Q x)) (hA : Q A = st a A)
    (hB : ∀ x, B (Q x) = b * B x) (linB : ∀ s x, B (st s x) = s * B x) (k : Nat) :
    B (steps H k A) = 0 := by
  have h1 := total_stays st H Q a A lin keep hA k
  have h2 := hB (steps H k A)
  rw [h1, linB] at h2
  have h3 : (a - b) * B (steps H k A) = 0 := by grind
  cases nodiv _ _ h3 with
  | inl h => exact absurd h unlike
  | inr h => exact h

/-- The eight ties close only with the size's minus sign, and only for this one number: (n - 1) * l = 1.  T is push
times second slope, p the push of the size, d the slope of the slope. -/
theorem size_sign (n l T p d : R) :
    T - p * d - l * p * d + n * (l * p * d) = T + ((n - 1) * l - 1) * (p * d) := by grind

theorem size_sign_forced (n l : R) (h : ∀ T p d : R, T - p * d - l * p * d + n * (l * p * d) = T) :
    (n - 1) * l = 1 := by
  have := h 0 1 1
  grind
end Kept

section Whole
variable {V : Type v}

/-- With a piece G that lets nothing idle, no still whole lies in one of the two alone. -/
theorem not_one_alone (zero : V) (add : V → V → V) (add_zero : ∀ x, add x zero = x) (HB G : V → V)
    (HB0 : HB zero = zero) (busy : ∀ x, G x = zero → x = zero) (here there : V)
    (still : add (G here) (HB there) = zero) (alone : there = zero) : here = zero := by
  subst alone
  rw [HB0, add_zero] at still
  exact busy here still

/-- A row of arrangements, f 0 the last one ("at n"), each joined to the next by a piece that lets nothing idle.  In a
still whole the last one is never missing: were it nought, all would be, "here" too. -/
theorem ends_are_there (zero : V) (add : V → V → V) (add_zero : ∀ x, add x zero = x) (G : V → V)
    (busy : ∀ x, G x = zero → x = zero) (f : Nat → V) (first : V → V) (rest : Nat → V → V → V)
    (first0 : first zero = zero) (rest0 : ∀ i, rest i zero zero = zero) (m : Nat)
    (still0 : add (G (f 1)) (first (f 0)) = zero)
    (still : ∀ i, i + 2 ≤ m → add (G (f (i + 2))) (rest i (f (i + 1)) (f i)) = zero) (none : f 0 = zero) :
    ∀ i, i ≤ m → f i = zero := by
  have h1 : f 1 = zero := by
    rw [none, first0, add_zero] at still0
    exact busy _ still0
  have both : ∀ i, i + 1 ≤ m → f i = zero ∧ f (i + 1) = zero := by
    intro i
    induction i with
    | zero => intro _; exact ⟨none, h1⟩
    | succ i ih =>
      intro hi
      have ⟨a, b⟩ := ih (Nat.le_of_succ_le hi)
      have c := still i hi
      rw [a, b, rest0, add_zero] at c
      exact ⟨b, busy _ c⟩
  intro i hi
  cases i with
  | zero => exact none
  | succ i => exact (both i hi).2

/-- What two ties both make nought, their order's difference makes nought as well: a law of ties has to close. -/
theorem must_close (zero : V) (K L : V → V) (K0 : K zero = zero) (L0 : L zero = zero) (w : V) (hK : K w = zero)
    (hL : L w = zero) : K (L w) = L (K w) := by rw [hL, hK, K0, L0]
end Whole

section Near
variable {V : Type v}

/-- ways that lead on, one piece at a time -/
inductive Way (piece : V → V → Prop) : Nat → V → V → Prop
  | stay (x) : Way piece 0 x x
  | on {k x y z} : Way piece k x y → piece y z → Way piece (k + 1) x z

/-- If a piece changes at most r places, k pieces change at most k * r: far arrangements need many. -/
theorem many_steps (piece : V → V → Prop) (far : V → V → Nat) (r : Nat) (self : ∀ x, far x x = 0)
    (tri : ∀ x y z, far x z ≤ far x y + far y z) (small : ∀ x y, piece x y → far x y ≤ r) {k x y}
    (h : Way piece k x y) : far x y ≤ k * r := by
  induction h with
  | stay x => simp [self]
  | @on _ x y z _ hp ih =>
    refine Nat.le_trans (tri x y z) ?_
    rw [Nat.succ_mul]
    exact Nat.add_le_add ih (small _ _ hp)
end Near

#print axioms never
#print axioms size_sign_forced
#print axioms not_one_alone
#print axioms ends_are_there
#print axioms many_steps
end Law903
