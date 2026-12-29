/-  Item 968, F: the algebra under FIND-968-F.md (Lean core only, whole numbers for exact amounts). -/

/-- L004. Two sides with one and the same constant (a·a = b·b) and a sheet that pushes between them
    (a ≠ b): the slopes are opposite, so the sides are alike. -/
theorem sides_alike (a b : Int) (one_constant : a * a = b * b) (push : a ≠ b) : a = -b := by
  have h : (a - b) * (a + b) = 0 := by grind
  rcases Int.mul_eq_zero.mp h with h1 | h1 <;> omega

/-- L004. A closed field that ends where it began gives one constant on both sides, whatever its law is. -/
theorem closed_one_constant (V : Int → Int) (turn left right : Int)
    (closed : ∀ u, V (u + turn) = V u) (once : right = left + turn) : V right = V left := by
  rw [once]; exact closed left

/-- L003. A fading that is never below nought and is nought at the rest place has no first-order part there:
    with d(c) = p·c + q·c² + r·c³ near the rest place (c = ± 1/n), p has to be nought. -/
theorem double_nought (p q r : Int)
    (up : ∀ n : Int, 0 < n → 0 ≤ p * (n * n) + q * n + r)
    (dn : ∀ n : Int, 0 < n → 0 ≤ -(p * (n * n)) + q * n - r) : p = 0 := by
  -- take n = |q| + |r| + 1
  let n : Int := (q.natAbs : Int) + (r.natAbs : Int) + 1
  have hn : 0 < n := by show (0:Int) < (q.natAbs : Int) + (r.natAbs : Int) + 1; omega
  have h1 := up n hn
  have h2 := dn n hn
  have hq : q ≤ n - 1 := by show q ≤ (q.natAbs : Int) + (r.natAbs : Int) + 1 - 1; omega
  have hr1 : r ≤ n - 1 := by show r ≤ (q.natAbs : Int) + (r.natAbs : Int) + 1 - 1; omega
  have hr2 : -r ≤ n - 1 := by show -r ≤ (q.natAbs : Int) + (r.natAbs : Int) + 1 - 1; omega
  have hqn : q * n ≤ (n - 1) * n := Int.mul_le_mul_of_nonneg_right hq (Int.le_of_lt hn)
  have hs : (n - 1) * n + (n - 1) < n * n := by grind
  rcases Int.lt_trichotomy p 0 with hp | hp | hp
  · have : p * (n * n) ≤ -1 * (n * n) :=
      Int.mul_le_mul_of_nonneg_right (by omega) (Int.mul_nonneg (Int.le_of_lt hn) (Int.le_of_lt hn))
    omega
  · exact hp
  · have : 1 * (n * n) ≤ p * (n * n) :=
      Int.mul_le_mul_of_nonneg_right (by omega) (Int.mul_nonneg (Int.le_of_lt hn) (Int.le_of_lt hn))
    omega

/-- L003. The step under "cos² has the most": for weights v, w ≥ 0 a mean's square is at most the mean of the squares. -/
theorem mean_square (v w a b : Int) (hv : 0 ≤ v) (hw : 0 ≤ w) :
    (v * a + w * b) * (v * a + w * b) ≤ (v + w) * (v * (a * a) + w * (b * b)) := by
  have h : (v + w) * (v * (a * a) + w * (b * b)) - (v * a + w * b) * (v * a + w * b)
      = (v * w) * ((a - b) * (a - b)) := by grind
  have h2 : 0 ≤ (v * w) * ((a - b) * (a - b)) := by
    apply Int.mul_nonneg (Int.mul_nonneg hv hw)
    rcases Int.le_total 0 (a - b) with h3 | h3
    · exact Int.mul_nonneg h3 h3
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h3 h3
  omega

/-- L003, MB. K: the angle's slope, P: its law, H: the lines' own part, G: light's own slope across the plane.
    At rest K + G = P + H. The pull across the lines, K + P − G − H, is then 2P − 2G. -/
theorem across (K P G H : Int) (rest : K + G = P + H) : K + P - G - H = 2 * P - 2 * G := by omega
/-- Light alike at every depth (G = 0, any fading that goes by the field's value): never a push, so no most. -/
theorem no_most (K P H : Int) (rest : K + 0 = P + H) (hP : 0 ≤ P) : 0 ≤ K + P - 0 - H := by omega
/-- A filling that shuts light out over a reach of its own (G over P): a push. So there is a most. -/
theorem a_most (K P G H : Int) (rest : K + G = P + H) (strong : P < G) : K + P - G - H < 0 := by omega

/-- L083, L052 against 659's one rest place: a strength that goes by an angle whose full turn is one plane
    can't be nought on the one side and one on the other. -/
theorem one_place_one_value (D : Int → Int) (turn left right : Int)
    (closed : ∀ u, D (u + turn) = D u) (once : right = left + turn)
    (ends : D left = 0) (goes_on : D right = 1) : False := by
  rw [once, closed left, ends] at goes_on; exact absurd goes_on (by decide)

/-- L056. Up through both planes and back through the tube: with a value everywhere the turns add up to nought. -/
theorem like_turns_no_tube (t : Int) (turns : t ≠ 0) (value_everywhere : t + t + 0 = 0) : False := by omega
theorem opposite_turns_may (t : Int) : t + -t + 0 = 0 := by omega

/-- L148. Two sheets that both push outward, one constant, nothing else between: the slope just above the one is
    down (−s) and just under the other up (s); an empty strip keeps its slope. So it can't be empty. -/
theorem strip_not_empty (s : Int) (hs : 0 < s) (empty_keeps : -s = s) : False := by omega

/-- L129. A value carried by a joined sheet, going by steps of at most one, passes every value between. -/
theorem passes_between (f : Nat → Int) (h0 : f 0 ≤ 0) :
    ∀ n, 1 ≤ f n → (∀ k, f (k + 1) ≤ f k + 1) → ∃ k, k ≤ n ∧ f k = 0 := by
  intro n
  induction n with
  | zero => intro h _; omega
  | succ m ih =>
    intro h step
    by_cases h1 : 1 ≤ f m
    · obtain ⟨k, hk, e⟩ := ih h1 step; exact ⟨k, by omega, e⟩
    · refine ⟨m, by omega, ?_⟩; have := step m; omega
