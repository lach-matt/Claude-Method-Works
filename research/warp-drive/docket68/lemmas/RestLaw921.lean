/-
RestLaw921.lean -- item 921, law.  Lean 4, core only, no gaps.  Whole numbers stand for amounts.
His equation at a moment:  bend + pace = 2 * energy.   pace = stretch^2 - shear^2.
-/
namespace RestLaw921

/-- 1. A room whose bend isn't ball-like (nought or below) and that holds energy has a pace above nought. -/
theorem flat_moves (bend pace e : Int) (law : bend + pace = 2 * e) (flat : bend ≤ 0) (holds : 0 < e) :
    0 < pace := by omega

/-- 2. More: any bend smaller than the energy asks leaves a pace.  So "just flat" isn't needed. -/
theorem short_bend_moves (bend pace e : Int) (law : bend + pace = 2 * e) (short : bend < 2 * e) :
    0 < pace := by omega

/-- 3. At rest means pace nought: then the bend is just twice the energy, no more, no less. -/
theorem rest_is_round (bend e : Int) (law : bend + 0 = 2 * e) (holds : 0 < e) : bend = 2 * e ∧ 0 < bend := by omega

/-- 4. The other way round fails: a room can move with no energy and no bend (speeds -1, 2, 2). -/
theorem moves_without_energy : ∃ a b c : Int, (a, b, c) ≠ (0, 0, 0) ∧
    (a + b + c) * (a + b + c) - (a * a + b * b + c * c) = 0 := ⟨-1, 2, 2, by decide, by decide⟩

/-- 5. Ours at any size p/q:  matter m, constant L, round bend c less than both:  c a < m + L a^3 always. -/
theorem ours_at_any_size (m L c p q : Nat) (hm : c < m) (hL : c < L) (hq : 0 < q) :
    c * (p * (q * q)) < m * (q * (q * q)) + L * (p * (p * p)) := by
  have qqq : 0 < q * (q * q) := Nat.mul_pos hq (Nat.mul_pos hq hq)
  rcases Nat.le_total p q with h | h
  · have h1 : c * (p * (q * q)) ≤ c * (q * (q * q)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ h)
    have h2 : c * (q * (q * q)) < m * (q * (q * q)) := Nat.mul_lt_mul_of_pos_right hm qqq
    omega
  · have hp : 0 < p := Nat.lt_of_lt_of_le hq h
    have ppp : 0 < p * (p * p) := Nat.mul_pos hp (Nat.mul_pos hp hp)
    have h1 : c * (p * (q * q)) ≤ c * (p * (p * p)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.mul_le_mul h h))
    have h2 : c * (p * (p * p)) < L * (p * (p * p)) := Nat.mul_lt_mul_of_pos_right hL ppp
    omega

/-- with 0.315, 0.685 and 0.003 (0.095, the worst): no size is a size of rest -/
theorem ours (p q : Nat) (hq : 0 < q) : 95 * (p * (q * q)) < 315 * (q * (q * q)) + 685 * (p * (p * p)) :=
  ours_at_any_size 315 685 95 p q (by decide) (by decide) hq

/-- sums over places: (clock, amount) -/
def total : List (Int × Int) → Int
  | [] => 0
  | a :: l => a.1 * a.2 + total l

theorem total_nonneg (l : List (Int × Int)) (clock : ∀ a ∈ l, 0 < a.1) (h : ∀ a ∈ l, 0 ≤ a.2) : 0 ≤ total l := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons a l ih =>
    have h1 := Int.mul_nonneg (Int.le_of_lt (clock a (by simp))) (h a (by simp))
    have h2 := ih (fun b hb => clock b (by simp [hb])) (fun b hb => h b (by simp [hb]))
    simp only [total]; omega

theorem total_pos (l : List (Int × Int)) (clock : ∀ a ∈ l, 0 < a.1) (h : ∀ a ∈ l, 0 ≤ a.2)
    (a : Int × Int) (ha : a ∈ l) (weighs : 0 < a.2) : 0 < total l := by
  induction l with
  | nil => cases ha
  | cons b l ih =>
    have cl : ∀ a ∈ l, 0 < a.1 := fun b hb => clock b (by simp [hb])
    have hl : ∀ a ∈ l, 0 ≤ a.2 := fun b hb => h b (by simp [hb])
    have h1 := Int.mul_nonneg (Int.le_of_lt (clock b (by simp))) (h b (by simp))
    have h2 := total_nonneg l cl hl
    simp only [total]
    rcases List.mem_cons.mp ha with e | e
    · subst e; have := Int.mul_pos (clock a (by simp)) weighs; omega
    · have := ih cl hl e; omega

/-- 6. A closed room, or a flat even one, at rest for ever: the sum is nought (with a hole's edge: below).
So nothing that only weighs can fill it. -/
theorem weighing_never_rests (l : List (Int × Int)) (clock : ∀ a ∈ l, 0 < a.1) (h : ∀ a ∈ l, 0 ≤ a.2)
    (left : Int) (edge : left ≤ 0) (sum : total l = left) (a : Int × Int) (ha : a ∈ l) (weighs : 0 < a.2) : False := by
  have := total_pos l clock h a ha weighs; omega

/-- 7. The bulk at a moment:  Sum clock x pace = 2 Sum clock x extra weight + what waves hold.  Then somewhere the pace
isn't nought. -/
theorem bulk_pays_by_pace (pace extra : List (Int × Int)) (waves : Int)
    (law : total pace = 2 * total extra + waves) (w : 0 ≤ waves)
    (clock : ∀ a ∈ extra, 0 < a.1) (h : ∀ a ∈ extra, 0 ≤ a.2)
    (a : Int × Int) (ha : a ∈ extra) (weighs : 0 < a.2) : ∃ b ∈ pace, b.2 ≠ 0 := by
  have pos := total_pos extra clock h a ha weighs
  apply Classical.byContradiction; intro no
  have all0 : ∀ b ∈ pace, b.2 = 0 := fun b hb => Classical.byContradiction (fun hn => no ⟨b, hb, hn⟩)
  have zero : ∀ l : List (Int × Int), (∀ b ∈ l, b.2 = 0) → total l = 0 := by
    intro l; induction l with
    | nil => intro _; rfl
    | cons b l ih =>
      intro hb; have h1 := hb b (by simp); have h2 := ih (fun c hc => hb c (by simp [hc]))
      simp only [total, h1, h2, Int.mul_zero]; rfl
  have := zero pace all0; omega

/-- 8. The tear, step by step down the depth: a slope that starts below nought and never gets better brings the room's
ruler to nought at a depth that can be named. -/
theorem tears (u w : Nat → Int) (start : w 0 < 0) (worse : ∀ k, w (k + 1) ≤ w k) (step : ∀ k, u (k + 1) ≤ u k + w k) :
    ∃ k, u k ≤ 0 := by
  have hw : ∀ k, w k ≤ -1 := by
    intro k; induction k with
    | zero => omega
    | succ k ih => have := worse k; omega
  have hu : ∀ k : Nat, u k ≤ u 0 - (k : Int) := by
    intro k; induction k with
    | zero => simp
    | succ k ih => have := step k; have := hw k; have e : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by simp
                   omega
  exact ⟨(u 0).toNat, by have := hu (u 0).toNat; omega⟩

/-- the knife's edge, beat by beat: what is off drives, what drives puts off more -/
def edge : Nat → Nat × Nat → Nat × Nat
  | 0, s => s
  | k + 1, s => let r := edge k s; (r.1 + r.2, r.2 + r.1)

/-- 9. Just on the edge it stays for ever: his law alone allows it. -/
theorem edge_alone_rests (k : Nat) : edge k (0, 0) = (0, 0) := by
  induction k with
  | zero => rfl
  | succ k ih => simp [edge, ih]

/-- 10. The slightest change, and it leaves every bound. -/
theorem slightest_change_grows (x v : Nat) (off : 0 < x) (bound : Nat) : ∃ k, bound < (edge k (x, v)).1 := by
  have both : ∀ k, k + 1 ≤ (edge (k + 1) (x, v)).1 ∧ k + 1 ≤ (edge (k + 1) (x, v)).2 := by
    intro k; induction k with
    | zero => simp only [edge]; omega
    | succ k ih => simp only [edge] at ih ⊢; omega
  exact ⟨bound + 1, by have := (both bound).1; omega⟩

/-- 11. So "may rest" plus "never without a least motion" gives "can't stay": and the second is needed (9). -/
theorem cannot_stay (s : Nat × Nat) (least : 0 < s.1) : ¬ ∃ bound, ∀ k, (edge k s).1 ≤ bound := by
  intro ⟨b, h⟩
  have ⟨k, hk⟩ := slightest_change_grows s.1 s.2 least b
  have := h k; have e : (s.1, s.2) = s := rfl
  rw [e] at hk; omega

/-- 12. (922, with 484)  Who falls from a moment of rest: a nearing that grows by at least c each beat has no floor. -/
theorem nearing_has_no_floor (th : Nat → Int) (c : Int) (pull : 0 < c) (start : th 0 ≤ 0)
    (step : ∀ k, th (k + 1) ≤ th k - c) (floor : Int) : ∃ k, th k < floor := by
  have h : ∀ k : Nat, th k ≤ -(k : Int) := by
    intro k; induction k with
    | zero => simpa using start
    | succ k ih => have := step k; have e : ((k + 1 : Nat) : Int) = (k : Int) + 1 := by simp
                   omega
  exact ⟨(-floor).toNat + 1, by
    have := h ((-floor).toNat + 1); have e : (((-floor).toNat + 1 : Nat) : Int) = ((-floor).toNat : Int) + 1 := by simp
    omega⟩

/-- 13. Where every moment settles what comes, no life from that moment is longer than a bound.  One at rest for ever,
whose clock runs at all, outlives every bound.  So there is no such rest. -/
theorem no_rest_for_ever (life : Nat → Nat) (clock : Nat) (runs : 0 < clock) (atRest : ∀ t, life t = clock * t)
    (bound : Nat) (settled : ∀ t, life t ≤ bound) : False := by
  have h1 := settled (bound + 1); rw [atRest] at h1
  have h2 : 1 * (bound + 1) ≤ clock * (bound + 1) := Nat.mul_le_mul_right _ runs
  omega

/-- 14. What is left: at each place the pull on one at rest is  k*weight + pushes - 2*constant.  If rest for ever
needs that
there is no least amount c above nought of it, then energy of at least e everywhere, pushes not below nought and a
constant not above nought leave no rest. -/
theorem only_a_pull_apart {Place : Type} (weight pushes : Place → Int) (k const e : Int)
    (rest : ∀ c : Int, 0 < c → ∃ x, k * weight x + pushes x - 2 * const < c)
    (dims : 1 ≤ k) (notVoid : ∀ x, e ≤ weight x) (some_ : 0 < e) (push : ∀ x, 0 ≤ pushes x)
        (sign : const ≤ 0) : False := by
  have ⟨x, hx⟩ := rest e some_
  have h1 := notVoid x; have h2 := push x
  have h3 : 1 * weight x ≤ k * weight x := Int.mul_le_mul_of_nonneg_right dims (by omega)
  omega

#print axioms flat_moves
#print axioms ours
#print axioms bulk_pays_by_pace
#print axioms tears
#print axioms cannot_stay
#print axioms no_rest_for_ever
#print axioms only_a_pull_apart
end RestLaw921
