/-
CheckSheetlight998: the short proofs of CHECK-SHEETLIGHT-998.md, in core Lean only (no Mathlib).
Lengths are whole numbers of any unit, so every statement holds in any fineness.  c: the ball's radius on our sheet;
g: the front's radius there; e: G5 E in the same unit squared.
-/
namespace CheckSheetlight998

/-- 1. Off the sheet the trap is the front r = c - |w|: slope s = -1 or 1, no bend (k = 0).  Its outward light spreads by
    (1 - s*s)/r - k, told here times r: nought. -/
theorem spread_nought (s r k : Int) (hs : s = 1 ∨ s = -1) (hk : k = 0) : (1 - s * s) - r * k = 0 := by
  rcases hs with h | h <;> subst h <;> subst hk <;> simp

/-- 2. At the rim the corner is 2 and the flash bends by 2 e/c^2: they make up for each other just when c^2 = e. -/
theorem rim (c e : Int) : 2 * (c * c) - 2 * e = 0 ↔ c * c = e := by omega

/-- 3. Light that isn't even: if the way through a spot brings at least what the trap was made for (c^2 = e' <= e), its
    outward light still doesn't spread there. -/
theorem uneven_still_trapped (c e e' : Int) (h : c * c = e') (he : e' ≤ e) : 2 * (c * c) - 2 * e ≤ 0 := by omega

/-- 4. Room only grows outward along the front: a face outside the trap is at least as large, spot by spot. -/
theorem front_grows (g h : Nat) (hg : g ≤ h) : g * g ≤ h * h := Nat.mul_le_mul hg hg

/-- 5. The clap, to first order.  On the in/out way the light's pull is m(t/w)/w^2.  Its three second slopes, each times
    w^4, with a = m, b = s m', d = s^2 m'': they add up to 2 m, and every slope of m drops out. -/
theorem clap_is_local (a b d : Int) :
    (6 * a + 6 * b + d) + (2 * a + 4 * b + d) - 2 * (3 * a + 5 * b + d) = 2 * a := by omega

/-- 6. Lobes.  U 0 = 1, U 1 = 2x, U (l+2) = 2x U (l+1) - U l is the swing with l lobes.  Straight in along one way (x = 1)
    it is l + 1 ... -/
def U (x : Int) : Nat → Int
  | 0 => 1
  | 1 => 2 * x
  | l + 2 => 2 * x * U x (l + 1) - U x l

theorem U_pole : ∀ l : Nat, U 1 l = l + 1 ∧ U 1 (l + 1) = l + 2
  | 0 => by simp [U]
  | l + 1 => by
      have h := U_pole l
      refine ⟨by rw [h.2]; push_cast; omega, ?_⟩
      show 2 * 1 * U 1 (l + 1) - U 1 l = _
      rw [h.1, h.2]; push_cast; omega

/-- ... and on the sheet (x = 0) it is 1 or -1 for an even count of lobes and nought for an odd one. -/
theorem U_sheet : ∀ k : Nat, (U 0 (2 * k) = 1 ∨ U 0 (2 * k) = -1) ∧ U 0 (2 * k + 1) = 0
  | 0 => by simp [U]
  | k + 1 => by
      have h := U_sheet k
      have e1 : U 0 (2 * (k + 1)) = 2 * 0 * U 0 (2 * k + 1) - U 0 (2 * k) := rfl
      have e2 : U 0 (2 * (k + 1) + 1) = 2 * 0 * U 0 (2 * k + 2) - U 0 (2 * k + 1) := rfl
      constructor
      · rw [e1]; rcases h.1 with h1 | h1 <;> rw [h1] <;> simp
      · rw [e2, h.2]; simp

/-- 7. Light that keeps to the sheet has no push in or out, however uneven it is: each grain's part that way is nought. -/
theorem no_push_in_or_out (p : List Int) (h : ∀ x ∈ p, x = 0) : p.sum = 0 := by
  induction p with
  | nil => rfl
  | cons a t ih => simp [h a (by simp), ih (fun x hx => h x (by simp [hx]))]

end CheckSheetlight998
