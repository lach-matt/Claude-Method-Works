/-
Check16b.lean: the algebra behind section 1 of CHECK-BULK16-908.md (Lean 4, core only).
R: tables, any things that add and multiply and needn't trade places.  Y, Y': two spots, J, K: partners, z: a letter.
-/
open Lean.Grind
namespace Check16b
universe u
variable {R : Type u} [Ring R]

/-- a spot and a partner make a parting -/
theorem parting (J Y : R) (hJ : J * J = -1) (hY : Y * Y = -1) (c : J * Y = Y * J) : (J * Y) * (J * Y) = 1 := by
  have : (J * Y) * (J * Y) = (J * J) * (Y * Y) := by
    calc (J * Y) * (J * Y) = J * (Y * J) * Y := by grind
      _ = J * (J * Y) * Y := by rw [c]
      _ = (J * J) * (Y * Y) := by grind
  rw [this, hJ, hY]; grind

theorem neg_one_neg (x : R) : x = -(-1 * x) := by grind

/-- a letter on a spot: Y z = -(J z) -/
theorem on_spot (J Y z : R) (hJ : J * J = -1) (h : (J * Y) * z = z) : Y * z = -(J * z) := by
  have h1 : J * ((J * Y) * z) = J * z := by rw [h]
  rw [Semiring.mul_assoc J Y z, ← Semiring.mul_assoc J J (Y * z), hJ] at h1
  rw [← h1]; exact neg_one_neg (Y * z)

/-- ONE partner for both spots: a letter on both is wiped out by the gap, and so by the gap's square -/
theorem shared_is_light (J Y Y' z : R) (hJ : J * J = -1) (h : (J * Y) * z = z) (h' : (J * Y') * z = z) :
    ((Y - Y') * (Y - Y')) * z = 0 := by
  have a := on_spot J Y z hJ h
  have b := on_spot J Y' z hJ h'
  have c : (Y - Y') * z = 0 := by
    have : (Y - Y') * z = Y * z - Y' * z := by grind
    rw [this, a, b]; grind
  have : ((Y - Y') * (Y - Y')) * z = (Y - Y') * ((Y - Y') * z) := by grind
  rw [this, c]; grind

/-- unlike partners: a letter on both asks y.y' = 0, a quarter round, and not that light joins them -/
theorem unlike_partners (J K Y Y' z : R) (hJ : J * J = -1) (hK : K * K = -1) (jk : J * K = -(K * J))
    (cK : K * Y = Y * K) (cJ : J * Y' = Y' * J) (h : (J * Y) * z = z) (h' : (K * Y') * z = z) :
    (Y * Y' + Y' * Y) * z = 0 := by
  have a := on_spot J Y z hJ h
  have b := on_spot K Y' z hK h'
  have e1 : Y * (Y' * z) = K * (J * z) := by
    calc Y * (Y' * z) = Y * (-(K * z)) := by rw [b]
      _ = -((Y * K) * z) := by grind
      _ = -((K * Y) * z) := by rw [cK]
      _ = -(K * (Y * z)) := by grind
      _ = -(K * (-(J * z))) := by rw [a]
      _ = K * (J * z) := by grind
  have e2 : Y' * (Y * z) = J * (K * z) := by
    calc Y' * (Y * z) = Y' * (-(J * z)) := by rw [a]
      _ = -((Y' * J) * z) := by grind
      _ = -((J * Y') * z) := by rw [cJ]
      _ = -(J * (Y' * z)) := by grind
      _ = -(J * (-(K * z))) := by rw [b]
      _ = J * (K * z) := by grind
  have e3 : (Y * Y' + Y' * Y) * z = Y * (Y' * z) + Y' * (Y * z) := by grind
  have e4 : J * (K * z) = -(K * (J * z)) := by
    calc J * (K * z) = (J * K) * z := by grind
      _ = (-(K * J)) * z := by rw [jk]
      _ = -(K * (J * z)) := by grind
  rw [e3, e1, e2, e4]; grind

/-- the address: what the totals of two parts ask of a share T is X T = T X; moved by g on one part (T' = g T), the same
totals are nought only if X keeps g too -/
theorem address (X T g : R) (tie : X * T = T * X) (Ti : R) (inv : T * Ti = 1) (tie' : X * (g * T) = (g * T) * X) :
    X * g = g * X := by
  have h : (X * g) * T = (g * X) * T := by
    calc (X * g) * T = X * (g * T) := Semiring.mul_assoc X g T
      _ = (g * T) * X := tie'
      _ = g * (T * X) := Semiring.mul_assoc g T X
      _ = g * (X * T) := by rw [tie]
      _ = (g * X) * T := (Semiring.mul_assoc g X T).symm
  have h' : ((X * g) * T) * Ti = ((g * X) * T) * Ti := by rw [h]
  rw [Semiring.mul_assoc (X * g) T Ti, Semiring.mul_assoc (g * X) T Ti, inv, Semiring.mul_one, Semiring.mul_one] at h'
  exact h'

/-- weights of a true state: rungs that all weigh the same, with all sums held under B, weigh nought -/
def total (w : Nat → Nat) : Nat → Nat | 0 => 0 | n + 1 => total w n + w n
theorem no_true_state (w : Nat → Nat) (B : Nat) (alike : ∀ n, w (n + 1) = w n) (true_state : ∀ n, total w n ≤ B) :
    ∀ n, w n = 0 := by
  have c : ∀ n, w n = w 0 := by
    intro n; induction n with
    | zero => rfl
    | succ k ih => rw [alike, ih]
  have t : ∀ n, total w n = n * w 0 := by
    intro n; induction n with
    | zero => simp [total]
    | succ k ih => simp [total, ih, c k, Nat.succ_mul]
  have z : w 0 = 0 := by
    have h := true_state (B + 1)
    rw [t] at h
    rcases Nat.eq_zero_or_pos (w 0) with h0 | h0
    · exact h0
    · have : (B + 1) * 1 ≤ (B + 1) * w 0 := Nat.mul_le_mul_left _ h0
      omega
  intro n; rw [c, z]

end Check16b
#print axioms Check16b.unlike_partners
#print axioms Check16b.shared_is_light
#print axioms Check16b.address
#print axioms Check16b.no_true_state
