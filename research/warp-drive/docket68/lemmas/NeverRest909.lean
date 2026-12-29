/-
NeverRest909.lean: a bulk of eight directions is never at rest (item 909).  Lean 4, core only.
V: the ways a thing can be, any set with a sum and a stretch by R.  Q: a place, P: its push, H: a tie.  "Settled" is
Q x = a x: the number has one sure answer.  Nothing here asks for a size of x, so it holds for the whole as well.
-/
open Lean.Grind
namespace NeverRest909
universe u v

/-- what is asked of a set of states: sum, nought, minus, and a stretch by numbers -/
class States (R : Type u) [CommRing R] (V : Type v) extends IntModule V where
  st : R → V → V
  st_add : ∀ a x y, st a (x + y) = st a x + st a y
  add_st : ∀ a b x, st (a + b) x = st a x + st b x
  st_st : ∀ a b x, st a (st b x) = st (a * b) x

variable {R : Type u} [CommRing R] {V : Type v} [States R V]
open States

/-- a thing one can ask or do: it keeps sums and stretches -/
structure Lin (R : Type u) [CommRing R] (V : Type v) [States R V] (F : V → V) : Prop where
  add : ∀ x y, F (x + y) = F x + F y
  st : ∀ (a : R) x, F (States.st a x) = States.st a (F x)

theorem lin_zero {F : V → V} (l : Lin R V F) : F 0 = 0 := by
  have h := l.add 0 0
  have h0 : (0 : V) + 0 = 0 := AddCommMonoid.add_zero 0
  rw [h0] at h
  clear h0 l
  grind

theorem st_zero (b : R) : st b (0 : V) = 0 := by
  have h := st_add b (0 : V) 0
  have h0 : (0 : V) + 0 = 0 := AddCommMonoid.add_zero 0
  rw [h0] at h
  clear h0
  grind

/-- FLOOR 1.  Place and push both settled: then the thing is not there.  Any state, any law, any number of ways. -/
theorem never_both (Q P : V → V) (lQ : Lin R V Q) (lP : Lin R V P) (c a b : R)
    (pair : ∀ x, Q (P x) - P (Q x) = st c x) (c_ne : ∀ x : V, st c x = 0 → x = 0)
    (x : V) (place : Q x = st a x) (push : P x = st b x) : x = 0 := by
  have h := pair x
  rw [push, place, lQ.st, lP.st, place, push, st_st, st_st] at h
  have e : b * a = a * b := by grind
  rw [e, AddCommGroup.sub_self] at h
  exact c_ne x h.symm

/-- FLOOR 1, for whatever can be asked.  If every number had one sure answer, the answers would multiply and add as the
numbers do, and then the pair's constant is nought: only a thing with no pair in it can be at rest. -/
theorem no_sure_answers {A : Type v} [Ring A] (chi : A → R) (sub : ∀ x y, chi (x - y) = chi x - chi y)
    (mul : ∀ x y, chi (x * y) = chi x * chi y) (q p c : A) (pair : q * p - p * q = c) : chi c = 0 := by
  rw [← pair, sub, mul, mul]; grind

/-- FLOOR 4, the engine.  F settled (any number a), the tie H holds, and F taken twice against H is something (G) that
lets nothing idle: then the whole is not there. -/
theorem settled_dies (F H G : V → V) (lF : Lin R V F) (lH : Lin R V H)
    (twice : ∀ x, F (F (H x)) - F (H (F x)) - (F (H (F x)) - H (F (F x))) = G x) (busy : ∀ x, G x = 0 → x = 0)
    (a : R) (x : V) (settled : F x = st a x) (tie : H x = 0) : x = 0 := by
  have h := twice x
  rw [settled, lF.st, settled, lH.st, lH.st, lH.st, tie, st_zero, st_zero, lin_zero lF, lin_zero lF,
    AddCommGroup.sub_self] at h
  exact busy x h.symm

/-- The same in two steps, for a shear: what is left (G) may idle, but then G is itself a settled number, at nought, and
taken twice against the tie here it leaves G2; if G and G2 are never both nought, the whole is not there either. -/
theorem settled_dies_twice (F H G G2 : V → V) (lF : Lin R V F) (lH : Lin R V H) (lG : Lin R V G)
    (twice : ∀ x, F (F (H x)) - F (H (F x)) - (F (H (F x)) - H (F (F x))) = G x)
    (again : ∀ x, G (G (H x)) - G (H (G x)) - (G (H (G x)) - H (G (G x))) = G2 x)
    (busy2 : ∀ x, G x = 0 → G2 x = 0 → x = 0)
    (a : R) (x : V) (settled : F x = st a x) (tie : H x = 0) : x = 0 := by
  have h := twice x
  rw [settled, lF.st, settled, lH.st, lH.st, lH.st, tie, st_zero, st_zero, lin_zero lF, lin_zero lF,
    AddCommGroup.sub_self] at h
  have g := again x
  rw [← h, lin_zero lG, lin_zero lH, tie, lin_zero lG, lin_zero lG, AddCommGroup.sub_self] at g
  exact busy2 x h.symm g.symm

/-- FLOOR 4 for a place and for a push, in one sentence: with a tie that has the push squared (Gq) and that feels its
neighbours (Gp), neither the shape at a spot nor the push at the next one is ever settled, at any value. -/
theorem neither_settled (Q P H Gq Gp : V → V) (lQ : Lin R V Q) (lP : Lin R V P) (lH : Lin R V H)
    (hq : ∀ x, Q (Q (H x)) - Q (H (Q x)) - (Q (H (Q x)) - H (Q (Q x))) = Gq x) (bq : ∀ x, Gq x = 0 → x = 0)
    (hp : ∀ x, P (P (H x)) - P (H (P x)) - (P (H (P x)) - H (P (P x))) = Gp x) (bp : ∀ x, Gp x = 0 → x = 0)
    (x : V) (there : x ≠ 0) (tie : H x = 0) : (∀ a : R, Q x ≠ st a x) ∧ (∀ b : R, P x ≠ st b x) :=
  ⟨fun a s => there (settled_dies Q H Gq lQ lH hq bq a x s tie),
   fun b s => there (settled_dies P H Gp lP lH hp bp b x s tie)⟩

/-- THE SAME BREATH.  One line, H = K + W nought on the whole.  It gives no change (the whole goes over into itself,
whatever the clock) and motion (what the pushes do is just minus what the bend does, and that is not nought). -/
theorem same_breath (H K W : V → V) (go : R → V → V) (split : ∀ x, H x = K x + W x)
    (kept : ∀ t x, H x = 0 → go t x = x) (x : V) (tie : H x = 0) (bent : W x ≠ 0) :
    (∀ t, go t x = x) ∧ K x = -W x ∧ K x ≠ 0 := by
  have h := split x
  rw [tie] at h
  have e : K x = -W x := by clear split kept tie bent; grind
  refine ⟨fun t => kept t x tie, e, fun k => bent ?_⟩
  rw [k] at h; clear split kept tie bent e k; grind

/-- THE PLAIN FLOOR.  In Einstein's law as measured, what is in a spot is read off shape and push (F).  If what is there
changes, shape or push has changed: one moving thing anywhere, and the bulk is not at rest.  No quantum rule used. -/
theorem plain_floor {T S : Type u} (F : S → S → T) (shape push : Nat → S) (stuff : Nat → T)
    (tie : ∀ t, F (shape t) (push t) = stuff t) (s t : Nat) (moves : stuff s ≠ stuff t) :
    ¬ (shape s = shape t ∧ push s = push t) := by
  intro ⟨a, b⟩
  apply moves
  rw [← tie s, ← tie t, a, b]

/-- The count.  With D directions a spot has D(D - 1)/2 numbers for its shape; the tie leaves all but one open; one
history, seen at all its moments and in all marks, fills D.  Enough room for one history alone only below four. -/
theorem one_history_too_small (D : Nat) (h : 4 ≤ D) : 2 * D < D * (D - 1) - 2 := by
  obtain ⟨k, rfl⟩ : ∃ k, D = k + 4 := ⟨D - 4, by omega⟩
  have e : (k + 4) * (k + 4 - 1) = k * k + 7 * k + 12 := by
    have : k + 4 - 1 = k + 3 := by omega
    rw [this]; grind
  rw [e]; omega

theorem three_is_enough_room : ¬ (2 * 3 < 3 * (3 - 1) - 2) := by decide

/-- in eight: 28 numbers, 27 open at least, 8 are marks and moments, so 19 or more are unlike histories -/
theorem eight : 8 * (8 - 1) / 2 = 28 ∧ 28 - 1 - 8 = 19 ∧ 28 - 8 = 20 := by decide

#print axioms never_both
#print axioms no_sure_answers
#print axioms neither_settled
#print axioms settled_dies_twice
#print axioms same_breath
#print axioms plain_floor
#print axioms one_history_too_small
end NeverRest909
