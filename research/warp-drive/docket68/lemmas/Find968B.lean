/-! Item 968, part B. Lean 4 core only. Plain arithmetic behind five of the page's steps. -/

/-- Nothing is lost by a watch that shows a finite end: if falling and rising add up to the whole at every reading
    and at some reading nothing falls any more, then all of it rises. -/
theorem all_of_it_turns (fall rise : Nat → Nat) (whole t : Nat)
    (kept : ∀ s, fall s + rise s = whole) (gone : fall t = 0) : rise t = whole := by
  have h := kept t; omega

/-- With nothing that rises, the same watch must show a loss. -/
theorem no_turn_means_loss (fall : Nat → Nat) (whole t : Nat) (some_ : 0 < whole)
    (gone : fall t = 0) : ¬ (∀ s, fall s + 0 = whole) := by
  intro h; have := h t; omega

/-- The count of states rises with the mass, and each mass has room enough over there: so nobody comes out lighter. -/
theorem never_lighter (d F : Nat → Nat) (rising : ∀ a b, a < b → d a < d b)
    (room : ∀ m, d m ≤ d (F m)) : ∀ m, m ≤ F m := by
  intro m
  cases Nat.lt_or_ge (F m) m with
  | inl h => have := rising _ _ h; have := room m; omega
  | inr h => exact h

/-- ... and if the law is alike run backward as well, each mass comes back itself. -/
theorem equal_mass (d F : Nat → Nat) (rising : ∀ a b, a < b → d a < d b)
    (room : ∀ m, d m ≤ d (F m)) (alike : ∀ m, F (F m) = m) : ∀ m, F m = m := by
  intro m
  have h1 := never_lighter d F rising room m
  have h2 := never_lighter d F rising room (F m)
  rw [alike m] at h2; omega

/-- The same count on both sides fixes one mass each way. -/
theorem same_count_same_mass (d : Nat → Nat) (rising : ∀ a b, a < b → d a < d b)
    (a b : Nat) (h : d a = d b) : a = b := by
  cases Nat.lt_or_ge a b with
  | inl l => have := rising _ _ l; omega
  | inr g => cases Nat.lt_or_ge b a with
    | inl l => have := rising _ _ l; omega
    | inr g' => omega

/-- One fixed sum for all holes fails the count. -/
theorem one_sum_fails (S : Nat) : ¬ (∀ m : Nat, m ≤ S - m) := by
  intro h; have := h (S + 1); omega

/-- A far mass that goes as the cube isn't alike run backward. -/
theorem cube_fails : ¬ (∀ m : Nat, (m ^ 3) ^ 3 = m) := by
  intro h; exact absurd (h 2) (by decide)

/-- What two sides that hold the same count settle: the sum is twice ours. -/
theorem the_sum (d : Nat → Nat) (rising : ∀ a b, a < b → d a < d b) (M0 M1 E : Nat)
    (h : d (M0 + E) = d (M1 + E)) : M0 + (M1 + E) = 2 * M0 + E := by
  have := same_count_same_mass d rising _ _ h; omega

/-- A rule for joining a round face to itself, blind to every quarter turn, is one number times "the same point". -/
theorem same_or_opposite (a b c d e f g h i : Int)
    -- commutes with the quarter turn in the first two directions
    (h1 : b = -d) (h2 : a = e) (h3 : c = f ∧ f = -c) (h4 : g = h ∧ h = -g)
    -- and with the one in the last two
    (k1 : e = i) (_k2 : f = -h) (k3 : b = c ∧ c = -b) (_k4 : d = g ∧ g = -d) :
    a = e ∧ e = i ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ f = 0 ∧ g = 0 ∧ h = 0 := by omega

/-- ... and if it keeps lengths, that number is 1 or -1. -/
theorem one_or_minus_one (a : Int) (h : a * a = 1) : a = 1 ∨ a = -1 := by
  have h0 : (a - 1) * (a + 1) = 0 := by
    have : (a - 1) * (a + 1) = a * a - 1 := by rw [Int.sub_mul, Int.mul_add]; omega
    omega
  cases Int.mul_eq_zero.mp h0 with
  | inl h => left; omega
  | inr h => right; omega

/-- speed² = pull/weight = n/k, and n ≤ k: the pull is no more than the weight. -/
theorem pull_no_more_than_weight (pull weight n k : Int) (hk : 0 < k) (hw : 0 ≤ weight)
    (shake : pull * k = weight * n) (slow : n ≤ k) : pull ≤ weight := by
  have h : pull * k ≤ weight * k := by
    rw [shake]; exact Int.mul_le_mul_of_nonneg_left slow hw
  exact Int.le_of_mul_le_mul_right h hk

/-- An inside (f < 0) in a bulk whose constant isn't above nought has a mass above nought: Y - m + k Y Y < 0. -/
theorem inside_has_mass (Y m k : Int) (hY : 0 < Y) (hk : 0 ≤ k) (inside : Y - m + k * (Y * Y) < 0) : Y < m := by
  have h1 : 0 ≤ Y * Y := Int.mul_nonneg (Int.le_of_lt hY) (Int.le_of_lt hY)
  have h2 : 0 ≤ k * (Y * Y) := Int.mul_nonneg hk h1
  omega

#print axioms equal_mass
#print axioms pull_no_more_than_weight
