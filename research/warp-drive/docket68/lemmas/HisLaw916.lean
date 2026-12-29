/-
HisLaw916.lean: Einstein's law with c^3 = G hbar / l^(D-2) in it (item 916).  Lean 4, core only.
Q: a shape number, K: its bend, x: a state (any size, the whole too).  "Settled" is Q x = a x: one sure answer.
hg: gravity's own quantum, h: matter's.  L stands for l^(D-2), C for c^3, e for the count per area (eta).
-/
open Lean.Grind
namespace HisLaw916
universe u v

class States (R : Type u) [Field R] (V : Type v) extends IntModule V where
  st : R → V → V
  st_one : ∀ x, st 1 x = x
  st_nought : ∀ a, st a 0 = 0
  st_st : ∀ a b x, st a (st b x) = st (a * b) x

variable {R : Type u} [Field R] {V : Type v} [States R V]
open States

theorem stretch_ne (a : R) (ha : a ≠ 0) (x : V) (h : st a x = 0) : x = 0 := by
  have h1 := congrArg (st a⁻¹) h
  rw [st_st, st_nought] at h1
  have e : a⁻¹ * a = 1 := by grind
  rw [e, st_one] at h1
  exact h1

/-- THE FOUR.  Shape and bend differ by n l^(D-2), l^(D-2) = hg G / C.  If one state settles both in a patch and the
state is there, then pull, light's speed (1/C) or gravity's own quantum is nought. -/
theorem four_cant_all_hold (Q K : V → V) (n hg G Cinv a b : R) (hn : n ≠ 0)
    (sQ : ∀ (r : R) y, Q (st r y) = st r (Q y)) (sK : ∀ (r : R) y, K (st r y) = st r (K y))
    (pair : ∀ y, Q (K y) - K (Q y) = st (n * (hg * G * Cinv)) y)
    (x : V) (there : x ≠ 0) (shape : Q x = st a x) (bend : K x = st b x) : hg = 0 ∨ G = 0 ∨ Cinv = 0 := by
  have h := pair x
  rw [bend, shape, sQ, sK, shape, bend, st_st, st_st] at h
  have e : b * a = a * b := by grind
  rw [e, AddCommGroup.sub_self] at h
  apply Classical.byContradiction
  intro no
  have ne : n * (hg * G * Cinv) ≠ 0 := by
    have h1 : hg ≠ 0 := fun q => no (.inl q)
    have h2 : G ≠ 0 := fun q => no (.inr (.inl q))
    have h3 : Cinv ≠ 0 := fun q => no (.inr (.inr q))
    clear h e pair sQ sK shape bend there no
    grind
  exact there (stretch_ne _ ne x h.symm)

/-- HIS LAW CAN'T SEE L.  The law is: the weight W = f F doesn't change to first order.  Whatever number f stands in
front (1/(16 pi l^(D-2))), the same shapes obey: no relation for f can forbid one of them. -/
theorem factor_unseen (f dF : R) (hf : f ≠ 0) : f * dF = 0 ↔ dF = 0 := by
  constructor
  · intro h; grind
  · intro h; rw [h]; grind

/-- a sheet tuned to the bend: its strength counted in hbar c has 1/L in it, and L goes out of the law again -/
theorem sheet_unseen (L p k : R) (hL : L ≠ 0) (hp : p ≠ 0) (s : R) (tuned : s = 12 * k / (p * L)) :
    p * L * s = 12 * k := by rw [tuned]; grind

/-- gravity's own l^(D-2) is nought or just the Planck one, if its quantum is nought or matter's (SAME-911, T1) -/
theorem nought_or_planck (hg h G Cinv : R) (one : hg = 0 ∨ hg = h) :
    hg * G * Cinv = 0 ∨ hg * G * Cinv = h * G * Cinv := by
  rcases one with q | q
  · left; rw [q]; grind
  · right; rw [q]

/-- THE LAW OUT OF SHARING: e bend = k matter, k = 2 pi/(hbar c).  With e nought the bend is free, matter isn't there. -/
theorem no_share_no_law (e k bend matter : R) (hk : k ≠ 0) (law : e * bend = k * matter) (none : e = 0) :
    matter = 0 ∧ ∀ other : R, e * other = k * matter := by
  have m : matter = 0 := by rw [none] at law; grind
  exact ⟨m, fun o => by rw [none, m]; grind⟩

/-- stiffness = quantum x count: C/(4G) = h e.  If it isn't nought, neither of the two is. -/
theorem stiff_needs_both (stiff h e : R) (s : stiff = h * e) (ns : stiff ≠ 0) : h ≠ 0 ∧ e ≠ 0 := by
  constructor
  · intro q; apply ns; rw [s, q]; grind
  · intro q; apply ns; rw [s, q]; grind

/-- a quarter per Planck area IS the identity -/
theorem quarter_is_identity (C G h e L : R) (hL : L ≠ 0) (four : (4 : R) ≠ 0) (s : C = 4 * G * (h * e))
    (q : e = 1 / (4 * L)) : C = G * h / L := by rw [s, q]; grind

/-- SETTLED ON ONE SIDE, NOTHING SHARED.  A on this side has no spread; c is what it has in common with any B over
there; no sum A + t B has a spread under nought.  Then c = 0. -/
theorem settled_shares_nothing (vB c : Rat) (hB : 0 ≤ vB)
    (spread : ∀ t : Rat, 0 ≤ 2 * t * c + t * t * vB) : c = 0 := by
  have h := spread (-c / (vB + 1))
  have p : 0 < vB + 1 := by grind
  have ne : vB + 1 ≠ 0 := by grind
  have e : 2 * (-c / (vB + 1)) * c + (-c / (vB + 1)) * (-c / (vB + 1)) * vB
      = -((c / (vB + 1)) * (c / (vB + 1)) * (vB + 2)) := by
    clear h spread; grind
  rw [e] at h
  clear e spread
  have q : c / (vB + 1) = 0 := by
    apply Classical.byContradiction
    intro nz
    generalize c / (vB + 1) = y at *
    have y2 : 0 < y * y := by
      rcases Std.lt_trichotomy (α := Rat) y 0 with g | g | g
      · have := Rat.mul_pos (a := -y) (b := -y) (by grind) (by grind); grind
      · exact absurd g nz
      · exact Rat.mul_pos g g
    have := Rat.mul_pos y2 (show (0 : Rat) < vB + 2 by grind)
    grind
  grind

/-- WHAT CAN BE TOLD.  A thing's reach as a hole r and its quantum width m have r m = 2 L in four directions.  What is as
wide as both has w w at least 2 L: no word on whether gravity is quantum. -/
theorem told_no_finer (w r m L : Rat) (hr : 0 < r) (hm : 0 < m) (rm : r * m = 2 * L) (wr : r ≤ w) (wm : m ≤ w) :
    2 * L ≤ w * w := by
  have h1 : r * m ≤ w * m := Rat.mul_le_mul_of_nonneg_right wr (Rat.le_of_lt hm)
  have h2 : w * m ≤ w * w := Rat.mul_le_mul_of_nonneg_left wm (by grind)
  grind

#print axioms four_cant_all_hold
#print axioms factor_unseen
#print axioms nought_or_planck
#print axioms no_share_no_law
#print axioms stiff_needs_both
#print axioms quarter_is_identity
#print axioms settled_shares_nothing
#print axioms told_no_finer
end HisLaw916
