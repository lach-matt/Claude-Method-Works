/- Cloud972.lean -- item 972: gravity's cloud and the bulk's shape.  Lean 4 core only.
   Om: how many times slower clocks go at a hidden place than here (the pace is 1/Om); ps = Om^(-3): gravity's held wave
   in eight directions; its square is the cloud. -/

/-- The kernel, point by point and way by way.  p is the held wave with Om^3 p = 1; p1, p2 its slope and bend along one
    hidden way, o1, o2 those of Om (h1, h2: the first and second slope of Om^3 p = 1).  Then the hill that holds the
    wave, p2/p, is 12 (o1/Om)^2 - 3 o2/Om: made of the shape alone. -/
theorem kernel (Om o1 o2 p p1 p2 : Rat) (pos : Om ≠ 0) (h1 : 3 * Om ^ 2 * o1 * p + Om ^ 3 * p1 = 0)
    (h2 : 6 * Om * o1 ^ 2 * p + 3 * Om ^ 2 * o2 * p + 6 * Om ^ 2 * o1 * p1 + Om ^ 3 * p2 = 0) :
    Om ^ 2 * p2 = (12 * o1 ^ 2 - 3 * Om * o2) * p := by grind

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with j | j
  · exact Int.mul_nonneg j j
  · exact Int.mul_nonneg_of_nonpos_of_nonpos j j

theorem grow {a b c d : Int} (h : a < b) (k : c < d) (ha : 0 ≤ a) (hc : 0 ≤ c) : a * c < b * d := by
  have h1 := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h) hc
  have h2 := Int.mul_lt_mul_of_pos_left k (show 0 < b by omega)
  omega

/-- The shape read back from the cloud: two paces above nought with one cloud (sixth power) are one pace. -/
theorem read_back (x y : Int) (hx : 0 < x) (hy : 0 < y) (h : x * x * x * (x * x * x) = y * y * y * (y * y * y)) :
    x = y := by
  have key : ∀ a b : Int, 0 < a → a < b → a * a * a * (a * a * a) < b * b * b * (b * b * b) := by
    intro a b ha hab
    have s : a * a < b * b := grow hab hab (by omega) (by omega)
    have c : a * a * a < b * b * b := grow s hab (sq_nonneg a) (by omega)
    have p : 0 ≤ a * a * a := Int.mul_nonneg (sq_nonneg a) (by omega)
    exact grow c c p p
  rcases Int.lt_trichotomy x y with k | k | k
  · have := key x y hx k; omega
  · exact k
  · have := key y x hy k; omega

/-- Places joined by links, each link (a, b, k) with a strength k.  What a wave f costs: the sum of k (f a - f b)^2. -/
def cost (f : Nat → Int) : List (Nat × Nat × Int) → Int
  | [] => 0
  | (a, b, k) :: r => k * ((f a - f b) * (f a - f b)) + cost f r

inductive Joined (E : List (Nat × Nat × Int)) : Nat → Nat → Prop
  | here (a) : Joined E a a
  | on {a b c k} : Joined E a b → (b, c, k) ∈ E → Joined E a c
  | back {a b c k} : Joined E a b → (c, b, k) ∈ E → Joined E a c

theorem cost_nonneg (f : Nat → Int) : ∀ E : List (Nat × Nat × Int), (∀ e ∈ E, 0 < e.2.2) → 0 ≤ cost f E := by
  intro E
  induction E with
  | nil => intro _; exact Int.le_refl 0
  | cons e r ih =>
    intro h
    obtain ⟨a, b, k⟩ := e
    have h1 : 0 < k := h (a, b, k) (by simp)
    have h2 := ih (fun e he => h e (by simp [he]))
    have h3 := Int.mul_nonneg (Int.le_of_lt h1) (sq_nonneg (f a - f b))
    show 0 ≤ k * ((f a - f b) * (f a - f b)) + cost f r
    omega

theorem no_cost_no_step (f : Nat → Int) : ∀ E : List (Nat × Nat × Int), (∀ e ∈ E, 0 < e.2.2) → cost f E = 0 →
    ∀ a b k, (a, b, k) ∈ E → f a = f b := by
  intro E
  induction E with
  | nil => intro _ _ a b k h; simp at h
  | cons e r ih =>
    intro h z a b k m
    obtain ⟨a', b', k'⟩ := e
    have h1 : 0 < k' := h (a', b', k') (by simp)
    have hr : ∀ e ∈ r, 0 < e.2.2 := fun e he => h e (by simp [he])
    have h2 := cost_nonneg f r hr
    have h3 := Int.mul_nonneg (Int.le_of_lt h1) (sq_nonneg (f a' - f b'))
    have z' : k' * ((f a' - f b') * (f a' - f b')) + cost f r = 0 := z
    have z1 : k' * ((f a' - f b') * (f a' - f b')) = 0 := by omega
    have z2 : cost f r = 0 := by omega
    rcases List.mem_cons.mp m with q | q
    · have e1 : a = a' := by injection q
      have e2 : b = b' := by injection q with _ q; injection q
      subst e1; subst e2
      rcases Int.mul_eq_zero.mp z1 with w | w
      · omega
      · rcases Int.mul_eq_zero.mp w with v | v <;> omega
    · exact ih hr z2 a b k q

/-- Exactly one: a wave that costs nothing (no weight) is the same at every two places that are joined at all. -/
theorem one_held_wave (f : Nat → Int) (E : List (Nat × Nat × Int)) (h : ∀ e ∈ E, 0 < e.2.2) (z : cost f E = 0) :
    ∀ a b, Joined E a b → f a = f b := by
  intro a b j
  induction j with
  | here => rfl
  | on _ m ih => rw [ih]; exact no_cost_no_step f E h z _ _ _ m
  | back _ m ih => rw [ih]; exact (no_cost_no_step f E h z _ _ _ m).symm

/-- Two pieces that nothing joins hold two: here a wave without cost that is 1 on one piece and 0 on the other. -/
theorem two_pieces_two_waves : cost (fun n => if n < 2 then 1 else 0) [(0, 1, 5), (2, 3, 7)] = 0 := by decide

/-- Sums over places with a share w of the cloud: S0 = all, S1 = with p, S2 = with p^2. -/
def S0 : List (Int × Int) → Int
  | [] => 0
  | (w, _) :: r => w + S0 r
def S1 : List (Int × Int) → Int
  | [] => 0
  | (w, p) :: r => w * p + S1 r
def S2 : List (Int × Int) → Int
  | [] => 0
  | (w, p) :: r => w * (p * p) + S2 r

theorem spread_sum (a b : Int) : ∀ L : List (Int × Int), (∀ x ∈ L, 0 ≤ x.1) →
    0 ≤ a * a * S2 L - 2 * a * b * S1 L + b * b * S0 L := by
  intro L
  induction L with
  | nil => intro _; simp [S0, S1, S2]
  | cons e r ih =>
    intro h
    obtain ⟨w, p⟩ := e
    have h1 : 0 ≤ w := h (w, p) (by simp)
    have h2 := ih (fun x hx => h x (by simp [hx]))
    have h3 := Int.mul_nonneg h1 (sq_nonneg (a * p - b))
    have e : a * a * S2 ((w, p) :: r) - 2 * a * b * S1 ((w, p) :: r) + b * b * S0 ((w, p) :: r) =
        w * ((a * p - b) * (a * p - b)) + (a * a * S2 r - 2 * a * b * S1 r + b * b * S0 r) := by
      simp only [S0, S1, S2]; grind
    rw [e]; omega

/-- The limit on the cloud: over any region, (the chance of being there)^2 is at most (the cloud's room there) times
    (the chance of being back after twice as long). -/
theorem share_at_least (L : List (Int × Int)) (h : ∀ x ∈ L, 0 ≤ x.1) (pos : 0 < S0 L) :
    S1 L * S1 L ≤ S0 L * S2 L := by
  have k := spread_sum (S0 L) (S1 L) L h
  have e : S0 L * S0 L * S2 L - 2 * S0 L * S1 L * S1 L + S1 L * S1 L * S0 L =
      S0 L * (S0 L * S2 L - S1 L * S1 L) := by grind
  rw [e] at k
  rcases Int.lt_or_le (S0 L * S2 L) (S1 L * S1 L) with q | q
  · have : S0 L * (S0 L * S2 L - S1 L * S1 L) < 0 := Int.mul_neg_of_pos_of_neg pos (by omega)
    omega
  · exact q

/-- No net flow: if between any two places as many go over as come back, what a place holds doesn't change. -/
theorem nothing_changes (w : Nat → Int) (p : Nat → Nat → Int) (bal : ∀ a b, w a * p a b = w b * p b a) (a : Nat) :
    ∀ L : List Nat, (L.map (fun b => w b * p b a - w a * p a b)).sum = 0 := by
  intro L
  induction L with
  | nil => rfl
  | cons b r ih => simp only [List.map_cons, List.sum_cons, ih]; have := bal a b; omega

/-- One field makes one sheet: the bends it can give along two ways and askew are a square, so a square crossing, bent
    along both ways and not askew, asks for a second field. -/
theorem one_field_one_sheet (k s t a b : Int) (ha : k * (s * s) = a) (hb : k * (t * t) = b) (no : k * (s * t) = 0)
    (pa : 0 < a) (pb : 0 < b) : False := by
  have e : a * b = (k * (s * t)) * (k * (s * t)) := by subst ha; subst hb; grind
  rw [no] at e
  have := Int.mul_pos pa pb
  omega

/-- Fields that turn can only bend the pace one way: along any way (x, y) the bend is a sum of squares. -/
theorem turns_bend_one_way (x y s1 t1 s2 t2 : Int) :
    0 ≤ x * x * (s1 * s1 + s2 * s2) + 2 * x * y * (s1 * t1 + s2 * t2) + y * y * (t1 * t1 + t2 * t2) := by
  have h1 := sq_nonneg (x * s1 + y * t1)
  have h2 := sq_nonneg (x * s2 + y * t2)
  have e : x * x * (s1 * s1 + s2 * s2) + 2 * x * y * (s1 * t1 + s2 * t2) + y * y * (t1 * t1 + t2 * t2) =
      (x * s1 + y * t1) * (x * s1 + y * t1) + (x * s2 + y * t2) * (x * s2 + y * t2) := by grind
  rw [e]; omega

/-- Close up gravity is never weaker: the held wave gives 1, every loose one adds something not below nought. -/
theorem never_weaker : ∀ L : List Int, (∀ x ∈ L, 0 ≤ x) → 1 ≤ 1 + L.sum := by
  intro L
  induction L with
  | nil => intro _; simp
  | cons b r ih =>
    intro h
    have h1 : 0 ≤ b := h b (by simp)
    have h2 := ih (fun x hx => h x (by simp [hx]))
    simp only [List.sum_cons]; omega

/- broken copies -/
--BAD theorem b1 (Om o1 o2 p p1 p2 : Rat) (pos : Om ≠ 0) (h1 : 3 * Om ^ 2 * o1 * p + Om ^ 3 * p1 = 0)
--+ (h2 : 6 * Om * o1 ^ 2 * p + 3 * Om ^ 2 * o2 * p + 6 * Om ^ 2 * o1 * p1 + Om ^ 3 * p2 = 0) :
--+ Om ^ 2 * p2 = (6 * o1 ^ 2 - 3 * Om * o2) * p := by grind
--BAD theorem b2 : cost (fun n => if n < 2 then 1 else 0) [(0, 1, 5), (1, 2, 1), (2, 3, 7)] = 0 := by decide
--BAD theorem b3 (x y : Int) (h : x * x * x * (x * x * x) = y * y * y * (y * y * y)) : x = y := by omega
--BAD theorem b4 : S1 [(1, 1), (1, 3)] * S1 [(1, 1), (1, 3)] ≤ S2 [(1, 1), (1, 3)] := by decide
--BAD theorem b5 (k s t a b : Int) (ha : k * (s * s) = a) (hb : k * (t * t) = b) (no : k * (s * t) = 0)
--+ (pa : 0 < a) : False := by omega
--BAD theorem b6 (w : Nat → Int) (p : Nat → Nat → Int) (a b : Nat) : w b * p b a - w a * p a b = 0 := by omega
--BAD theorem b7 : ∀ x y s1 t1 s2 t2 : Fin 3, 0 ≤ (x * x * (s1 * s1) : Int) - (y * y * (t2 * t2) : Int) := by decide
--BAD theorem b8 : 1 ≤ 1 + ([-2, 1] : List Int).sum := by decide
