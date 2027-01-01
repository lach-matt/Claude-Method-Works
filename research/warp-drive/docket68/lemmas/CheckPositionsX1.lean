/- Item 1031, second reader X1. Core Lean, no library. Sizes are whole numbers in a small enough unit, time in steps. -/
/-- MET: our sky's size begins under a sheet's fixed size, ends at or over it, and grows by one unit a step at the most.
    Then there was a step at which both were equal: our plane met that sheet. -/
theorem met (u : Nat → Nat) (size : Nat) (small : u 0 ≤ size) (step : ∀ t, u (t + 1) ≤ u t + 1) :
    ∀ now, size ≤ u now → ∃ t, t ≤ now ∧ u t = size
  | 0, h => ⟨0, Nat.le_refl 0, Nat.le_antisymm small h⟩
  | n + 1, h => by
    by_cases c : size ≤ u n
    · exact (met u size small step n c).elim fun t ht => ⟨t, Nat.le_succ_of_le ht.1, ht.2⟩
    · exact ⟨n + 1, Nat.le_refl _, by have := step n; omega⟩
/-- own time is size added up over light's way -/
def own (size : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => own size n + size n
/-- OWN TIME: a sheet that was never wider than it is now has had no more own time than light's way times that width. -/
theorem own_time (size : Nat → Nat) (now : Nat) (w : ∀ t, size t ≤ now) : ∀ way, own size way ≤ way * now
  | 0 => by simp [own]
  | n + 1 => by have := own_time size now w n; have := w n; rw [own, Nat.succ_mul]; omega
/-- and never more than we have had, for it always lay under us -/
theorem under_us (a u : Nat → Nat) (under : ∀ t, a t ≤ u t) : ∀ way, own a way ≤ own u way
  | 0 => Nat.le_refl _
  | n + 1 => by have := under_us a u under n; have := under n; simp only [own]; omega
/-- LIT: bend k on the way, 3k past the sheet (its push is then ours, 2k): the pull 2k₂ / 3(k₂ − k₁) is just one. -/
theorem lit_pull (k : Nat) : 2 * (3 * k) = 3 * (3 * k - k) ∧ 3 * k - k = 2 * k := by omega
/-- half push: bend 2k past it, the pull is four thirds -/
theorem half_pull (k : Nat) : 3 * (2 * (2 * k)) = 4 * (3 * (2 * k - k)) := by omega
/-- and for any push above nought the pull is two thirds of ours or more -/
theorem least_pull (k₁ k₂ : Nat) (_h : k₁ < k₂) : 2 * (k₂ - k₁) ≤ 2 * k₂ := by omega
/-- One depth, all three answers: kept, begun with us, laid later. So a no that names a depth alone isn't one. -/
theorem depth_says_nothing (lim : Nat) : ∃ kept begun later : Nat, lim < kept ∧ lim < begun ∧ later ≤ lim :=
  ⟨lim + 2, lim + 1, 0, by omega, by omega, Nat.zero_le _⟩
