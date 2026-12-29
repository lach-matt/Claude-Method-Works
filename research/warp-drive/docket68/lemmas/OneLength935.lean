/-  OneLength935.lean -- items 935, 936.  Lean 4.33, core only.
    p: a universe's Planck length; l: its depth; g: the bulk's grain of five directions.  The tie: p * p * l = g * g * g.
    Lengths are counted in any small unit, so whole numbers do. -/

/-- a cube tells its side -/
theorem cube_side (x y : Nat) (h : x * x * x = y * y * y) : x = y := by
  rcases Nat.lt_trichotomy x y with a | a | a
  · have h1 : x * x < y * y := Nat.mul_lt_mul_of_lt_of_lt a a
    have h2 : x * x * x < y * y * y := Nat.mul_lt_mul_of_lt_of_lt h1 a
    omega
  · exact a
  · have h1 : y * y < x * x := Nat.mul_lt_mul_of_lt_of_lt a a
    have h2 : y * y * y < x * x * x := Nat.mul_lt_mul_of_lt_of_lt h1 a
    omega

/-- **one length means no depth**: if the Planck length is the depth, both are the grain -/
theorem one_is_the_grain (p l g : Nat) (tie : p * p * l = g * g * g) (one : p = l) : l = g := by
  subst one
  exact cube_side p g tie

/-- and the other way: a Planck length that is the grain leaves no depth -/
theorem grain_is_one (p l g : Nat) (pos : 0 < g) (tie : p * p * l = g * g * g) (h : p = g) : l = p := by
  subst h
  exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos pos pos) tie

/-- **one length for every universe of a bulk is one universe's amounts for all** (against 650, 656, 687) -/
theorem all_alike (p l q m g : Nat) (t1 : p * p * l = g * g * g) (t2 : q * q * m = g * g * g)
    (o1 : p = l) (o2 : q = m) : l = m :=
  (one_is_the_grain p l g t1 o1).trans (one_is_the_grain q m g t2 o2).symm

/-- **one length can't slide while the bulk's grain stands** (then and now are two cases of the tie; l = k p) -/
theorem one_cannot_slide (k p l q m g : Nat) (pos : 0 < k) (t1 : p * p * l = g * g * g) (t2 : q * q * m = g * g * g)
    (o1 : l = k * p) (o2 : m = k * q) : p = q := by
  subst o1 o2
  have h : k * (p * p * p) = k * (q * q * q) := by
    have a : p * p * (k * p) = k * (p * p * p) := by grind
    have b : q * q * (k * q) = k * (q * q * q) := by grind
    omega
  exact cube_side p q (Nat.eq_of_mul_eq_mul_left pos h)

/-- **as a pair they slide opposite ways**: longer depth, shorter Planck length -/
theorem opposite (p l q m g : Nat) (pos : 0 < g) (t1 : p * p * l = g * g * g) (t2 : q * q * m = g * g * g)
    (longer : l < m) : q < p := by
  rcases Nat.lt_or_ge q p with h | h
  · exact h
  · have h1 : p * p * l ≤ q * q * l := Nat.mul_le_mul_right l (Nat.mul_le_mul h h)
    have gp : 0 < g * g * g := Nat.mul_pos (Nat.mul_pos pos pos) pos
    have qp : 0 < q * q := by
      rcases Nat.eq_zero_or_pos (q * q) with z | z
      · rw [z] at t2; omega
      · exact z
    have h2 : q * q * l < q * q * m := Nat.mul_lt_mul_of_pos_left longer qp
    omega

/-- **the ladder, one number n** (n^4 = D): Planck length u, grain n^2 u, our plane's thickness n^3 u, depth n^6 u -/
theorem ladder (n u : Nat) :
    u * u * (n * n * n * n * n * n * u) = (n * n * u) * (n * n * u) * (n * n * u)
    ∧ (n * n * n * u) * (n * n * n * u) = u * (n * n * n * n * n * n * u) := by
  constructor <;> grind

/-- **unlike walls: the same pull and the same depth, another gravity** (bends 5, 1, 1 for 3, 3, 3) -/
theorem same_depth_other_gravity :
    5 * 5 + 1 * 1 + 1 * 1 = 3 * (3 * 3) ∧ 5 * 1 * 1 < 3 * 3 * 3 := by decide

/-- **where depth and Planck length come nearest** (u, w: our plane's and a wall's bend squared; u + 3w the pull) -/
theorem nearest (u w : Int) : 12 * (u * w) ≤ (u + 3 * w) * (u + 3 * w) := by
  have h : (u + 3 * w) * (u + 3 * w) = 12 * (u * w) + (u - 3 * w) * (u - 3 * w) := by grind
  have s : 0 ≤ (u - 3 * w) * (u - 3 * w) := by
    rcases Int.le_total 0 (u - 3 * w) with a | a
    · exact Int.mul_nonneg a a
    · exact Int.mul_nonneg_of_nonpos_of_nonpos a a
  omega
