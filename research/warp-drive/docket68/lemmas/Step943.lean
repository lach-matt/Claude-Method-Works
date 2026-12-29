/- Step943.lean -- items 943, 948: a second crossing one step along a wall.  Lean 4 core only. -/

/-- Three rooms one behind the other along a line, slopes -c, b, d.  If the bulk's constant (slope squared) is alike
in all
    three, the two walls can't both push outward: no second wall without a step in the constant. -/
theorem no_second_wall (b c d : Int) (hc : 0 < c) (hd : 0 < d) (h1 : b * b = c * c) (h2 : d * d = c * c) :
    ¬ (0 < c + b ∧ 0 < d - b) := by
  have e1 : (b - c) * (b + c) = 0 := by grind
  have e2 : (d - c) * (d + c) = 0 := by grind
  rcases Int.mul_eq_zero.mp e1 with h | h <;> rcases Int.mul_eq_zero.mp e2 with k | k <;> omega

/-- With a step any height is right: for every slope b over -c there is a further room beyond, steeper. -/
theorem with_a_step (b c : Int) (h : -c < b) : 0 < c + b ∧ 0 < (b + 1) - b := by omega

/-- Om curves up along the line (right-signed matter): nowhere between two places is it higher than at both.
    So gravity's strength, one over its square, never has a second top. -/
theorem one_top (f : Nat → Int) (up : ∀ n, f (n + 1) - f n ≤ f (n + 2) - f (n + 1)) :
    ∀ i a b : Nat, f (i + a) ≤ f i ∨ f (i + a) ≤ f (i + a + b) := by
  intro i a b
  have mono : ∀ n m, f (n + 1) - f n ≤ f (n + m + 1) - f (n + m) := by
    intro n m
    induction m with
    | zero => exact Int.le_refl _
    | succ m ih => have := up (n + m); exact Int.le_trans ih this
  rcases Int.lt_or_le (f (i + a + 1) - f (i + a)) 0 with h | h
  · left
    have down : ∀ k, k ≤ a → f (i + a) ≤ f (i + (a - k)) := by
      intro k
      induction k with
      | zero => intro _; exact Int.le_refl _
      | succ k ih =>
        intro hk
        have h1 := ih (by omega)
        have h2 := mono (i + (a - (k + 1))) (k + 1)
        have e1 : i + (a - (k + 1)) + 1 = i + (a - k) := by omega
        have e2 : i + (a - (k + 1)) + (k + 1) = i + a := by omega
        rw [e1, e2] at h2
        omega
    have := down a (Nat.le_refl a)
    rwa [Nat.sub_self, Nat.add_zero] at this
  · right
    have rise : ∀ k, f (i + a) ≤ f (i + a + k) := by
      intro k
      induction k with
      | zero => exact Int.le_refl _
      | succ k ih => have := mono (i + a) k; have e : i + a + (k + 1) = i + a + k + 1 := rfl; rw [e]; omega
    exact rise b

/-- Light over a chain of spots, link strengths e.  If no unrest costs anything, light is alike wherever the links
hold: one light. -/
def cost (e : Nat → Nat) (A : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => cost e A n + (e n : Int) * ((A (n + 1) - A n) * (A (n + 1) - A n))

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with p | p
  · exact Int.mul_nonneg p p
  · exact Int.mul_nonneg_of_nonpos_of_nonpos p p

theorem cost_nonneg (e : Nat → Nat) (A : Nat → Int) : ∀ n, 0 ≤ cost e A n := by
  intro n
  induction n with
  | zero => exact Int.le_refl _
  | succ n ih => exact Int.add_nonneg ih (Int.mul_nonneg (Int.natCast_nonneg _) (sq_nonneg _))

theorem one_light (e : Nat → Nat) (A : Nat → Int) (he : ∀ n, 0 < e n) : ∀ n, cost e A n = 0 → A n = A 0 := by
  intro n
  induction n with
  | zero => intro _; rfl
  | succ n ih =>
    intro h
    have h' : cost e A n + (e n : Int) * ((A (n + 1) - A n) * (A (n + 1) - A n)) = 0 := h
    have a := cost_nonneg e A n
    have b : 0 ≤ (e n : Int) * ((A (n + 1) - A n) * (A (n + 1) - A n)) := Int.mul_nonneg (Int.natCast_nonneg _)
      (sq_nonneg _)
    have c : (e n : Int) * ((A (n + 1) - A n) * (A (n + 1) - A n)) = 0 := by omega
    have hn : (e n : Int) ≠ 0 := by have := he n; omega
    have z := (Int.mul_eq_zero.mp c).resolve_left hn
    have w : A (n + 1) - A n = 0 := by rcases Int.mul_eq_zero.mp z with q | q <;> exact q
    have := ih (by omega)
    omega

/-- One link of strength nought at p: light that is 1 beyond p and nought before costs nothing.  A second light, for
good. -/
theorem second_light (e : Nat → Nat) (p : Nat) (hp : e p = 0) : ∀ n, cost e (fun k => if k ≤ p then 0 else 1) n = 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    show cost e _ n + (e n : Int) * _ = 0
    rw [ih]
    rcases Nat.lt_trichotomy n p with h | h | h
    · simp [show n ≤ p by omega, show n + 1 ≤ p by omega]
    · subst h; simp [hp]
    · simp [show ¬ n ≤ p by omega, show ¬ n + 1 ≤ p by omega]

/-- Two like turns can't get round the spot: an angle that goes from under v to over v in steps of at most one passes
v. -/
theorem must_pass (f : Nat → Int) (v : Int) (st : ∀ n, f (n + 1) ≤ f n + 1) : ∀ n, f 0 ≤ v → v ≤ f n → ∃ k, k ≤ n
    ∧ f k = v := by
  intro n
  induction n with
  | zero => intro h1 h2; exact ⟨0, Nat.le_refl 0, by omega⟩
  | succ n ih =>
    intro h1 h2
    rcases Int.lt_or_le (f n) v with h | h
    · exact ⟨n + 1, Nat.le_refl _, by have := st n; omega⟩
    · obtain ⟨k, hk, e⟩ := ih h1 h; exact ⟨k, by omega, e⟩

/-- Rest: slope of the push L c x^L against slope of the bend 7 d x^7, equal at rest.  A push that fades faster than
the bend holds. -/
theorem push_beats_bend (push bend L : Int) (h0 : 0 < bend) (rest : push = bend) :
    (0 < L * push - 7 * bend) ↔ 7 < L := by
  subst rest
  constructor
  · intro h
    rcases Int.lt_or_le 7 L with k | k
    · exact k
    · have := Int.mul_le_mul_of_nonneg_right k (Int.le_of_lt h0); omega
  · intro h
    have := Int.mul_lt_mul_of_pos_right h h0; omega

/-- Our dark energy's light field: the wave of two a turn over the three walls' pairs is a - (b + c)/2 and b - c.
Nought only if all alike. -/
theorem all_three_or_none (a b c : Int) : (2 * a - (b + c) = 0 ∧ b - c = 0) ↔ (a = b ∧ b = c) := by omega

/-- Steps along the three walls at once: 7 further places if to one side, 26 if to both. -/
theorem places : ((List.range 8).filter (· ≠ 0)).length = 7 ∧ ((List.range 27).filter (· ≠ 0)).length = 26 := by decide

/- broken copies, each of which must be refused
--BAD theorem b1 (b c d : Int) (hc : 0 < c) (hd : 0 < d) (h1 : b * b = c * c) : ¬ (0 < c + b ∧ 0 < d - b) := by omega
--BAD theorem b2 (b c : Int) : 0 < c + b ∧ 0 < (b + 1) - b := by omega
--BAD theorem b3 : ∀ f : Nat → Int, ∀ i a b : Nat, f (i + a) ≤ f i ∨ f (i + a) ≤ f (i + a + b) := by intro f i a b; omega
--BAD theorem b4 (e : Nat → Nat) (A : Nat → Int) : ∀ n, cost e A n = 0 → A n = A 0 := by intro n; induction n with |
--+ zero => intro _; rfl | succ n ih => intro h; omega
--BAD theorem b5 (e : Nat → Nat) (p : Nat) : ∀ n, cost e (fun k => if k ≤ p then 0 else 1) n = 0 := by intro n;
--+ induction n with | zero => rfl | succ n ih => simp [cost, ih]
--BAD theorem b6 (f : Nat → Int) (v : Int) : f 0 ≤ v → v ≤ f 1 → ∃ k, k ≤ 1 ∧ f k = v := by intro h1 h2; exact ⟨1, by
--+ omega, by omega⟩
--BAD theorem b7 (push bend L : Int) (h0 : 0 < bend) (rest : push = bend) (h : 0 < L) : 0 < L * push - 7 * bend := by
--+ subst rest; have := Int.mul_lt_mul_of_pos_right h h0; omega
--BAD theorem b8 (a b c : Int) : (2 * a - (b + c) = 0) ↔ (a = b ∧ b = c) := by omega
--BAD theorem b9 : ((List.range 27).filter (· ≠ 0)).length = 27 := by decide
-/
