/-! Ties1079: the finite core of TIES-1079. Core Lean only.
Part 1, the turned-over test. `na a` is the square of |aΩ| for an act `a` on our side, `nb b` of |bΩ| for an act `b` at n,
`pr a b` the size of ⟨b*Ω, aΩ⟩. `full`: what our side can do comes as near as one likes to what b* does (Reeh and
Schlieder). `pass`: the bound that every merely alike state keeps. Part 2, three springs: the ends don't touch.
Part 3, a sum over arrangements that a third knows. -/

section test
variable {A B : Type} (star : B → B) (na : A → Rat) (nb : B → Rat) (pr : A → B → Rat)

theorem one_way {x y : Rat} (_hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : ∀ e : Rat, 0 < e → e ≤ x → (x - e) * (x - e) ≤ (x + e) * y) : x ≤ y := by
  refine Rat.not_lt.mp fun hlt => ?_
  have hx0 : 0 < x := by grind
  have h1 : 0 < x - y := by grind
  have h3 : 0 < 3 * x := by grind
  -- take e = (x - y) / 4 : then (x - e)^2 - (x + e) y > 0
  have he : 0 < (x - y) / 4 := by grind
  have key := h ((x - y) / 4) he (by grind)
  have hpos : 0 < (x - y) * (x - y) := Rat.mul_pos h1 h1
  have hxy : 0 ≤ (x - y) * y := Rat.mul_nonneg (by grind) hy
  grind

/-- A full state that passes the test can't tell b from b* at n: it is a trace there. -/
theorem trace_if_pass (nn : ∀ b, 0 ≤ nb b) (ss : ∀ b, star (star b) = b)
    (full : ∀ b, ∀ e : Rat, 0 < e → ∃ a, na a ≤ nb (star b) + e ∧ nb (star b) - e ≤ pr a b)
    (pass : ∀ a b, pr a b * pr a b ≤ na a * nb b) : ∀ b, nb (star b) = nb b := by
  have le : ∀ b, nb (star b) ≤ nb b := by
    intro b
    apply one_way (nn _) (nn _)
    intro e he hle
    obtain ⟨a, h1, h2⟩ := full b e he
    have p := pass a b
    have q1 : (nb (star b) - e) * (nb (star b) - e) ≤ pr a b * pr a b := by
      have h0 : 0 ≤ nb (star b) - e := by grind
      have s1 := Rat.mul_le_mul_of_nonneg_left h2 h0
      have s2 := Rat.mul_le_mul_of_nonneg_right h2 (Rat.le_trans h0 h2)
      grind
    have q2 : na a * nb b ≤ (nb (star b) + e) * nb b := Rat.mul_le_mul_of_nonneg_right h1 (nn b)
    grind
  intro b
  have h1 := le b
  have h2 := le (star b)
  rw [ss b] at h2
  grind

/-- So a field fails it: a place and its push at n don't commute, which is one b with |b*Ω| ≠ |bΩ|. No distance enters. -/
theorem entangled_at_any_distance (nn : ∀ b, 0 ≤ nb b) (ss : ∀ b, star (star b) = b)
    (full : ∀ b, ∀ e : Rat, 0 < e → ∃ a, na a ≤ nb (star b) + e ∧ nb (star b) - e ≤ pr a b)
    (push : ∃ b, nb (star b) ≠ nb b) : ¬ ∀ a b, pr a b * pr a b ≤ na a * nb b := by
  intro pass
  obtain ⟨b, hb⟩ := push
  exact hb (trace_if_pass star na nb pr nn ss full pass b)
end test

section springs
/- S = [[p, r, s], [r, p, s], [s, s, q]] is the root of the springs' law K = S S. K12 = 2 p r + s s is the tie between the
   two ends. They share if and only if p + r < p - r (twice the field's spread in the difference, times twice the push's
   in the sum, is (p + r) / (p - r); unshared asks at least 1 both ways). -/
theorem ends_share (p r s : Int) (hp : 0 < p) (apart : 2 * p * r + s * s = 0) (tied : s ≠ 0) : p + r < p - r := by
  have hs : 0 < s * s := by
    rcases Int.lt_or_gt_of_ne tied with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  have hr : r < 0 := by
    refine Int.not_le.mp fun h => ?_
    have : 0 ≤ 2 * p * r := Int.mul_nonneg (by omega) h
    omega
  omega

theorem cut_chain_shares_nothing (p r : Int) (hp : 0 < p) (apart : 2 * p * r + 0 * 0 = 0) : ¬ p + r < p - r := by
  have : r = 0 := by
    have h : p * r = 0 := by
      have : 2 * (p * r) = 0 := by rw [← Int.mul_assoc]; omega
      omega
    rcases Int.mul_eq_zero.mp h with h | h <;> omega
  omega

/-- The case in whole numbers of the program (t19): p = 2, r = -1, s = -2, q = 9. -/
theorem the_case : 2 * (2 : Int) * (-1) + (-2) * (-2) = 0 ∧ (2 : Int) + (-1) < 2 - (-1) := by decide
end springs

section sums
/-- If a third knows which arrangement it is, what is shared is the mean over them: never more than the best one has. -/
theorem third_adds_nothing : ∀ (l : List (Nat × Nat)) (m : Nat), (∀ x ∈ l, x.2 ≤ m) →
    (l.map fun x => x.1 * x.2).sum ≤ (l.map fun x => x.1).sum * m
  | [], _, _ => by simp
  | x :: l, m, h => by
    have h1 : x.1 * x.2 ≤ x.1 * m := Nat.mul_le_mul_left _ (h x (by simp))
    have h2 := third_adds_nothing l m fun y hy => h y (by simp [hy])
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    omega
end sums

#print axioms entangled_at_any_distance
#print axioms ends_share
#print axioms third_adds_nothing
