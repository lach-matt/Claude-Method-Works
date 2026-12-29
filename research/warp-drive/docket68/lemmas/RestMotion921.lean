/-
RestMotion921.lean -- item 921, motion.  Lean 4, core only, no gaps.  Whole numbers stand for amounts, c = ħ = 1.
-/
namespace RestMotion921

/-- 1. A thing with rest energy and no push is two that move at light's pace, their pushes cancelled. -/
theorem rest_is_two_lights (E : Int) : ∃ a b : Int × Int,
    a.1 * a.1 = a.2 * a.2 ∧ b.1 * b.1 = b.2 * b.2 ∧ a.1 + b.1 = 2 * E ∧ a.2 + b.2 = 0 :=
  ⟨(E, E), (E, -E), by grind, by grind, by grind, by grind⟩

/-- 2. Two lights one way have no rest energy; two against each other have all of theirs. -/
theorem one_way_weighs_nought (x y : Int) : (x + y) * (x + y) - (x + y) * (x + y) = 0 ∧
    (x + y) * (x + y) - (x - y) * (x - y) = 4 * (x * y) := by constructor <;> grind

/-- 3. The two hands along one way: energy sorts them by p on the first, -p on the second, and m joins them.
In a settled state (a, b) of energy E the pace, first less second, is p/E of the whole. -/
theorem pace_is_push_over_energy (p m E a b : Int) (h1 : p * a + m * b = E * a) (h2 : m * a - p * b = E * b) :
    E * (a * a - b * b) = p * (a * a + b * b) := by grind

/-- 4. So with no push, and energy not nought, both hands have like shares: two paces that cancel. -/
theorem no_push_like_shares (m E a b : Int) (hE : E ≠ 0) (h1 : 0 * a + m * b = E * a) (h2 : m * a - 0 * b = E * b) :
    a * a = b * b := by
  have h := pace_is_push_over_energy 0 m E a b h1 h2
  have h3 : E * (a * a - b * b) = 0 := by grind
  rcases Int.mul_eq_zero.mp h3 with h4 | h4
  · exact absurd h4 hE
  · omega

/-- 5. No joining (m = 0): a settled state with push and both hands in it can't be; a hand is kept for good. -/
theorem no_weight_one_hand (p E a b : Int) (hp : p ≠ 0) (h1 : p * a + 0 * b = E * a) (h2 : 0 * a - p * b = E * b) :
    a = 0 ∨ b = 0 := by
  have h : 2 * (p * (a * b)) = 0 := by grind
  have h3 : p * (a * b) = 0 := by omega
  rcases Int.mul_eq_zero.mp h3 with h4 | h4
  · exact absurd h4 hp
  · exact Int.mul_eq_zero.mp h4

/-- 6. Weight here is motion outside, for what is weightless in all: nothing else is left over. -/
theorem weight_is_outside (E p o m : Int) (light : E * E = p * p + o * o) (here : E * E = p * p + m * m) :
    m * m = o * o := by omega

/-- 7. Light alone can't rest as a thing: pushes that add to the energy, and no push left over (von Laue), is no
energy. -/
theorem light_alone_no_thing (energy pushes : Int) (light : pushes = energy) (laue : pushes = 0) : energy = 0 := by omega

/-- A part of a closed bulk: clock, weight, all seven pushes. -/
structure Part where
  clock : Int
  w : Int
  push : Int

def total : List Part → Int
  | [] => 0
  | q :: l => q.clock * (5 * q.w + q.push) + total l

/-- 8. A closed bulk at rest: total = 0.  If every part has a clock that runs, no weight below nought and pushes that
aren't below nought, then no part has any weight.  Whether the parts have weight of their own in eight isn't asked. -/
theorem closed_moving_no_rest (l : List Part) (hc : ∀ q ∈ l, 0 < q.clock) (hw : ∀ q ∈ l, 0 ≤ q.w)
    (hp : ∀ q ∈ l, 0 ≤ q.push) : 0 ≤ total l ∧ (total l = 0 → ∀ q ∈ l, q.w = 0) := by
  induction l with
  | nil => exact ⟨Int.le_refl 0, fun _ q hq => by cases hq⟩
  | cons q l ih =>
    have ⟨h1, h2⟩ := ih (fun x hx => hc x (by simp [hx])) (fun x hx => hw x (by simp [hx])) (fun x hx => hp x
        (by simp [hx]))
    have c := hc q (by simp); have w := hw q (by simp); have p := hp q (by simp)
    have h : 0 ≤ q.clock * (5 * q.w + q.push) := Int.mul_nonneg (by omega) (by omega)
    refine ⟨by simp only [total]; omega, fun e x hx => ?_⟩
    simp only [total] at e
    have e1 : q.clock * (5 * q.w + q.push) = 0 := by omega
    rcases List.mem_cons.mp hx with i | i
    · subst i
      rcases Int.mul_eq_zero.mp e1 with j | j <;> omega
    · exact h2 (by omega) x i

/-- 9. A constant with energy below nought (weight -k, pushes k each) only adds to that sum. -/
theorem constant_below_adds (k : Int) (pos : 0 < k) : 0 < 5 * (-k) + 7 * k := by omega

/-- 10. But energy by itself doesn't forbid it: with a pull there is a closed sum of nought with weight in every part. -/
theorem energy_with_pull_rests : ∃ l : List Part, (∀ q ∈ l, 0 < q.clock ∧ 0 < q.w) ∧ l ≠ [] ∧ total l = 0 :=
  ⟨[⟨1, 1, 1⟩, ⟨1, 3, -21⟩], by decide, by decide, by decide⟩

/-- 11. Our sky's sum: what moves in time weighs at least its own weight there; E is its energy, k its push along us. -/
theorem moving_weighs (E k : Int) (pos : 0 < E) : E * E ≤ E * E + k * k ∧ 0 < E * E + k * k := by
  have h1 : 0 ≤ k * k := by
    rcases Int.le_total 0 k with h | h
    · exact Int.mul_nonneg h h
    · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h); grind
  have h2 : 0 < E * E := Int.mul_pos pos pos
  omega

#print axioms pace_is_push_over_energy
#print axioms closed_moving_no_rest
#print axioms energy_with_pull_rests
end RestMotion921
