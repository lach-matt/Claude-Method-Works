/-! Item 1054, folder W. Whole numbers behind three statements of the page; Lean core only. -/

/-- A hill smooth in its valley lets a no-bounce well near its edge only as e^(-edge n s): 2k = n * edge.
    With 0 < k <= edge, n is 1 or 2: two shells at the most. -/
theorem smooth_two (k e n : Nat) (hk : 0 < k) (hke : k ≤ e) (h : 2 * k = n * e) : n = 1 ∨ n = 2 := by
  match n, h with
  | 0, h => omega
  | 1, _ => exact Or.inl rfl
  | 2, _ => exact Or.inr rfl
  | n + 3, h =>
    have h1 : (n + 3) * e = n * e + 3 * e := Nat.add_mul n 3 e
    omega

/-- Three unlike shells can't all obey it. -/
theorem no_three (a b c e : Nat) (_ : 0 < a) (h1 : a < b) (h2 : b < c) (hc : c ≤ e)
    (ha : 2 * a = e ∨ a = e) (hb : 2 * b = e ∨ b = e) : False := by omega

/-- Thin skin in four ways: set L is held iff its pull times radius passes 2(L+1); past 10 and up to 12 just L = 0..4. -/
theorem skin_five (g L : Nat) (h1 : 10 < g) (h2 : g ≤ 12) : 2 * (L + 1) < g ↔ L ≤ 4 := by omega

theorem sets_sum : 1 * 1 + 2 * 2 + 3 * 3 + 4 * 4 + 5 * 5 = 55 := by decide

/-- Fields that shut each other out: l(l+1) = 2b; for whole l, 10 < b <= 15 is l = 5 alone. -/
theorem five_ladder : ∀ l, l < 60 → (20 < l * (l + 1) ∧ l * (l + 1) ≤ 30 ↔ l = 5) := by decide
