/- Sym961.lean -- item 961, direction C: the turn of the four hidden ways.  Lean 4 core only. -/

/-- A spot in the four hidden ways: the depth, and one way across each wall. -/
structure Spot where
  z : Int
  a : Int
  b : Int
  c : Int
deriving DecidableEq

/-- The turn: the depth to its other side, each wall's way to the next one's other side. -/
def T (p : Spot) : Spot := ⟨-p.z, -p.c, -p.a, -p.b⟩

/-- Six turns bring every spot back. -/
theorem six_back (p : Spot) : T (T (T (T (T (T p))))) = p := by
  cases p; simp [T]

/-- Three of them turn every way round: both sides of every sheet are traded. -/
theorem three_turn_all (p : Spot) : T (T (T p)) = ⟨-p.z, -p.a, -p.b, -p.c⟩ := by
  cases p; simp [T]

/-- Our place is the only one that the turn leaves where it is. -/
theorem only_home (p : Spot) (h : T p = p) : p = ⟨0, 0, 0, 0⟩ := by
  cases p with
  | mk z a b c =>
    simp only [T, Spot.mk.injEq] at h ⊢
    obtain ⟨h1, h2, h3, h4⟩ := h
    refine ⟨by omega, by omega, by omega, by omega⟩

/-- Whatever a shape has at one spot along a wall's way it has at six, both sides of all three, if the turn keeps it. -/
theorem all_six (S : Spot → Prop) (keep : ∀ p, S p → S (T p)) (d : Int) (h : S ⟨0, d, 0, 0⟩) :
    S ⟨0, 0, -d, 0⟩ ∧ S ⟨0, 0, 0, d⟩ ∧ S ⟨0, -d, 0, 0⟩ ∧ S ⟨0, 0, d, 0⟩ ∧ S ⟨0, 0, 0, -d⟩ := by
  have h1 := keep _ h
  have h2 := keep _ h1
  have h3 := keep _ h2
  have h4 := keep _ h3
  have h5 := keep _ h4
  simp [T] at h1 h2 h3 h4 h5
  exact ⟨h1, h2, h3, h4, h5⟩

/-- And the six are six: no two are one place. -/
theorem six_apart (d : Int) (h : d ≠ 0) :
    [(⟨0, d, 0, 0⟩ : Spot), ⟨0, 0, -d, 0⟩, ⟨0, 0, 0, d⟩, ⟨0, -d, 0, 0⟩, ⟨0, 0, d, 0⟩, ⟨0, 0, 0, -d⟩].Nodup := by
  simp [Spot.mk.injEq]
  omega

/-- A law that treats every wall alike doesn't make them alike: the law "each wall pushes outward" is kept by every
trade, and a shape with three unlike pushes obeys it. -/
theorem law_alike_shape_not :
    ∃ law : Int → Int → Int → Prop, (∀ a b c, law a b c → law c a b ∧ law b a c) ∧ law 1 2 3 :=
  ⟨fun a b c => 0 < a ∧ 0 < b ∧ 0 < c, fun _ _ _ h => ⟨⟨h.2.2, h.1, h.2.1⟩, ⟨h.2.1, h.1, h.2.2⟩⟩, by decide⟩

/-- One constant in the four rooms round two sheets, slopes s, s+u, s+v, s+u+v (squares A, A+2su+U, ...): the sheets
stand square, uv = 0, whatever their pushes U and V. -/
theorem square_not_alike (A su sv uv U V : Int) (h1 : A + 2 * su + U = A) (h2 : A + 2 * sv + V = A)
    (h3 : A + 2 * su + U + 2 * sv + V + 2 * uv = A) : uv = 0 := by omega

/-- An angle, all its rests alike: one constant in every room.  Behind a wall with slopes -k, k no further one pushes
outward. -/
theorem angle_no_row (k m : Int) (hk : 0 < k) (same : m * m = k * k) (out : k < m) : False := by
  have := Int.mul_lt_mul_of_pos_left out hk
  have h2 : k * m < m * m := Int.mul_lt_mul_of_pos_right out (Int.lt_trans hk out)
  omega

/-- A guarded field that steps by q at each wall, from -q/2, q/2 to 3q/2, and weighs in as its square: the slope behind
the second like wall is less, so that wall would have to pull (all numbers times four). -/
theorem guard_no_row (K c q s1 s2 : Int) (hc : 0 < c) (hq : 0 < q) (h1 : s1 * s1 = K - c * (q * q))
    (h2 : s2 * s2 = K - c * (3 * q * (3 * q))) (p1 : 0 < s1) (out : s1 < s2) : False := by
  have a : s1 * s1 < s2 * s2 := by
    have x := Int.mul_lt_mul_of_pos_left out p1
    have y : s1 * s2 < s2 * s2 := Int.mul_lt_mul_of_pos_right out (Int.lt_trans p1 out)
    omega
  have b : 0 < c * (q * q) := Int.mul_pos hc (Int.mul_pos hq hq)
  have e : c * (3 * q * (3 * q)) = 9 * (c * (q * q)) := by grind
  omega

/-- One such field for all three walls would leave the home rooms unlike. -/
theorem one_field_unlike : ∃ a b c x y w : Int, (a * a = 1 ∧ b * b = 1 ∧ c * c = 1) ∧ (x * x = 1 ∧ y * y = 1 ∧ w * w = 1)
    ∧ (a + b + c) * (a + b + c) ≠ (x + y + w) * (x + y + w) :=
  ⟨1, 1, 1, 1, 1, -1, by decide, by decide, by decide⟩

/-- Two centres are one too many: a factor that grows outward from 0 can't also be alike about another place c. -/
theorem one_centre (f : Int → Int) (c : Int) (hc : 0 < c) (h1 : ∀ y, f (2 * c - y) = f y)
    (grow : ∀ x y, 0 ≤ x → x < y → f x < f y) : False := by
  have a := h1 0
  have b := grow 0 (2 * c) (Int.le_refl 0) (by omega)
  simp at a
  omega

/-- Past a like further sheet along each wall lies a room with slopes 3, 3, 3 for 1, 1, 1: three times the bend. -/
theorem three_times (k : Int) : (3 * k) * (3 * k) + (3 * k) * (3 * k) + (3 * k) * (3 * k)
    = 3 * 3 * (k * k + k * k + k * k) := by grind

/-- The light field goes on by a sixth at each turn: only every sixth power comes back whole. -/
theorem sixth_power (p : Nat) (h : p * 1 % 6 = 0) (hp : 0 < p) : 6 ≤ p := by omega

/-- Kept by the third of a turn and by one half turn, a power is a multiple of six. -/
theorem third_and_half (p : Nat) (h3 : p % 3 = 0) (h2 : p % 2 = 0) : p % 6 = 0 := by omega

#print axioms all_six
#print axioms guard_no_row

/- broken copies -/
--BAD theorem b1 (p : Spot) : T (T (T p)) = p := by cases p; simp [T]
--BAD theorem b2 (S : Spot → Prop) (d : Int) (h : S ⟨0, d, 0, 0⟩) : S ⟨0, 0, d, 0⟩ := by exact h
--BAD theorem b3 (d : Int) : [(⟨0, d, 0, 0⟩ : Spot), ⟨0, 0, -d, 0⟩].Nodup := by simp [Spot.mk.injEq]; omega
--BAD theorem b4 : ∀ law : Int → Int → Int → Prop, (∀ a b c, law a b c → law c a b) → ∀ a b c, law a b c → a = b := by
--+ intro law h a b c l; exact absurd l (by simp)
--BAD theorem b5 (A su sv uv U V : Int) (h1 : A + 2 * su + U = A) (h2 : A + 2 * sv + V = A)
--+ (h3 : A + 2 * su + U + 2 * sv + V + 2 * uv = A) : U = V := by omega
--BAD theorem b6 (k m : Int) (hk : 0 < k) (out : k < m) : False := by omega
--BAD theorem b7 (K c q s1 s2 : Int) (hc : c < 0) (hq : 0 < q) (h1 : s1 * s1 = K - c * (q * q))
--+ (h2 : s2 * s2 = K - c * (3 * q * (3 * q))) (p1 : 0 < s1) (out : s1 < s2) : False := by
--+ have b : c * (q * q) < 0 := by grind
--+ omega
--BAD theorem b8 (f : Int → Int) (c : Int) (hc : 0 < c) (h0 : ∀ y, f (-y) = f y)
--+ (grow : ∀ x y, 0 ≤ x → x < y → f x < f y) : False := by have := grow 0 (2 * c) (Int.le_refl 0) (by omega); omega
--BAD theorem b9 (p : Nat) (h : p % 3 = 0) (hp : 0 < p) : 6 ≤ p := by omega
