/- KEEPER-1042: why lines in empty space never keep themselves (item 1042).  Core Lean, no library.
   Second reader: `CHECK-KEEPER-1042.md`; its corrections are worked in (words only; two lines more stand in `CheckKeeper1042.lean`:
   on a sudden step the push stays flat, and a field from far is a field with no net line and no current near).
   B: how dense the lines are.  e B: what they weigh.  H B: the slope of e, what one more line costs.
   push = B * H B - e B: how hard the bundle pushes sideways.  Whole numbers stand for amounts in any small unit. -/

def push (e H : Int → Int) (B : Int) : Int := B * H B - e B

/-- A law of weight that bends upward: no value lies under a touching line.  (A mix of two regions side by side is allowed,
    so the least weight for a given mean is always such a law.)  No lines weigh nothing. -/
structure Law (e H : Int → Int) : Prop where
  touch : ∀ A B, e B + H B * (A - B) ≤ e A
  none : e 0 = 0

/-- Lines push sideways or not at all; they never draw together, whatever state space is in. -/
theorem never_draws (e H : Int → Int) (h : Law e H) (B : Int) : 0 ≤ push e H B := by
  have t := h.touch 0 B
  have z := h.none
  have m : H B * (0 - B) = -(B * H B) := by rw [Int.zero_sub, Int.mul_neg, Int.mul_comm]
  unfold push
  rw [m, z] at t
  omega

/-- Denser lines cost at least as much apiece. -/
theorem slope_grows (e H : Int → Int) (h : Law e H) (B₁ B₂ : Int) (lt : B₁ < B₂) : H B₁ ≤ H B₂ := by
  have a := h.touch B₁ B₂
  have b := h.touch B₂ B₁
  have k : H B₁ * (B₂ - B₁) ≤ H B₂ * (B₂ - B₁) := by
    have s : H B₂ * (B₁ - B₂) = -(H B₂ * (B₂ - B₁)) := by rw [← Int.mul_neg]; congr 1; omega
    omega
  exact Int.le_of_mul_le_mul_right k (by omega)

/-- And they push at least as hard: a new state that sets in at some density never lowers the push under what it was there. -/
theorem push_never_falls (e H : Int → Int) (h : Law e H) (B₁ B₂ : Int) (p : 0 ≤ B₁) (le : B₁ ≤ B₂) :
    push e H B₁ ≤ push e H B₂ := by
  rcases Int.lt_or_eq_of_le le with lt | eq
  · have a := h.touch B₁ B₂
    have g := Int.mul_le_mul_of_nonneg_left (slope_grows e H h B₁ B₂ lt) p
    have s : H B₂ * (B₁ - B₂) = B₁ * H B₂ - B₂ * H B₂ := by rw [Int.mul_sub, Int.mul_comm, Int.mul_comm (H B₂) B₂]
    unfold push
    omega
  · rw [eq]; exact Int.le_refl _

/-- The only bundle that keeps itself: if it has no push, no thinner bundle is cheaper by the line. -/
theorem self_kept_is_a_string (e H : Int → Int) (h : Law e H) (B : Int) (still : push e H B = 0) (B₁ : Int) :
    H B * B₁ ≤ e B₁ := by
  have t := h.touch B₁ B
  have s : H B * (B₁ - B) = H B * B₁ - B * H B := by rw [Int.mul_sub, Int.mul_comm (H B) B]
  unfold push at still
  omega

/-- Light's own lines are cheaper by the line the thinner they lie, so they always push. -/
theorem light_pushes (e H : Int → Int) (h : Law e H) (B B₁ : Int) (thin : e B₁ < H B * B₁) : 0 < push e H B := by
  have a := never_draws e H h B
  rcases Int.lt_or_eq_of_le a with lt | eq
  · exact lt
  · have := self_kept_is_a_string e H h B eq.symm B₁
    omega

/-- If the sum over space of amounts that are never below nought is nought, each of them is: no net line, no current put in,
    none reaching in from far, then no field. -/
theorem no_source_no_field (l : List Nat) : l.sum = 0 → ∀ x ∈ l, x = 0 := by
  induction l with
  | nil => intro _ x hx; cases hx
  | cons a t ih =>
    intro h x hx
    rw [List.sum_cons] at h
    rcases List.mem_cons.mp hx with e | m
    · omega
    · exact ih (by omega) x m

/-- Clause (K) on any of three roads: lines, the bend, or a string. -/
theorem any_road (loaded heavy tight thread stays : Prop) (a : loaded → heavy → stays) (b : tight → stays)
    (c : thread → stays) : (loaded ∧ heavy) ∨ tight ∨ thread → stays :=
  fun h => h.elim (fun x => a x.1 x.2) (fun y => y.elim b c)

/-- The law isn't empty: plain light's, in units of a half. -/
theorem plain_light : Law (fun B => B * B) (fun B => 2 * B) where
  touch A B := by
    have k : 0 ≤ (A - B) * (A - B) := by
      rcases Int.le_total 0 (A - B) with p | n
      · exact Int.mul_nonneg p p
      · exact Int.mul_nonneg_of_nonpos_of_nonpos n n
    have x : (A - B) * (A - B) = A * A - B * A - (A * B - B * B) := by rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have y : 2 * B * (A - B) = 2 * (B * A) - 2 * (B * B) := by rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
    have c := Int.mul_comm A B
    show B * B + 2 * B * (A - B) ≤ A * A
    omega
  none := by show (0 : Int) * 0 = 0; rfl
