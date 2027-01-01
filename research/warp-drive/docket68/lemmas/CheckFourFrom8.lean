/- CheckFourFrom8.lean: second reading of item 1002.  Lean 4, core only. -/
namespace CheckFourFrom8

/-- Empty means flat in three directions, whatever the signs e1, e2, e3 of their squares (time or space).
a b c d f g: R1212 R1313 R2323 R1213 R1223 R1323, all there is of a bend; the six hypotheses: Ricci is nought. -/
theorem empty_three_is_flat (e1 e2 e3 a b c d f g : Int)
    (h1 : e1 = 1 ∨ e1 = -1) (h2 : e2 = 1 ∨ e2 = -1) (h3 : e3 = 1 ∨ e3 = -1)
    (r11 : e2 * a + e3 * b = 0) (r22 : e1 * a + e3 * c = 0) (r33 : e1 * b + e2 * c = 0)
    (r23 : e1 * d = 0) (r13 : e2 * f = 0) (r12 : e3 * g = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ f = 0 ∧ g = 0 := by
  rcases h1 with h | h <;> rcases h2 with k | k <;> rcases h3 with l | l <;> subst h <;> subst k <;> subst l <;> omega

/-- In four it isn't so: the bend with k12 = k34 = 2 and the other four -1 (R_abab = e_a e_b k_ab) is empty. -/
theorem empty_four_may_bend (e1 e2 e3 e4 : Int) :
    ∃ k12 k13 k14 k23 k24 k34 : Int, k12 ≠ 0 ∧ e1 * (k12 + k13 + k14) = 0 ∧ e2 * (k12 + k23 + k24) = 0 ∧
      e3 * (k13 + k23 + k34) = 0 ∧ e4 * (k14 + k24 + k34) = 0 :=
  ⟨2, -1, -1, -1, -1, 2, by decide, by simp, by simp, by simp, by simp⟩

/-- If both parts of an empty room can bend, the room has eight directions at least, and at eight both have four. -/
theorem eight_is_least (D k : Nat) (sky : D ≥ 4) (hidden : k ≥ 4) : D + k ≥ 8 ∧ (D + k = 8 → D = 4 ∧ k = 4) := by omega

/-- A round knot that weighs, in any room R and at any pace W: what presses outward, P = R²w'² - (1 - w²)², only falls
where the pace rises outward.  p q Rp Wp: first slopes of w and w', R, W.  eom: the knot's own law. -/
theorem knot_and_pace (w p q R Rp W Wp : Int)
    (eom : R * (4 * Wp * R * p + W * (Rp * p + R * q)) = -(2 * W * w * (1 - w * w))) :
    W * (2 * R * Rp * p * p + 2 * R * R * p * q + 4 * w * (1 - w * w) * p) = -(8 * Wp * R * R * p * p) := by
  have h := congrArg (fun z => 2 * p * z) eom
  grind

/-- Fields that turn each by itself count -1, 0 or 1 each (only the ends count); so together never three. -/
theorem single_turns_never_three : ∀ a ∈ [-1, 0, (1 : Int)], ∀ b ∈ [-1, 0, (1 : Int)], ∀ c ∈ [-1, 0, (1 : Int)],
    ∀ d ∈ [-1, 0, (1 : Int)], a * b * c * d ≠ 3 := by decide

/-- One family's sums in eight, steps of a sixth, all told left: first and third powers add to nought, fifth don't. -/
theorem fifth_powers_stay : (6 * 1 + 3 * (-4) + 3 * 2 + 2 * (-3) + 6 : Int) = 0 ∧
    (6 * 1 ^ 3 + 3 * (-4) ^ 3 + 3 * 2 ^ 3 + 2 * (-3) ^ 3 + 6 ^ 3 : Int) = 0 ∧
    (6 * 1 ^ 5 + 3 * (-4) ^ 5 + 3 * 2 ^ 5 + 2 * (-3) ^ 5 + 6 ^ 5 : Int) = 4320 := by decide

def dot : List Int → List Int → Int
  | a :: x, b :: y => a * b + dot x y
  | _, _ => 0

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem dot_self (x : List Int) : 0 ≤ dot x x := by
  induction x with
  | nil => simp [dot]
  | cons a x ih => have := sq_nonneg a; simp only [dot]; omega

theorem le_of_sq (t s : Int) (hs : 0 ≤ s) (h : t * t ≤ s * s) : t ≤ s := by
  rcases Int.lt_or_le s t with k | k
  · have a : s * s ≤ s * t := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt k) hs
    have b : s * t < t * t := Int.mul_lt_mul_of_pos_right k (by omega)
    omega
  · exact k

theorem cauchy : ∀ x y : List Int, dot x y * dot x y ≤ dot x x * dot y y
  | [], _ => by simp [dot]
  | a :: x, [] => by simp [dot]
  | a :: x, b :: y => by
    have ih := cauchy x y
    have hA := dot_self x
    have hB := dot_self y
    simp only [dot]
    generalize dot x y = S at *
    generalize dot x x = A at *
    generalize dot y y = B at *
    have h1 : 0 ≤ a * a * B := Int.mul_nonneg (sq_nonneg a) hB
    have h2 : 0 ≤ b * b * A := Int.mul_nonneg (sq_nonneg b) hA
    have h3 : (a * b) * (a * b) * (S * S) ≤ (a * b) * (a * b) * (A * B) := Int.mul_le_mul_of_nonneg_left ih (sq_nonneg _)
    have h4 := sq_nonneg (a * a * B - b * b * A)
    have key : 2 * (a * b) * S ≤ a * a * B + b * b * A := by
      apply le_of_sq _ _ (by omega)
      grind
    grind

/-- If some mix v of the sheets' normals isn't in space (v0² ≥ |v|²), nothing that lasts lies in the crossing: each w
across v has w0² ≤ |w|².  Any number of directions, any number of sheets. -/
theorem no_time_left (v0 w0 : Int) (v w : List Int) (nz : v0 ≠ 0) (bad : dot v v ≤ v0 * v0)
    (across : v0 * w0 = dot v w) : w0 * w0 ≤ dot w w := by
  have c := cauchy v w
  have h : (v0 * v0) * (w0 * w0) ≤ (v0 * v0) * dot w w :=
    calc (v0 * v0) * (w0 * w0) = dot v w * dot v w := by rw [← across]; grind
      _ ≤ dot v v * dot w w := c
      _ ≤ (v0 * v0) * dot w w := Int.mul_le_mul_of_nonneg_right bad (dot_self w)
  have pos : 0 < v0 * v0 := by
    have := sq_nonneg v0
    have n : v0 * v0 ≠ 0 := by intro z; cases Int.mul_eq_zero.mp z <;> contradiction
    omega
  exact Int.le_of_mul_le_mul_left h pos

/-- One sheet's normal (n0, n) in space, p = |n|² - n0² > 0: the sheet does hold something that lasts, (|n|², n0 n). -/
theorem time_is_kept (n0 : Int) (n : List Int) (inspace : n0 * n0 < dot n n) :
    ∃ c : Int, n0 * dot n n = c * dot n n ∧ c * c * dot n n < dot n n * dot n n := by
  refine ⟨n0, rfl, ?_⟩
  have pos : 0 < dot n n := by have := sq_nonneg n0; omega
  exact Int.mul_lt_mul_of_pos_right inspace pos

end CheckFourFrom8
