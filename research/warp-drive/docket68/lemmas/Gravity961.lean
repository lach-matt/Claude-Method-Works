/- Gravity961.lean -- item 961, direction A: the algebra of what gravity alone asks of every sheet.  Lean 4 core only. -/

/-- Three rooms on a line, slopes rising (every sheet pushes outward), one constant (slope squared) in all: impossible.
    So with one constant a line has one sheet. -/
theorem one_sheet_a_line (p q r : Int) (h1 : p < q) (h2 : q < r) (e1 : p * p = q * q) (e2 : q * q = r * r) : False := by
  have a : (q - p) * (q + p) = 0 := by grind
  have b : (r - q) * (r + q) = 0 := by grind
  rcases Int.mul_eq_zero.mp a with h | h <;> rcases Int.mul_eq_zero.mp b with k | k <;> omega

/-- A further sheet with turn j on the slope s costs j (2 s + j) of the constant: more, whenever s is not below
    nought. -/
theorem the_step (s j : Int) (hs : 0 ≤ s) (hj : 0 < j) :
    (s + j) * (s + j) - s * s = j * (2 * s + j) ∧ 0 < (s + j) * (s + j) - s * s := by
  have e : (s + j) * (s + j) - s * s = j * (2 * s + j) := by grind
  exact ⟨e, by rw [e]; exact Int.mul_pos hj (by omega)⟩

/-- If the constant has a lowest value (nothing below nought once it is counted out), slopes can't rise for ever:
    after n further turns of at least one unit the slope is at least n, so n is under any bound B on it. -/
theorem the_row_ends (s : Nat → Int) (h0 : 0 ≤ s 0) (up : ∀ n, s n + 1 ≤ s (n + 1)) (B : Nat)
    (low : ∀ n, s n ≤ B) : False := by
  have g : ∀ n : Nat, (n : Int) ≤ s n := by
    intro n
    induction n with
    | zero => exact h0
    | succ n ih => have := up n; omega
  have a := g (B + 1)
  have b := low (B + 1)
  omega

/-- Four sheets with half turns v1..v4; g12.. their products, two by two.  If the rooms' constants don't hang on the
    side one is on, every product is nought: right angles.  The four sizes stay free (they don't appear). -/
theorem right_angles (g12 g13 g14 g23 g24 g34 : Int)
    (h : ∀ a b c d : Int, (a = 1 ∨ a = -1) → (b = 1 ∨ b = -1) → (c = 1 ∨ c = -1) → (d = 1 ∨ d = -1) →
      a * b * g12 + a * c * g13 + a * d * g14 + b * c * g23 + b * d * g24 + c * d * g34 =
        g12 + g13 + g14 + g23 + g24 + g34) :
    g12 = 0 ∧ g13 = 0 ∧ g14 = 0 ∧ g23 = 0 ∧ g24 = 0 ∧ g34 = 0 := by
  have h1 := h (-1) 1 1 1 (by simp) (by simp) (by simp) (by simp)
  have h2 := h 1 (-1) 1 1 (by simp) (by simp) (by simp) (by simp)
  have h3 := h 1 1 (-1) 1 (by simp) (by simp) (by simp) (by simp)
  have h4 := h 1 1 1 (-1) (by simp) (by simp) (by simp) (by simp)
  have h5 := h (-1) (-1) 1 1 (by simp) (by simp) (by simp) (by simp)
  have h6 := h (-1) 1 (-1) 1 (by simp) (by simp) (by simp) (by simp)
  have h7 := h (-1) 1 1 (-1) (by simp) (by simp) (by simp) (by simp)
  simp at h1 h2 h3 h4 h5 h6 h7
  omega

/-- Lines of a form with p hidden legs: the largest (weight + push), L, is at most the sum over p.  On a lone sheet the
    largest is the whole sum.  So with two legs or more there are none. -/
theorem no_lines_on_a_lone_sheet (p L sum : Nat) (hp : 2 ≤ p) (form : p * L ≤ sum) (lone : L = sum) : sum = 0 := by
  have : 2 * L ≤ p * L := Nat.mul_le_mul_right L hp
  omega

/-- Two kinds of matter, neither below nought, that add to nought in a direction are both nought there. -/
theorem both_nought (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x + y = 0) : x = 0 ∧ y = 0 := by omega

/-- Light over a chain of spots with strengths e.  Where no strength is nought and no unrest costs anything, light is
    alike at all of them: one light for all places. -/
theorem one_light (e : Nat → Nat) (A : Nat → Int) (pos : ∀ n, 0 < e n)
    (free : ∀ n, (e n : Int) * ((A (n + 1) - A n) * (A (n + 1) - A n)) = 0) : ∀ n, A n = A 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    have p := pos n
    rcases Int.mul_eq_zero.mp (free n) with h | h
    · omega
    · rcases Int.mul_eq_zero.mp h with h | h <;> omega

/-- Each doubling of the way out adds at least c > 0 to light's sum: so it passes every bound. -/
theorem no_sum_for_light (S : Nat → Nat) (c : Nat) (hc : 0 < c) (add : ∀ n, S n + c ≤ S (n + 1)) :
    ∀ B, ∃ n, B ≤ S n := by
  intro B
  refine ⟨B, ?_⟩
  induction B with
  | zero => exact Nat.zero_le _
  | succ B ih => have := add B; omega
