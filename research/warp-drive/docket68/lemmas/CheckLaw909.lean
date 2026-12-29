/-
CheckLaw909.lean: the algebra under the final form of the law of item 909, by Lean 4, core only.
R: any numbers that add and multiply as the real or complex ones do.  V: the ways the whole can be.
Nothing here knows gravity; each step says what it takes.
-/
open Lean.Grind
namespace CheckLaw909
universe u v w

section Pair
variable {R : Type u} [CommRing R] {V : Type v}

omit [CommRing R] in
/-- Floor 1.  If shape and push had one sure answer each in the same whole, that whole would be nought. -/
theorem never_both (st : R → V → V) (zero : V) (sub : V → V → V) (h p : V → V) (a b q : R) (w : V)
    (self : ∀ x, sub x x = zero) (comm : ∀ r s x, st r (st s x) = st s (st r x))
    (linh : ∀ s x, h (st s x) = st s (h x)) (linp : ∀ s x, p (st s x) = st s (p x))
    (rule : sub (h (p w)) (p (h w)) = st q w) (sure1 : h w = st a w) (sure2 : p w = st b w) : st q w = zero := by
  rw [← rule, sure1, sure2, linh, linp, sure1, sure2, comm, self]

omit [CommRing R] in
/-- The engine of B and of BREAK's second half: a push that is settled on a whole of nought tie makes the slope of the
tie nought on it as well. -/
theorem slope_dies (zero : V) (sub : V → V → V) (H p slope : V → V) (self : sub zero zero = zero)
    (H0 : H zero = zero) (p0 : p zero = zero) (rule : ∀ x, slope x = sub (p (H x)) (H (p x)))
    (x : V) (tie : H x = zero) (sure : p x = zero) : slope x = zero := by rw [rule, tie, sure, H0, p0, self]
end Pair

section Cone
variable {R : Type u} [CommRing R]

/-- Two ways across that are both null and null to one another: the mix without size part has no length.  So with one
minus sign among the 28 they are the same way, and at most one number of a spot can hang on the others.
s, t: the size parts; A, B, M: lengths and product of the other parts. -/
theorem one_way_out (A B M s t : R) (h1 : A = s * s) (h2 : B = t * t) (h3 : M = s * t) :
    t * t * A - 2 * (s * t) * M + s * s * B = 0 := by grind

/-- the cone in the size's own clock: with l = 1/(d-1) the pushes part into unit shape and size, without a cross term.
T: the push of the unit shape, squared; p: the size's push; d ways of space -/
theorem size_apart (d l T p : R) (h : (d - 1) * l = 1) :
    (d - 1) * ((T + d * (p * p)) - l * ((d * p) * (d * p))) = (d - 1) * T - d * (p * p) := by grind
end Cone

/-- A product of pushes can't undo itself: the sharpest part is undone only by a null way (no numbers with product
nought but nought itself). -/
theorem sharpest {R : Type u} [CommRing R] (nodiv : ∀ x y : R, x * y = 0 → x = 0 ∨ y = 0) (g top : R)
    (tie : g * top = 0) (notnull : g ≠ 0) : top = 0 := (nodiv g top tie).resolve_left notnull

/-- the count: 27 a spot against 8, for every number of directions D = n + 4 from four up; twice the numbers -/
theorem from_four_up (n : Nat) : 2 * (n + 4) + 2 < (n + 4) * (n + 3) := by
  have : (n + 4) * (n + 3) = n * n + 7 * n + 12 := by grind
  have : 0 ≤ n * n := Nat.zero_le _
  omega

theorem not_in_three : ¬ (2 * 3 + 2 < 3 * 2) := by decide

/-- d = n + 1 ways of space: numbers a spot, less the size, less the marks, are the kinds of wave D (D - 3) / 2 -/
theorem open_are_the_waves (n : Nat) : (n + 3) * (n + 4) = 2 + 2 * (n + 3) + (n + 4) * (n + 1) := by grind

section Spots
variable {Q : Type u} {T : Type v}

def put {A : Type w} (f : Nat → A) (i : Nat) (a : A) : Nat → A := fun j => if j = i then a else f j

/-- From one spot to all.  If at each spot, the rest held, every unit shape is there with some size, then every choice
of unit shapes for any n spots at once is there, with some sizes. -/
theorem all_spots (F : (Nat → Q) → (Nat → T) → Prop)
    (spot : ∀ q t, F q t → ∀ i a, ∃ b, F (put q i a) (put t i b)) (q0 : Nat → Q) (t0 : Nat → T) (some0 : F q0 t0)
    (want : Nat → Q) (n : Nat) : ∃ q t, F q t ∧ ∀ i, i < n → q i = want i := by
  induction n with
  | zero => exact ⟨q0, t0, some0, fun i hi => absurd hi (Nat.not_lt_zero i)⟩
  | succ n ih =>
    obtain ⟨q, t, hF, hq⟩ := ih
    obtain ⟨b, hb⟩ := spot q t hF n (want n)
    refine ⟨put q n (want n), put t n b, hb, fun i hi => ?_⟩
    by_cases h : i = n
    · simp [put, h]
    · have : i < n := by omega
      simp [put, h, hq i this]

/-- So a settled number that the size can't mend is out: were some f nought on all that is there, f would be nought for
every shape. -/
theorem nothing_settled (there : Q → T → Prop) (all : ∀ a, ∃ b, there a b) (f : Q → Int)
    (settled : ∀ a b, there a b → f a = 0) (a : Q) : f a = 0 := by
  obtain ⟨b, hb⟩ := all a; exact settled a b hb

/-- One history, or a list of them: if what the list covers misses one choice of shapes, the list isn't the whole. -/
theorem no_list (there : Q → T → Prop) (all : ∀ a, ∃ b, there a b) (list : Nat → Q → Prop)
    (missed : ∃ a, ∀ n, ¬ list n a) : ¬ ∀ a b, there a b → ∃ n, list n a := by
  intro h; obtain ⟨a, ha⟩ := missed; obtain ⟨b, hb⟩ := all a; obtain ⟨n, hn⟩ := h a b hb; exact ha n hn
end Spots

section Plain
/-- Grade I.  A move that leaves plane and bulk as they are keeps every plain number; one that falls along each way in
time forbids it. -/
theorem no_idle_move {M : Type u} (move : M → M) (warmth : M → Int) (keeps : ∀ x, warmth (move x) = warmth x)
    (x : M) (falls : warmth (move x) < warmth x) : False := by rw [keeps] at falls; exact Int.lt_irrefl _ falls

/-- Grade II.  c: what is left of a thing in two places at once, in one answer z of the shape; a, b: the chances of that
answer for the one place and for the other.  Answers never shared leave nothing. -/
theorem sharp_answers_end_it (c a b : Int) (positive : c * c ≤ a * b) (unlike : a = 0 ∨ b = 0) : c = 0 := by
  have h : a * b = 0 := by cases unlike with
    | inl h => rw [h, Int.zero_mul]
    | inr h => rw [h, Int.mul_zero]
  rw [h] at positive
  rcases Int.lt_trichotomy c 0 with g | g | g
  · have := Int.mul_pos_of_neg_of_neg g g; omega
  · exact g
  · have := Int.mul_pos g g; omega

/-- so if anything is left, some answer of the shape is shared: the shape alone can't tell the two places apart, and as
it answers, it isn't settled by the thing: it shakes. -/
theorem left_means_shared (n : Nat) (c a b : Nat → Int) (positive : ∀ z, c z * c z ≤ a z * b z)
    (left : ∃ z, z < n ∧ c z ≠ 0) : ∃ z, z < n ∧ a z ≠ 0 ∧ b z ≠ 0 := by
  obtain ⟨z, hz, hc⟩ := left
  refine ⟨z, hz, fun h => hc (sharp_answers_end_it _ _ _ (positive z) (.inl h)),
    fun h => hc (sharp_answers_end_it _ _ _ (positive z) (.inr h))⟩

/-- 'No change of the whole' and 'something moves' are two things: total 0 with nothing moving, and with something. -/
theorem no_change_tells_nothing : (∃ k v : Int, k + v = 0 ∧ k = 0) ∧ (∃ k v : Int, k + v = 0 ∧ k ≠ 0) :=
  ⟨⟨0, 0, rfl, rfl⟩, ⟨1, -1, rfl, by decide⟩⟩
end Plain

#print axioms never_both
#print axioms one_way_out
#print axioms from_four_up
#print axioms all_spots
#print axioms no_list
#print axioms left_means_shared
end CheckLaw909
