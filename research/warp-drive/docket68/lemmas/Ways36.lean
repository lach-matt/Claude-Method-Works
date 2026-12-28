/-
Ways36.lean: the table's moves take any place and push that isn't nought to any other, in at most two kicks
(item 902, ways), checked by Lean 4, core only.  Any number n of letters, eight among them; R any commutative ring
in which what isn't nought can be divided by (the real numbers, the fractions).  W is the pairing.
The sums at the start are those of Law36.lean (item 899).
-/
open Lean.Grind
namespace Ways36
universe u
variable {R : Type u} [CommRing R]

def sum : (n : Nat) → (Fin n → R) → R
  | 0, _ => 0
  | n + 1, f => sum n (fun i => f i.castSucc) + f (Fin.last n)

theorem sum_zero (n : Nat) : sum n (fun _ => (0 : R)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sum, ih]; grind

theorem sum_add (n : Nat) (f g : Fin n → R) : sum n (fun i => f i + g i) = sum n f + sum n g := by
  induction n with
  | zero => simp only [sum]; grind
  | succ n ih => simp only [sum, ih]; grind

theorem mul_sum (n : Nat) (c : R) (f : Fin n → R) : c * sum n f = sum n (fun i => c * f i) := by
  induction n with
  | zero => simp only [sum]; grind
  | succ n ih => simp only [sum, ← ih]; grind

theorem sum_mul (n : Nat) (c : R) (f : Fin n → R) : sum n f * c = sum n (fun i => f i * c) := by
  induction n with
  | zero => simp only [sum]; grind
  | succ n ih => simp only [sum, ← ih]; grind

theorem sum_neg (n : Nat) (f : Fin n → R) : sum n (fun i => -f i) = -sum n f := by
  induction n with
  | zero => simp only [sum]; grind
  | succ n ih => simp only [sum, ih]; grind

theorem sum_comm (n m : Nat) (f : Fin n → Fin m → R) :
    sum n (fun i => sum m (fun j => f i j)) = sum m (fun j => sum n (fun i => f i j)) := by
  induction n with
  | zero => simp only [sum, sum_zero]
  | succ n ih => simp only [sum, ih, sum_add]

variable {n : Nat}
abbrev Letters (n : Nat) (R : Type u) := Fin n → R
abbrev Table (n : Nat) (R : Type u) := Fin n → Fin n → R

/-- the area between two places -/
def area (W : Table n R) (u v : Letters n R) : R := sum n (fun i => sum n (fun j => u i * W i j * v j))

theorem area_add_left (W : Table n R) (u v w : Letters n R) :
    area W (fun i => u i + v i) w = area W u w + area W v w := by
  simp only [area, ← sum_add]; congr 1; funext i; congr 1; funext j; grind

theorem area_add_right (W : Table n R) (u v w : Letters n R) :
    area W w (fun i => u i + v i) = area W w u + area W w v := by
  simp only [area, ← sum_add]; congr 1; funext i; congr 1; funext j; grind

theorem area_mul_left (W : Table n R) (c : R) (u w : Letters n R) :
    area W (fun i => c * u i) w = c * area W u w := by
  simp only [area, mul_sum]; congr 1; funext i; congr 1; funext j; grind

theorem area_mul_right (W : Table n R) (c : R) (u w : Letters n R) :
    area W w (fun i => c * u i) = c * area W w u := by
  simp only [area, mul_sum]; congr 1; funext i; congr 1; funext j; grind

/-- a pairing: opposite corners, so nothing has an area with itself -/
structure Pairing (W : Table n R) : Prop where
  opposite : ∀ u v, area W u v = -area W v u
  self : ∀ u, area W u u = 0

/-- opposite corners give both, where a half can be taken -/
theorem pairing_of_corners [NoNatZeroDivisors R] (W : Table n R) (h : ∀ i j, W i j = -W j i) : Pairing W := by
  have o : ∀ u v, area W u v = -area W v u := by
    intro u v
    simp only [area]
    rw [sum_comm, ← sum_neg]; congr 1; funext i; rw [← sum_neg]; congr 1; funext j; rw [h j i]; grind
  refine ⟨o, fun u => ?_⟩
  have := o u u
  have t : (2 : R) * area W u u = 0 := by grind
  grind

/-- one kick: along u, as much as the area between u and z, times c.  It is the move of one part, u with u. -/
def kick (W : Table n R) (u : Letters n R) (c : R) (z : Letters n R) : Letters n R :=
  fun i => z i + c * area W u z * u i

/-- a kick is a move: it keeps the area between any two places -/
theorem kick_keeps {W : Table n R} (h : Pairing W) (u : Letters n R) (c : R) (x y : Letters n R) :
    area W (kick W u c x) (kick W u c y) = area W x y := by
  have k : ∀ z, kick W u c z = fun i => z i + (c * area W u z) * u i := fun _ => rfl
  rw [k x, k y]
  simp only [area_add_left, area_add_right, area_mul_left, area_mul_right, h.self u]
  have := h.opposite x u
  grind

/-- where two places have an area between them, one kick leads from the one to the other -/
theorem one_kick {W : Table n R} (h : Pairing W) (x y : Letters n R) (c : R) (hc : c * area W y x = 1) :
    kick W (fun i => y i - x i) c x = y := by
  have e : (fun i => y i - x i) = fun i => y i + (-1 : R) * x i := by funext i; grind
  funext i
  simp only [kick]
  rw [e, area_add_left, area_mul_left, h.self x]
  have : c * (area W y x + -1 * 0) = 1 := by grind
  rw [this]; grind

/-- two places always have a common partner -/
theorem partner {W : Table n R} (x y a b : Letters n R) (ha : area W x a ≠ 0) (hb : area W b y ≠ 0) :
    ∃ m, area W x m ≠ 0 ∧ area W m y ≠ 0 := by
  by_cases h1 : area W a y = 0
  · by_cases h2 : area W x b = 0
    · refine ⟨fun i => a i + b i, ?_, ?_⟩
      · rw [area_add_right, h2]; intro q; apply ha; grind
      · rw [area_add_left, h1]; intro q; apply hb; grind
    · exact ⟨b, h2, hb⟩
  · exact ⟨a, ha, h1⟩

/-- **Reach.** In a pairing nowhere nought any place leads to any other by at most two kicks. -/
theorem reach {W : Table n R} (h : Pairing W) (inv : ∀ r : R, r ≠ 0 → ∃ c, c * r = 1)
    (x y a b : Letters n R) (ha : area W x a ≠ 0) (hb : area W b y ≠ 0) :
    ∃ u c v d, kick W v d (kick W u c x) = y := by
  obtain ⟨m, h1, h2⟩ := partner x y a b ha hb
  have h1' : area W m x ≠ 0 := by intro q; apply h1; rw [h.opposite, q]; grind
  have h2' : area W y m ≠ 0 := by intro q; apply h2; rw [h.opposite, q]; grind
  obtain ⟨c, hc⟩ := inv _ h1'
  obtain ⟨d, hd⟩ := inv _ h2'
  exact ⟨_, c, _, d, by rw [one_kick h x m c hc, one_kick h m y d hd]⟩

/-- nought stays nought, whatever the kick -/
theorem still_centre (W : Table n R) (u : Letters n R) (c : R) : kick W u c (fun _ => 0) = fun _ => 0 := by
  have : area W u (fun _ => (0 : R)) = 0 := by
    have q := area_mul_right W (0 : R) (fun _ => 0) u
    have e : (fun _ : Fin n => (0 : R) * 0) = fun _ => 0 := by funext i; grind
    rw [e] at q; rw [q]; grind
  funext i; simp only [kick, this]; grind

/-- control: with equal corners a kick does not keep what lies between two places -/
theorem control_equal_corners : ∃ (W : Table 2 Int) (u x y : Letters 2 Int), (∀ i j, W i j = W j i) ∧
    area W (kick W u 1 x) (kick W u 1 y) ≠ area W x y :=
  ⟨fun i j => if i = j then 1 else 0, fun _ => 1, fun _ => 1, fun _ => 1, by decide, by decide⟩

/-- the counts: an address 8 + 28; 26 say where, ten say what; four sheets of nine numbers -/
theorem counts : 8 + 8 * 7 / 2 = 36 ∧ 4 + 4 * 4 + 4 * 3 / 2 = 26 ∧ 36 - 26 = 4 * 5 / 2 ∧ 4 * 9 = 36 := by decide

#print axioms reach
#print axioms kick_keeps
#print axioms still_centre
end Ways36
