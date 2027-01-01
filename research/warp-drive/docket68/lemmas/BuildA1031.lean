/- Item 1031, builder A. Core Lean, no library. Whole numbers stand for amounts in a small enough unit. -/
/-- KEPT: with growth doubling at each step down, every bound is passed from some depth on, and stays passed. -/
theorem kept_passes (h lim : Nat) (hh : 0 < h) : ∃ e0, ∀ e, e0 ≤ e → lim < h * 2 ^ e :=
  ⟨lim, fun e he =>
    calc lim < 2 ^ lim := Nat.lt_two_pow_self
      _ ≤ 2 ^ e := Nat.pow_le_pow_right (by decide) he
      _ = 1 * 2 ^ e := (Nat.one_mul _).symm
      _ ≤ h * 2 ^ e := Nat.mul_le_mul_right _ hh⟩
/-- LOOSE: where growth is the sheet's own, one bound met is met at every depth. -/
theorem loose_never (grow : Nat → Nat) (own lim : Nat) (l : ∀ e, grow e = own) (ok : own ≤ lim) : ∀ e, grow e ≤ lim :=
  fun e => by rw [l e]; exact ok
/-- So depth alone gives no verdict: one depth, both answers. -/
theorem depth_alone (e lim : Nat) : (∃ g : Nat → Nat, g e ≤ lim) ∧ (∃ g : Nat → Nat, lim < g e) :=
  ⟨⟨fun _ => 0, Nat.zero_le _⟩, ⟨fun _ => lim + 1, Nat.lt_succ_self _⟩⟩
/-- The record's two-slope law and mine are one: with room V = aR - b, 3b + aR = 4b + V (both over 3bV). -/
theorem one_law (b aR V : Int) (room : V = aR - b) : 3 * b + aR = 4 * b + V := by omega
/-- A thinner thing bears what a wider one bears: growth. -/
theorem thinner_growth (w w' h v : Nat) (ok : w * h ≤ v) (t : w' ≤ w) : w' * h ≤ v :=
  Nat.le_trans (Nat.mul_le_mul_right h t) ok
/-- And its own weight (width squared times gravity). -/
theorem thinner_weight (w w' g s : Nat) (ok : w * w * g ≤ s) (t : w' ≤ w) : w' * w' * g ≤ s :=
  Nat.le_trans (Nat.mul_le_mul_right g (Nat.mul_le_mul t t)) ok
/-- No least gravity: what its own weight leaves standing stands at every weaker gravity. -/
theorem no_least_gravity (w g g' s : Nat) (ok : w * w * g ≤ s) (t : g' ≤ g) : w * w * g' ≤ s :=
  Nat.le_trans (Nat.mul_le_mul_left _ t) ok
