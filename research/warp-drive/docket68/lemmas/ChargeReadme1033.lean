/- Item 1033, last part: the short proofs behind CHARGEREADME-1033.md. Lean core only. Each statement says no more than its words. -/
namespace ChargeReadme1033

/-- Light and charge on lines: box P = -(L F), box p = g F (program, z05). Then g P + L p is a free wave, whatever F does. -/
theorem joint_wave_is_free (g L F : Int) : g * (-(L * F)) + L * (g * F) = 0 := by
  rw [Int.mul_neg, Int.mul_left_comm g L F]; exact Int.add_left_neg _

/-- The other one, P - g p, has the wall L + g². -/
theorem other_wave_is_walled (g L F : Int) : -(L * F) - g * (g * F) = -((L + g * g) * F) := by
  rw [Int.add_mul, Int.neg_add, Int.mul_assoc]; rfl

/-- For the sum of charge over the whole ball (L = 0) the free one carries no charge: g P + 0 p is g P. -/
theorem net_charge_has_only_the_walled (g P p : Int) : g * P + 0 * p = g * P := by
  rw [Int.zero_mul, Int.add_zero]

/-- A file of one sign is never in balance. -/
theorem one_sign_never_balances : ∀ l : List Nat, l ≠ [] → (∀ q ∈ l, 0 < q) → 0 < l.sum
  | [], h, _ => absurd rfl h
  | q :: l, _, h => by
    have := h q (List.mem_cons_self ..)
    rw [List.sum_cons]; omega

/-- As long as every step keeps each sheet's own charge, no count of steps brings any over. -/
theorem a_street_brings_no_charge {State : Type} (there : State → Int) (steps : List (State → State))
    (keeps : ∀ f ∈ steps, ∀ s, there (f s) = there s) (s : State) : there (steps.foldl (fun x f => f x) s) = there s := by
  induction steps generalizing s with
  | nil => rfl
  | cons f fs ih =>
    rw [List.foldl_cons, ih (fun g hg => keeps g (List.mem_cons_of_mem _ hg)), keeps f (List.mem_cons_self ..)]

/-- The coin with no hill: its push equals its weight where (d-p)(d+p) = p(d+p), p/d the first colour. Then p/d = 1/2. -/
theorem first_colour_is_half (p d : Int) (h : 0 < d + p) (e : (d - p) * (d + p) = p * (d + p)) : d = 2 * p := by
  have := Int.eq_of_mul_eq_mul_right (Int.ne_of_gt h) e; omega

/-- A hole that gives off on more lanes than it is fed by has to be fed hotter. -/
theorem fewer_lanes_hotter (g G x y : Nat) (hy : 0 < y) (hg : g < G) (e : g * (x * x) = G * (y * y)) : y < x := by
  apply Nat.lt_of_not_le; intro h
  have a : g * (x * x) ≤ g * (y * y) := Nat.mul_le_mul_left g (Nat.mul_le_mul h h)
  have b : g * (y * y) < G * (y * y) := Nat.mul_lt_mul_of_pos_right hg (Nat.mul_pos hy hy)
  omega

end ChargeReadme1033
