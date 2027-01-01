/- Item 1031, builder B. Core only. Whole numbers stand for amounts in any one ruler. -/

/-- The mirror of a thing that lies in three ways (x, y, z, 0) is a turn in four: turn x and the fourth way round.
    Two signs change, so nothing is mirrored (the signs multiply to one). -/
def turn (p : Int × Int × Int × Int) : Int × Int × Int × Int := (-p.1, p.2.1, p.2.2.1, -p.2.2.2)

theorem mirror_is_a_turn (x y z : Int) : turn (x, y, z, 0) = (-x, y, z, 0) := by simp [turn]
theorem turn_keeps_hand : (-1 : Int) * 1 * 1 * (-1) = 1 := by decide
theorem turned_twice (p : Int × Int × Int × Int) : turn (turn p) = p := by simp [turn]

/-- In three ways no change of signs that is a turn (signs multiply to one) makes the mirror of x alone. -/
theorem no_such_turn_in_three : ∀ a ∈ [(-1 : Int), 1], ∀ b ∈ [(-1 : Int), 1], ∀ c ∈ [(-1 : Int), 1],
    a * b * c = 1 → ¬ (a = -1 ∧ b = 1 ∧ c = 1) := by decide

/-- What a grain weighs read here is its own weight over the pace x. To weigh over L here it has to weigh over L x there. -/
theorem heavy_enough (own here L x : Nat) (hx : 0 < x) (h : own = here * x) : L < here ↔ L * x < own := by
  subst h
  exact ⟨fun k => Nat.mul_lt_mul_of_pos_right k hx, fun k => Nat.lt_of_mul_lt_mul_right k⟩

/-- Gravity over light goes by gravity times weight squared. If gravity there is u/x^2 of ours and the grains weigh r x
    times ours, the place drops out: it is r^2 times ours wherever they lie. -/
theorem place_drops_out (g u r x : Nat) (h : g * (x * x) = u) : g * ((r * x) * (r * x)) = u * (r * r) := by
  subst h; simp [Nat.mul_comm, Nat.mul_left_comm]

/-- One light for all: along a line where its strength e is nowhere nought, a light that costs nothing is even. -/
def cost (e : Nat → Nat) (A : Nat → Int) : Nat → Nat
  | 0 => 0
  | n + 1 => cost e A n + e n * (A (n + 1) - A n).natAbs

theorem even_light (e : Nat → Nat) (A : Nat → Int) (he : ∀ n, 0 < e n) : ∀ n, cost e A n = 0 → A n = A 0 := by
  intro n; induction n with
  | zero => intro _; rfl
  | succ n ih =>
    intro h
    simp only [cost] at h
    have h1 : cost e A n = 0 := by omega
    have h2 : e n * (A (n + 1) - A n).natAbs = 0 := by omega
    have h3 : (A (n + 1) - A n).natAbs = 0 := by
      rcases Nat.mul_eq_zero.mp h2 with k | k
      · exact absurd k (Nat.pos_iff_ne_zero.mp (he n))
      · exact k
    have := ih h1; omega

/-- One spot of nought is enough for a second light: a step there costs nothing. -/
theorem second_light (e : Nat → Nat) (h : e 0 = 0) :
    ∃ A : Nat → Int, cost e A 1 = 0 ∧ A 1 ≠ A 0 := ⟨fun n => if n = 0 then 0 else 1, by simp [cost, h], by decide⟩

/-- Six directions and more: with a light-like pull of any strength, squeezing s times always pays in the end. -/
theorem falls_in (k g B : Nat) (hg : 0 < g) : ∃ s, k * (s * s) + B < g * (s * s * s) := by
  refine ⟨k + B + 1, ?_⟩
  have h1 : (k + B + 1) * ((k + B + 1) * (k + B + 1)) ≤ g * ((k + B + 1) * (k + B + 1) * (k + B + 1)) := by
    rw [Nat.mul_comm ((k + B + 1) * (k + B + 1)) (k + B + 1)]
    exact Nat.le_mul_of_pos_left _ hg
  have h2 : (k + B + 1) * ((k + B + 1) * (k + B + 1)) = k * ((k + B + 1) * (k + B + 1)) + (B + 1) * ((k + B + 1) * (k + B + 1)) := by
    rw [← Nat.add_mul]; rfl
  have h3 : B + 1 ≤ (B + 1) * ((k + B + 1) * (k + B + 1)) :=
    Nat.le_mul_of_pos_right _ (Nat.mul_pos (Nat.succ_pos _) (Nat.succ_pos _))
  omega

/-- Our strong pull holds while there are at most sixteen kinds of quark. One place that shares it leaves it, two don't. -/
theorem strong_pull (places : Nat) : 2 * (6 + 6 * places) < 33 ↔ places ≤ 1 := by omega

/-- Two skins of p and q ways link in d ways to go just if p + q + 1 = d; past k walls (d = 3 + k) skins of k ways do so
    only for k = 2. -/
theorem skins_link (k : Nat) : k + k + 1 = 3 + k ↔ k = 2 := by omega

#print axioms falls_in
#print axioms even_light
