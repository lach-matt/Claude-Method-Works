/- CheckRest921.lean -- second reader, item 921.  Lean 4, core only, no gaps.  Whole numbers stand for amounts. -/
namespace CheckRest921

/-- 1. No moment of rest is needed.  If no track lasts longer than  c * life^2 <= K  (K = n pi^2, c = the least pull; the
nudge of the longest track), then nothing goes on for ever by a clock that runs -- at rest, moving or turning. -/
theorem nothing_lasts (c clock K : Nat) (pull : 0 < c) (runs : 0 < clock)
    (longest : ∀ t, c * ((clock * t) * (clock * t)) ≤ K) : False := by
  have h := longest (K + 1)
  have a : K + 1 ≤ clock * (K + 1) := Nat.le_mul_of_pos_left _ runs
  have b : (K + 1) * (K + 1) ≤ (clock * (K + 1)) * (clock * (K + 1)) := Nat.mul_le_mul a a
  have d : (clock * (K + 1)) * (clock * (K + 1)) ≤ c * ((clock * (K + 1)) * (clock * (K + 1))) :=
    Nat.le_mul_of_pos_left _ pull
  have e : K + 1 ≤ (K + 1) * (K + 1) := Nat.le_mul_of_pos_left _ (Nat.succ_pos K)
  omega

/-- 2. The wound field, m of n ways, each slope squared s (all doubled): weight m s, push  2s - m s  along its own m ways
and  - m s  along the rest.  Its pull  (n - 2) weight + all pushes  is nought, for every m, n, s. -/
theorem wound_draws_not (n m s : Int) :
    (n - 2) * (m * s) + m * (2 * s - m * s) + (n - m) * (-(m * s)) = 0 := by grind

/-- 3. So "what is left must hold something that pushes apart" is too much: weight above nought at each place, no
constant, and the pull nought at each place (eight directions, four ways wound). -/
theorem left_without_a_push_apart : ∃ weight pushes const : Int,
    0 < weight ∧ const = 0 ∧ 5 * weight + pushes - 2 * const = 0 := ⟨4, -20, 0, by decide, rfl, by decide⟩

/-- 4. ...and along our sky it doesn't weigh: weight + push there is nought. -/
theorem wound_unseen (m s : Int) : m * s + -(m * s) = 0 := by omega

/-- 5. A flat room closed in rings, at a moment when the room as a whole neither grows nor shrinks anywhere:
bend = 2 energy + shear.  Bend nowhere below nought is flat there (the theorem of print, taken as `rings`), and then
there is no energy and no shear: so with a wave or anything else in it there is no such moment. -/
theorem rings_hold_nothing {Place : Type} (bend energy shear : Place → Int)
    (law : ∀ x, bend x = 2 * energy x + shear x) (e : ∀ x, 0 ≤ energy x) (sh : ∀ x, 0 ≤ shear x)
    (rings : (∀ x, 0 ≤ bend x) → ∀ x, bend x = 0) : ∀ x, energy x = 0 ∧ shear x = 0 := by
  intro x
  have h := rings (fun y => by have := law y; have := e y; have := sh y; omega) x
  have := law x; have := e x; have := sh x; omega

/-- 6. The tear only comes sooner with more down there.  U: ruler with our matter alone, u: with more of weight (d) not
below nought at any depth.  Step by step u stays under U. -/
theorem more_tears_sooner (q : Int) (hq : 0 ≤ q) (U W u w d : Nat → Int) (more : ∀ k, 0 ≤ d k)
    (u0 : u 0 ≤ U 0) (w0 : w 0 ≤ W 0)
    (sU : ∀ k, U (k + 1) = U k + W k) (sW : ∀ k, W (k + 1) = W k + q * U k)
    (su : ∀ k, u (k + 1) = u k + w k) (sw : ∀ k, w (k + 1) = w k + q * u k - d k) :
    ∀ k, u k ≤ U k ∧ w k ≤ W k := by
  intro k; induction k with
  | zero => exact ⟨u0, w0⟩
  | succ k ih =>
    have h := Int.mul_le_mul_of_nonneg_left ih.1 hq
    have := more k; have := sU k; have := sW k; have := su k; have := sw k; omega

/-- 7. 484 by its letter and a time that is a ring: where each place comes before itself, no moment is met at most once,
so there is no such edge to forbid.  The letter is silent there. -/
theorem ring_of_time_has_no_moment {Place : Type} (before : Place → Place → Prop) (ring : ∀ x, before x x)
    (moment : Place → Prop) (once : ∀ x y, moment x → moment y → ¬ before x y) : ∀ x, ¬ moment x :=
  fun x hx => once x x hx hx (ring x)

/-- 8. The sum with turning: weights not below nought, one above.  Then not "nothing changes and nothing turns". -/
theorem weight_or_turn (w1 w2 t1 t2 : Int) (law : w1 + w2 = t1 + t2) (a : 0 ≤ w1) (b : 0 < w2) :
    ¬ (t1 = 0 ∧ t2 = 0) := by omega
/-- ... and with turning it can balance: "nothing changes" alone is allowed. -/
theorem turning_can_pay : ∃ w t : Int, 0 < w ∧ w = t := ⟨1, 1, by decide, rfl⟩

/-- 9. A flat even sky, constant below nought: rest for a moment though it holds matter; the pace's change isn't
nought. -/
theorem flat_below_nought : ∃ matter const : Int, 0 < matter ∧ const < 0 ∧ matter + const = 0 ∧ -(matter) ≠ 0 :=
  ⟨1, -1, by decide, by decide, by decide, by decide⟩

#print axioms nothing_lasts
#print axioms wound_draws_not
#print axioms rings_hold_nothing
#print axioms more_tears_sooner
#print axioms ring_of_time_has_no_moment
end CheckRest921
