/-! QUANTUM-976: the cores, Lean 4 without any library. No gaps left open.
    1 one quantum for all of the bulk; 2 the least tremble; 3 energy run by run; 4 nothing lost. -/

/-! ### 1. One bulk, one wave -/

/-- Two tied places and no noise: k times (one's quantum less the other's) has to be nought, so they are alike. -/
theorem tied_alike (k Qa Qb : Int) (tie : k ≠ 0) (quiet : k * (Qa - Qb) = 0) : Qa = Qb := by
  rcases Int.mul_eq_zero.mp quiet with h | h
  · exact absurd h tie
  · omega

/-- Down a whole chain of tied places: all have the first one's quantum. -/
theorem chain_alike (Q : Nat → Int) (k : Nat → Int) (tie : ∀ n, k n ≠ 0)
    (quiet : ∀ n, k n * (Q n - Q (n + 1)) = 0) : ∀ n, Q n = Q 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => rw [← ih]; exact (tied_alike _ _ _ (tie n) (quiet n)).symm

/-- The held wave's quantum: the bulk's own, place by place, weighed by the share of the cloud. (weight, quantum) -/
def held : List (Int × Int) → Int
  | [] => 0
  | (w, q) :: L => w * q + held L

def whole : List (Int × Int) → Int
  | [] => 0
  | (w, _) :: L => w + whole L

/-- One quantum everywhere: the held wave has it, times the whole weight. A plane's own gravity is one more entry. -/
theorem even_bulk (q : Int) (L : List (Int × Int)) (h : ∀ x ∈ L, x.2 = q) : held L = whole L * q := by
  induction L with
  | nil => simp [held, whole]
  | cons x L ih =>
    obtain ⟨w, r⟩ := x
    have h1 : r = q := h (w, r) (by simp)
    have h2 := ih (fun y hy => h y (by simp [hy]))
    simp only [held, whole, h1, h2, Int.add_mul]

/-- Plain everywhere: the held wave is plain. So if ours is quantum, some place in the bulk is. -/
theorem plain_bulk_plain_wave (L : List (Int × Int)) (h : ∀ x ∈ L, x.2 = 0) : held L = 0 := by
  rw [even_bulk 0 L h, Int.mul_zero]

theorem held_nonneg (L : List (Int × Int)) (w : ∀ x ∈ L, 0 < x.1) (q : ∀ x ∈ L, 0 ≤ x.2) : 0 ≤ held L := by
  induction L with
  | nil => simp [held]
  | cons x L ih =>
    have a := Int.mul_nonneg (Int.le_of_lt (w x (by simp))) (q x (by simp))
    have b := ih (fun y hy => w y (by simp [hy])) (fun y hy => q y (by simp [hy]))
    simp only [held]; omega

/-- Quantum at one place, plain or quantum elsewhere, the cloud nowhere nought: the held wave isn't plain. -/
theorem quantum_somewhere (L : List (Int × Int)) (w : ∀ x ∈ L, 0 < x.1) (q : ∀ x ∈ L, 0 ≤ x.2)
    (s : ∃ x ∈ L, 0 < x.2) : 0 < held L := by
  induction L with
  | nil => obtain ⟨x, hx, _⟩ := s; simp at hx
  | cons x L ih =>
    have w' : ∀ y ∈ L, 0 < y.1 := fun y hy => w y (by simp [hy])
    have q' : ∀ y ∈ L, 0 ≤ y.2 := fun y hy => q y (by simp [hy])
    have r := held_nonneg L w' q'
    have a := Int.mul_nonneg (Int.le_of_lt (w x (by simp))) (q x (by simp))
    obtain ⟨y, hy, hq⟩ := s
    simp only [held]
    rcases List.mem_cons.mp hy with e | m
    · subst e; have := Int.mul_pos (w y (by simp)) hq; omega
    · have := ih w' q' ⟨y, m, hq⟩; omega

/-- Quantum beside plain: if one side gets no noise at all, there is no tie. (The noise table is nowhere under
nought.) -/
theorem no_quiet_join (Dp m : Int) (law : ∀ x y : Int, 0 ≤ m * x * y + Dp * y * y) : m = 0 := by
  have h0 := law 0 1
  have h1 := law (-(Dp + 1) * m) 1
  simp only [Int.mul_one, Int.mul_zero, Int.zero_add] at h0 h1
  have e : m * (-(Dp + 1) * m) = -((Dp + 1) * (m * m)) := by
    rw [Int.neg_mul, Int.mul_neg, Int.mul_left_comm]
  rw [e] at h1
  by_cases hm : m = 0
  · exact hm
  · have p : 0 < m * m := by
      rcases Int.lt_or_gt_of_ne hm with n | n
      · exact Int.mul_pos_of_neg_of_neg n n
      · exact Int.mul_pos n n
    have k : (Dp + 1) * 1 ≤ (Dp + 1) * (m * m) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega

/-! ### 2. The least tremble goes with the pull -/

/-- Tremble a and blur v*v/a: never under twice the pull v (times a, to stay with whole numbers). -/
theorem least_tremble (a v : Int) : 2 * (a * v) ≤ a * a + v * v := by
  have h : 0 ≤ (a - v) * (a - v) := by
    rcases Int.le_total 0 (a - v) with p | n
    · exact Int.mul_nonneg p p
    · exact Int.mul_nonneg_of_nonpos_of_nonpos n n
  have e : (a - v) * (a - v) = a * a + v * v - 2 * (a * v) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v a]; omega
  omega

def pulls : List (Int × Int) → Int
  | [] => 0
  | (m, p) :: L => m * p + pulls L

/-- Loose waves, each with a weight that isn't under nought: they only add to the pull, and so to the least tremble. -/
theorem bulk_only_adds (v : Int) (L : List (Int × Int)) (h : ∀ x ∈ L, (0 ≤ x.1) ∧ (0 ≤ x.2)) : v ≤ v + pulls L := by
  have : 0 ≤ pulls L := by
    induction L with
    | nil => simp [pulls]
    | cons x L ih =>
      have a := Int.mul_nonneg (h x (by simp)).1 (h x (by simp)).2
      have b := ih (fun y hy => h y (by simp [hy]))
      simp only [pulls]; omega
  omega

/-! ### 3. Energy, run by run -/

/-- While the place is open both finds are possible, and both must be sums that were possible at the start (in the same
    order, by going there step by step): the difference of the two pull energies is still what it was. -/
theorem open_place (K K0 U1 U2 V1 V2 : Int) (one : K + U1 = K0 + V1) (two : K + U2 = K0 + V2) :
    U1 - U2 = V1 - V2 := by omega

/-- If that difference changes along the way without turning back, the weight hasn't moved. -/
theorem no_step (D : Int → Int) (up : ∀ x y, x < y → D x < D y) (x x0 : Int) (same : D x = D x0) : x = x0 := by
  rcases Int.lt_trichotomy x x0 with h | h | h
  · have := up _ _ h; omega
  · exact h
  · have := up _ _ h; omega

/-- One key for both doors. A run in which the place is open and the weight has moved can't be, if energy keeps its
    chances; push kept on the mean asks for such a run. So the weight's shape of pull isn't one sure one. -/
theorem one_key (Run : Type) (openPlace moved sure : Run → Prop)
    (energy : ∀ r, sure r → openPlace r → ¬ moved r) (push : ∃ r, openPlace r ∧ moved r) :
    ¬ ∀ r, sure r := by
  intro s
  obtain ⟨r, o, m⟩ := push
  exact energy r (s r) o m

/-! ### 4. Nothing lost -/

/-- Plain: goes together with everything there is. -/
def Plain {A : Type} (mul : A → A → A) (g : A) : Prop := ∀ x, mul g x = mul x g

/-- A law that respects products and leaves nothing out (each thing is what some earlier thing became): plain stays
plain. -/
theorem plain_stays_plain {A : Type} (mul : A → A → A) (α β : A → A)
    (products : ∀ x y, α (mul x y) = mul (α x) (α y)) (back : ∀ x, α (β x) = x)
    (g : A) (h : Plain mul g) : Plain mul (α g) := by
  intro x
  rw [← back x, ← products, ← products, h]

/-- So what came to hang on a quantum place was never plain. -/
theorem follower_not_plain {A : Type} (mul : A → A → A) (α β : A → A)
    (products : ∀ x y, α (mul x y) = mul (α x) (α y)) (back : ∀ x, α (β x) = x)
    (g : A) (hangs : ∃ p, mul (α g) p ≠ mul p (α g)) : ¬ Plain mul g := by
  intro h
  obtain ⟨p, hp⟩ := hangs
  exact hp (plain_stays_plain mul α β products back g h p)

/-- The pull of a thing in two places: it goes by chance, or it follows the mean of all outcomes, or there is a shape for
    each outcome. No chance (nothing lost), the mean shut (1981): a shape for each. -/
theorem nothing_lost (chance mean each : Prop) (ways : chance ∨ mean ∨ each) (lost : ¬ chance) (y1981 : ¬ mean)
    : each := by
  rcases ways with h | h | h
  · exact absurd h lost
  · exact absurd h y1981
  · exact h
