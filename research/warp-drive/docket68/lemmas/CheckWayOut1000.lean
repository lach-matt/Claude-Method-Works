/- Second reading of WAYOUT-1000.  Lean 4, core only.
   A layer: its moment (by a far clock) and its colour (its energy).  First layer: v1, e1; second: v2, e2. -/
namespace CheckWayOut1000

/-- The first in waits longer by W, the second not at all; nobody's colour is touched. -/
def waits (W : Int) (s : (Int × Int) × (Int × Int)) : (Int × Int) × (Int × Int) :=
  ((s.1.1 + W, s.1.2), s.2)

/-- No two flashes become one. -/
theorem waits_loses_nothing (W : Int) (s t : (Int × Int) × (Int × Int)) (h : waits W s = waits W t) : s = t := by
  obtain ⟨⟨a, b⟩, c, d⟩ := s; obtain ⟨⟨a', b'⟩, c', d'⟩ := t
  simp only [waits, Prod.mk.injEq] at h ⊢; omega

/-- The area that every lawful sum keeps, for the difference of two flashes. -/
def area (p q p' q' : Int) : Int := p * q' - q * p'

/-- It is kept: the differences of moments and colours between flashes are what they were. -/
theorem waits_keeps_area (W v e v' e' v'' e'' : Int) :
    area ((v' + W) - (v + W)) (e' - e) ((v'' + W) - (v + W)) (e'' - e) = area (v' - v) (e' - e) (v'' - v) (e'' - e) := by
  have h1 : (v' + W) - (v + W) = v' - v := by omega
  have h2 : (v'' + W) - (v + W) = v'' - v := by omega
  rw [h1, h2]

/-- Last in, first out, each in its own colour, for every gap g under W; the gap comes back as W - g. -/
theorem last_in_first_out (W v1 v2 e1 e2 : Int) (_h1 : v1 < v2) (h2 : v2 - v1 < W) :
    (waits W ((v1, e1), (v2, e2))).2.1 < (waits W ((v1, e1), (v2, e2))).1.1 ∧
    (waits W ((v1, e1), (v2, e2))).1.1 - (waits W ((v1, e1), (v2, e2))).2.1 = W - (v2 - v1) ∧
    (waits W ((v1, e1), (v2, e2))).1.2 = e1 ∧ (waits W ((v1, e1), (v2, e2))).2.2 = e2 := by
  simp only [waits]; refine ⟨?_, ?_, trivial, trivial⟩ <;> omega

/-- The same for three layers: waits 2W, W, 0. -/
theorem three_layers (W v1 v2 v3 : Int) (h : v2 - v1 < W) (h' : v3 - v2 < W) :
    v3 < v2 + W ∧ v2 + W < v1 + 2 * W := by omega

/-- But no wait does it for every gap: there is always a flash so slow that it keeps its order. -/
theorem no_wait_for_every_gap (W : Int) : ∃ v1 v2 : Int, v1 < v2 ∧ ¬ v2 < v1 + W := by
  rcases Int.le_total 0 W with h | h
  · exact ⟨0, W + 1, by omega, by omega⟩
  · exact ⟨0, 1, by omega, by omega⟩

/-- And the film itself, with the same gap, turns the area round: no lawful sum (theirs, found again). -/
theorem film_turns_area (v e v' e' : Int) : area (-v) e (-v') e' = -(area v e v' e') := by
  unfold area; simp only [Int.neg_mul, Int.mul_neg]; omega

/-- m + 1 unlike numbers don't fit under m. -/
theorem no_room : ∀ (m : Nat) (g : Nat → Nat), (∀ i j, g i = g j → i = j) → ¬ ∀ i, i ≤ m → g i < m := by
  intro m; induction m with
  | zero => intro g _ h; exact absurd (h 0 (Nat.le_refl 0)) (Nat.not_lt_zero _)
  | succ m ih =>
    intro g inj h
    by_cases hk : ∃ i, i ≤ m ∧ g i = m
    · obtain ⟨i0, hi0, e0⟩ := hk
      apply ih (fun i => if i = i0 then g (m + 1) else if i = m + 1 then g i0 else g i)
      · have u : m + 1 ≠ i0 := by omega
        intro i j e
        by_cases a : i = i0
        · by_cases b : j = i0
          · omega
          · by_cases d : j = m + 1
            · simp only [a, d, u, if_true, if_false] at e; have := inj _ _ e; omega
            · simp only [a, b, d, if_true, if_false] at e; have := inj _ _ e; omega
        · by_cases c : i = m + 1
          · by_cases b : j = i0
            · simp only [b, c, u, if_true, if_false] at e; have := inj _ _ e; omega
            · by_cases d : j = m + 1
              · omega
              · simp only [b, c, d, u, if_true, if_false] at e; have := inj _ _ e; omega
          · by_cases b : j = i0
            · simp only [a, b, c, if_true, if_false] at e; have := inj _ _ e; omega
            · by_cases d : j = m + 1
              · simp only [a, c, d, u, if_true, if_false] at e; have := inj _ _ e; omega
              · simp only [a, b, c, d, if_false] at e; exact inj _ _ e
      · intro i hi
        by_cases a : i = i0
        · simp only [a, if_true]
          have h1 := h (m + 1) (Nat.le_refl _)
          have h2 : g (m + 1) ≠ m := fun e => by have := inj _ _ (e.trans e0.symm); omega
          omega
        · have c : i ≠ m + 1 := by omega
          simp only [a, c, if_false]
          have h1 := h i (by omega)
          have h2 : g i ≠ m := fun e => a (inj _ _ (e.trans e0.symm))
          omega
    · apply ih g inj
      intro i hi
      have h1 := h i (by omega)
      have h2 : g i ≠ m := fun e => hk ⟨i, hi, e⟩
      omega

/-- Finite room: if nothing is lost tick by tick, what passes through unlike states can't stay in a hole of m states.
    `at_tick i` is the state's number at tick i, under m while it is inside. No order, no turn as one is asked. -/
theorem finite_room_gives_it_back (m : Nat) (at_tick : Nat → Nat) (unlike : ∀ i j, at_tick i = at_tick j → i = j) :
    ∃ i, i ≤ m ∧ m ≤ at_tick i := by
  refine Classical.byContradiction fun h => no_room m at_tick unlike fun i hi => ?_
  exact Nat.lt_of_not_le fun c => h ⟨i, hi, c⟩

/-- On one wave: gravity x^2 times as strong, the same weight read as E/x. A wide hole's room, G E^2, is the same. -/
theorem same_room_on_one_wave (G x En : Nat) : G * (En * x) ^ 2 = (G * x ^ 2) * En ^ 2 := by
  rw [Nat.mul_pow, Nat.mul_assoc, Nat.mul_comm (x ^ 2)]

/-- The law's one number in five and in four directions: width^2 x (weight's share)^3 / pull (times pi^3 / S^3). -/
theorem one_number : 4 * 27 * (4 * 8) = 27 * 2 * 64 := by decide

end CheckWayOut1000
