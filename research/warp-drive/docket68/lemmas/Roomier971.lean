/-
  A hole with more room than the README needs (item 971, R).  Lean 4 core, no library.
  The sums are in whole numbers.  N is the README's bits, Nh the hole's room in bits, t a count of clocks.
  The README is in (or out) in t clocks when   a * N^4 <= b * t * Nh^3      (free things; a/b = 40 ln 2 / (3 g)).
  A face of room Nh lasts t clocks only when   e^t <= c * Nh ;  since 2 < e < 3:
     it surely lasts t clocks if  3^t <= c * Nh,   and if it lasts t clocks then  2^t <= c * Nh.
-/

/-- Room N^(4/3): with N = n^3 and Nh = n^4 the count of clocks has no N in it. -/
theorem roomy_any_size (n a b t : Nat) (h : a ≤ b * t) : a * (n ^ 3) ^ 4 ≤ b * t * (n ^ 4) ^ 3 := by
  have e : (n ^ 3) ^ 4 = (n ^ 4) ^ 3 := by rw [← Nat.pow_mul, ← Nat.pow_mul]
  rw [e]; exact Nat.mul_le_mul_right _ h

/-- And only then: if it holds for one n > 0, the clocks were enough. -/
theorem roomy_only_if (n a b t : Nat) (hn : 0 < n) (h : a * (n ^ 3) ^ 4 ≤ b * t * (n ^ 4) ^ 3) : a ≤ b * t := by
  have e : (n ^ 3) ^ 4 = (n ^ 4) ^ 3 := by rw [← Nat.pow_mul, ← Nat.pow_mul]
  rw [e] at h
  exact Nat.le_of_mul_le_mul_right h (Nat.pow_pos (Nat.pow_pos hn))

/-- Light alone (g = 2, ln 2 < 7/10, so a/b <= 28/6): five clocks are enough, at every size. -/
theorem light_five_clocks (n : Nat) : 28 * (n ^ 3) ^ 4 ≤ 6 * 5 * (n ^ 4) ^ 3 :=
  roomy_any_size n 28 6 5 (by decide)

/-- All kinds (g >= 106, a/b <= 28/318): one clock is enough, at every size. -/
theorem all_kinds_one_clock (n : Nat) : 28 * (n ^ 3) ^ 4 ≤ 318 * 1 * (n ^ 4) ^ 3 :=
  roomy_any_size n 28 318 1 (by decide)

/-- 40 * 2^t outruns 963 * t from t = 8 on. -/
theorem pow_outruns (t : Nat) (h : 8 ≤ t) : 963 * t < 40 * 2 ^ t := by
  induction t with
  | zero => omega
  | succ k ih =>
    by_cases hk : 8 ≤ k
    · have := ih hk
      rw [Nat.pow_succ]; omega
    · have : k = 7 := by omega
      subst this; decide

/-- A hole of just the README's size (Nh = N), all kinds at once (g <= 107, ln 2 > 2/3, so a/b >= 80/963):
    out in t clocks asks 80 N <= 963 t; a face that lasts t clocks has 2^t <= 2 N (c = 1.17 < 2).
    Both together hold for no README of more than 84 bits. -/
theorem fixed_size_fails (N t : Nat) (hface : 2 ^ t ≤ 2 * N) (hout : 80 * N ≤ 963 * t) : N ≤ 84 := by
  by_cases h8 : 8 ≤ t
  · have := pow_outruns t h8
    omega
  · have ht : t ≤ 7 := by omega
    omega

/-- 80 * 2^k outruns 963 * (5 k + 1) from k = 10 on. -/
theorem pow_outruns' (k : Nat) (h : 10 ≤ k) : 963 * (5 * k + 1) < 80 * 2 ^ k := by
  induction k with
  | zero => omega
  | succ j ih =>
    by_cases hj : 10 ≤ j
    · have := ih hj
      rw [Nat.pow_succ]; omega
    · have : j = 9 := by omega
      subst this; decide

/-- The exponent can't be lowered to 5/4: with N = 16^k and Nh = 32^k the README asks 80 * 2^k <= 963 t
    (a N^4 <= b t Nh^3, the common 2^(15 k) taken out), and the face gives 2^t <= 2 * 32^k.
    Both together fail from k = 10 on.  So 4/3 is the least exponent that serves every N. -/
theorem five_fourths_fails (k t : Nat) (hface : 2 ^ t ≤ 2 * 32 ^ k) (hout : 80 * 2 ^ k ≤ 963 * t) : k ≤ 9 := by
  have e : 2 * 32 ^ k = 2 ^ (5 * k + 1) := by
    have : (32 : Nat) = 2 ^ 5 := by decide
    rw [this, ← Nat.pow_mul, Nat.pow_succ, Nat.mul_comm]
  rw [e] at hface
  have ht : t ≤ 5 * k + 1 := (Nat.pow_le_pow_iff_right (by decide)).mp hface
  by_cases hk : 10 ≤ k
  · have := pow_outruns' k hk
    have : 963 * t ≤ 963 * (5 * k + 1) := Nat.mul_le_mul_left _ ht
    omega
  · omega

/-- The factors of a flash whose aperture is its own hole's face: (3/4) / (3/4)^4 = 64/27, and
    (64/27) / (8/45) = 40/3; with no bulk (3/5) / (3/5)^4 = 125/27. -/
theorem grown_factor_plane : 3 * 4 ^ 4 * 27 = 64 * 4 * 3 ^ 4 := by decide
theorem law_constant : 64 * 45 * 3 = 40 * 27 * 8 := by decide
theorem grown_factor_four : 3 * 5 ^ 4 * 27 = 125 * 5 * 3 ^ 4 := by decide

/-- e-folds of a face that shrinks while the README leaves, last in first out: 8/5 of the clocks
    ((4/3) * integral of x^(1/3 - 1/2) = (4/3) * (6/5)). -/
theorem efolds_shrinking : 4 * 6 * 5 = 8 * 3 * 5 := by decide
