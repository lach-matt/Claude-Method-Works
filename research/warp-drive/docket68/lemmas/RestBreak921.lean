/- RestBreak921.lean -- item 921, BREAK: the steps that are only algebra or order (Lean 4 core, whole numbers).
   A part is (weight + push along our sky, turning squared), each already times clock rate x ruler^3 x room. -/

def sumW : List (Int × Int) → Int
  | [] => 0
  | p :: ps => p.1 + sumW ps

def sumT : List (Int × Int) → Int
  | [] => 0
  | p :: ps => p.2 + sumT ps

theorem sumW_nonneg : ∀ l : List (Int × Int), (∀ p ∈ l, 0 ≤ p.1) → 0 ≤ sumW l
  | [], _ => by simp [sumW]
  | p :: ps, h => by
      have h1 := h p (by simp)
      have h2 := sumW_nonneg ps (fun q hq => h q (by simp [hq]))
      simp only [sumW]; omega

theorem parts_nought : ∀ l : List (Int × Int), (∀ p ∈ l, 0 ≤ p.1) → sumW l = 0 → ∀ p ∈ l, p.1 = 0
  | [], _, _ => by simp
  | p :: ps, h, hs => by
      have h1 := h p (by simp)
      have h2 := sumW_nonneg ps (fun q hq => h q (by simp [hq]))
      simp only [sumW] at hs
      intro q hq
      cases List.mem_cons.mp hq with
      | inl e => rw [e]; omega
      | inr e => exact parts_nought ps (fun r hr => h r (by simp [hr])) (by omega) q e

theorem turnless : ∀ l : List (Int × Int), (∀ p ∈ l, p.2 = 0) → sumT l = 0
  | [], _ => by simp [sumT]
  | p :: ps, h => by
      have h1 := h p (by simp)
      have h2 := turnless ps (fun q hq => h q (by simp [hq]))
      simp only [sumT]; omega

/-- flat, even sky, nothing changes, nothing below nought, nothing left at the ends, no turning: no weight anywhere. -/
theorem rest_has_no_weight (l : List (Int × Int)) (law : sumW l = sumT l)
    (nob : ∀ p ∈ l, 0 ≤ p.1) (still : ∀ p ∈ l, p.2 = 0) : ∀ p ∈ l, p.1 = 0 :=
  parts_nought l nob (by rw [law]; exact turnless l still)

/-- and where there is weight, something turns. -/
theorem weight_turns (l : List (Int × Int)) (law : sumW l = sumT l)
    (nob : ∀ p ∈ l, 0 ≤ p.1) (w : ∃ p ∈ l, p.1 ≠ 0) : ¬ ∀ p ∈ l, p.2 = 0 := by
  intro still
  obtain ⟨p, hp, hw⟩ := w
  exact hw (rest_has_no_weight l law nob still p hp)

/-- the tie at one spot of a moment of rest: flat room there, so the energies there add up to nought. -/
theorem flat_pays_nothing (room energy : Int) (tie : room = 2 * energy) (flat : room = 0) : energy = 0 := by
  omega

/-- stretching a round ball of a field that is its own charge, n ways of space: (4 - n) F = 2 C. -/
theorem no_ball (n F C : Int) (hF : 0 ≤ F) (hC : 0 ≤ C) (st : (4 - n) * F = 2 * C) (hn : 5 ≤ n) :
    F = 0 ∧ C = 0 := by
  have h : (4 - n) * F ≤ (-1) * F := Int.mul_le_mul_of_nonneg_right (by omega) hF
  omega

/-- a closed whole at rest: the pull summed is the constant's share; what pulls asks for a constant above nought. -/
theorem constant_pays (pull room L : Int) (sum : pull = 2 * L * room) (hr : 0 < room) (hp : 0 < pull) : 0 < L := by
  cases Int.lt_or_le 0 L with
  | inl h => exact h
  | inr h =>
      have : 2 * L * room ≤ 0 * room := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      omega
