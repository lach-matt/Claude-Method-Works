/-
Law36.lean: the law that joins gravity's 36 parts to the table's 36 moves (item 899), checked by Lean 4, core only.
Every theorem in sections 1 to 5 holds for every commutative ring R, the real numbers among them; where squares must
not be negative R is ordered, where a half is taken 2 x = 0 has to give x = 0.  Sizes n are any, eight among them.
Section 6 is whole-number tables.  A linear rule is given on all tables; one given on parts only extends to all by
X -> rule((X + X^T)/2), so nothing is lost.
W is the pairing that is kept, P its inverse, the pairing that drives: z' = P S z.
-/
open Lean.Grind
namespace Law36
universe u

/-! ## 0. Finite sums and square tables -/
section Tables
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

theorem sum_one (n : Nat) (a : Fin n) (f : Fin n → R) : sum n (fun k => if k = a then f k else 0) = f a := by
  induction n with
  | zero => exact a.elim0
  | succ n ih =>
    simp only [sum]
    by_cases ha : a.val < n
    · obtain ⟨b, rfl⟩ : ∃ b : Fin n, a = b.castSucc := ⟨⟨a.val, ha⟩, rfl⟩
      have h : ∀ i : Fin n, (i.castSucc = b.castSucc) = (i = b) := by
        intro i; apply propext; simp only [Fin.ext_iff, Fin.val_castSucc]
      have hl : ¬ (Fin.last n = b.castSucc) := by
        intro e; have := congrArg Fin.val e; simp at this; omega
      simp only [h, hl, if_false, ih b (fun i => f i.castSucc)]; grind
    · obtain rfl : a = Fin.last n := by apply Fin.ext; simp; omega
      have h : ∀ i : Fin n, ¬ (i.castSucc = Fin.last n) := by
        intro i e; have := congrArg Fin.val e; simp at this; omega
      simp only [h, if_false, if_true, sum_zero]; grind

abbrev Table (n : Nat) (R : Type u) := Fin n → Fin n → R
variable {n : Nat}

def mul (A B : Table n R) : Table n R := fun i j => sum n (fun k => A i k * B k j)
def tr (A : Table n R) : Table n R := fun i j => A j i
def add (A B : Table n R) : Table n R := fun i j => A i j + B i j
def sub (A B : Table n R) : Table n R := fun i j => A i j - B i j
def neg (A : Table n R) : Table n R := fun i j => -A i j
def smul (c : R) (A : Table n R) : Table n R := fun i j => c * A i j
def one : Table n R := fun i j => if i = j then 1 else 0
def nought : Table n R := fun _ _ => 0

theorem mul_assoc (A B C : Table n R) : mul (mul A B) C = mul A (mul B C) := by
  funext i j
  simp only [mul, sum_mul, mul_sum]
  rw [sum_comm]
  congr 1; funext k; congr 1; funext l; grind

theorem one_mul (A : Table n R) : mul one A = A := by
  funext i j
  have h : (fun k => (if i = k then (1 : R) else 0) * A k j) = fun k => if k = i then A k j else 0 := by
    funext k; by_cases e : i = k
    · subst e; simp; grind
    · have e' : ¬ k = i := fun q => e q.symm
      simp [e, e']; grind
  simp only [mul, one, h, sum_one]

theorem tr_mul (A B : Table n R) : tr (mul A B) = mul (tr B) (tr A) := by
  funext i j; simp only [tr, mul]; congr 1; funext k; grind

theorem tr_one : tr (one : Table n R) = one := by
  funext i j; simp only [tr, one]; by_cases e : i = j
  · subst e; rfl
  · have e' : ¬ j = i := fun q => e q.symm
    simp [e, e']

theorem mul_one (A : Table n R) : mul A one = A := by
  have h := congrArg tr (one_mul (tr A)); rw [tr_mul, tr_one] at h; exact h

theorem neg_mul (A B : Table n R) : mul (neg A) B = neg (mul A B) := by
  funext i j; simp only [mul, neg, ← sum_neg]; congr 1; funext k; grind

theorem mul_neg (A B : Table n R) : mul A (neg B) = neg (mul A B) := by
  funext i j; simp only [mul, neg, ← sum_neg]; congr 1; funext k; grind

theorem mul_sub (A B C : Table n R) : mul A (sub B C) = sub (mul A B) (mul A C) := by
  funext i j; simp only [mul, sub]
  have : (fun k => A i k * (B k j - C k j)) = fun k => A i k * B k j + -(A i k * C k j) := by funext k; grind
  rw [this, sum_add, sum_neg]; grind

theorem neg_neg (A : Table n R) : neg (neg A) = A := by funext i j; simp only [neg]; grind
end Tables

/-! ## 1. T1: all 36 to all 36 -/
section T1
variable {R : Type u} [CommRing R] {n : Nat}

/-- a pairing nowhere nought: W has opposite corners and an inverse P -/
structure Pairing (n : Nat) (R : Type u) [CommRing R] where
  W : Table n R
  P : Table n R
  opposite : tr W = neg W
  left : mul P W = one
  right : mul W P = one

/-- the flow z' = X z keeps W(u, v) for any two of its paths -/
def Keeps (W X : Table n R) : Prop := add (mul (tr X) W) (mul W X) = nought
/-- a part: a form with equal corners -/
def Part (S : Table n R) : Prop := tr S = S

theorem Pairing.oppositeP (J : Pairing n R) : tr J.P = neg J.P := by
  have h : mul (neg J.W) (tr J.P) = one := by rw [← J.opposite, ← tr_mul, J.left, tr_one]
  have h2 : mul J.P (mul (neg J.W) (tr J.P)) = J.P := by rw [h, mul_one]
  rw [neg_mul, mul_neg, ← mul_assoc, J.left, one_mul] at h2
  rw [← neg_neg (tr J.P), h2]

/-- each part makes a move that keeps the pairing -/
theorem part_makes_move (J : Pairing n R) {S : Table n R} (h : Part S) : Keeps J.W (mul J.P S) := by
  unfold Keeps
  rw [tr_mul, h, J.oppositeP, mul_neg, neg_mul, mul_assoc, J.left, mul_one, ← mul_assoc, J.right, one_mul]
  funext i j; simp only [add, neg, nought]; grind

/-- each move that keeps the pairing comes from a part -/
theorem move_has_part (J : Pairing n R) {X : Table n R} (h : Keeps J.W X) : Part (mul J.W X) := by
  unfold Part
  rw [tr_mul, J.opposite, mul_neg]
  funext i j; have := congrFun (congrFun h i) j; simp only [add, neg, nought] at *; grind

/-- there and back is nothing: one to one, all to all -/
theorem there_and_back (J : Pairing n R) (S : Table n R) : mul J.W (mul J.P S) = S := by
  rw [← mul_assoc, J.right, one_mul]
theorem back_and_there (J : Pairing n R) (X : Table n R) : mul J.P (mul J.W X) = X := by
  rw [← mul_assoc, J.left, one_mul]

/-- T1 and "36 is all": a flow keeps the pairing if and only if it comes from a part, and from one part only -/
theorem all_to_all (J : Pairing n R) (X : Table n R) :
    Keeps J.W X ↔ ∃ S, Part S ∧ X = mul J.P S ∧ ∀ T, X = mul J.P T → T = S := by
  constructor
  · intro h
    refine ⟨mul J.W X, move_has_part J h, (back_and_there J X).symm, ?_⟩
    intro T e; rw [e, there_and_back]
  · rintro ⟨S, hS, rfl, _⟩; exact part_makes_move J hS

omit [CommRing R] in
/-- a part is what stands on and over the diagonal, freely chosen -/
theorem parts_are_free (f : Fin n → Fin n → R) : ∃ S, Part S ∧ (∀ i j, i ≤ j → S i j = f i j) ∧
    ∀ T, Part T → (∀ i j, i ≤ j → T i j = f i j) → T = S := by
  refine ⟨fun i j => if i ≤ j then f i j else f j i, ?_, ?_, ?_⟩
  · funext i j; simp only [tr]
    by_cases a : i ≤ j <;> by_cases b : j ≤ i
    · have : i = j := Fin.le_antisymm a b
      subst this; rfl
    · simp [a, b]
    · simp [a, b]
    · omega
  · intro i j h; simp [h]
  · intro T hT h; funext i j
    by_cases a : i ≤ j
    · simp [a, h i j a]
    · have b : j ≤ i := by omega
      have := congrFun (congrFun hT i) j
      simp only [tr] at this; simp [a, ← this, h j i b]

def places (p : Fin 8 → Fin 8 → Bool) : Nat :=
  ((List.finRange 8).map fun i => ((List.finRange 8).filter fun j => decide (i ≤ j) && p i j).length).sum
theorem thirty_six : places (fun _ _ => true) = 36 := by decide
theorem ten_sixteen_ten : places (fun _ j => decide (j < 4)) = 10
    ∧ places (fun i j => decide (i < 4) && decide (4 ≤ j)) = 16
    ∧ places (fun i _ => decide (4 ≤ i)) = 10 := by decide
end T1

/-! ## 2. T2: part and move turn alike; T4: brackets, and no energy lost -/
section T2
variable {R : Type u} [CommRing R] {n : Nat}

/-- turn the letters by any A (with B its inverse) that keeps the pairing: part and move turn alike -/
theorem alike (J : Pairing n R) {A B S : Table n R} (hAB : mul A B = one)
    (hA : mul (tr A) (mul J.W A) = J.W) : mul J.P (mul (tr B) (mul S B)) = mul A (mul (mul J.P S) B) := by
  have h1 : mul (tr B) (tr A) = one := by rw [← tr_mul, hAB, tr_one]
  have h2 : mul J.W A = mul (tr B) J.W := by
    have := congrArg (mul (tr B)) hA; rwa [← mul_assoc, h1, one_mul] at this
  have h3 : mul A J.P = mul J.P (tr B) := by
    have := congrArg (fun q => mul J.P (mul q J.P)) h2
    simp only [mul_assoc, J.right, mul_one] at this
    rw [← this, ← mul_assoc, J.left, one_mul]
  rw [← mul_assoc, ← h3]; simp only [mul_assoc]

/-- the bracket of two energies, z.S z / 2 and z.T z / 2, as a form -/
def bracket (P S T : Table n R) : Table n R := sub (mul S (mul P T)) (mul T (mul P S))

theorem bracket_is_part (J : Pairing n R) {S T : Table n R} (hS : Part S) (hT : Part T) :
    Part (bracket J.P S T) := by
  have h : ∀ A B : Table n R, Part A → Part B → tr (mul A (mul J.P B)) = neg (mul B (mul J.P A)) := by
    intro A B hA hB; rw [tr_mul, tr_mul, hA, hB, J.oppositeP, mul_neg, neg_mul, mul_assoc]
  have e1 := h S T hS hT
  have e2 := h T S hT hS
  funext i j
  have e1 := congrFun (congrFun e1 i) j
  have e2 := congrFun (congrFun e2 i) j
  simp only [bracket, tr, sub, neg] at *; grind

/-- the bracket of two moves is the move of the bracket of their energies -/
theorem brackets_agree (P S T : Table n R) :
    sub (mul (mul P S) (mul P T)) (mul (mul P T) (mul P S)) = mul P (bracket P S T) := by
  simp only [bracket, mul_sub, mul_assoc]

/-- v . P w -/
def form (P : Table n R) (v w : Fin n → R) : R := sum n fun i => sum n fun j => v i * P i j * w j
def unit (a : Fin n) : Fin n → R := fun i => if i = a then 1 else 0

theorem form_unit (P : Table n R) (a b : Fin n) : form P (unit a) (unit b) = P a b := by
  have h : (fun i => sum n fun j => unit a i * P i j * unit b j) = fun i => if i = a then P i b else 0 := by
    funext i
    have : (fun j => unit a i * P i j * unit b j) = fun j => if j = b then unit a i * P i j else 0 := by
      funext j; by_cases e : j = b <;> simp [unit, e] <;> grind
    rw [this, sum_one]; by_cases e : i = a <;> simp [unit, e] <;> grind
  simp only [form, h, sum_one]

theorem form_add (P : Table n R) (v w : Fin n → R) :
    form P (fun i => v i + w i) (fun i => v i + w i) = form P v v + form P v w + form P w v + form P w w := by
  simp only [form, ← sum_add]; congr 1; funext i; congr 1; funext j; grind

/-- T0: a flow that runs by P times the slope v of its energy changes that energy at the rate v . P v.
    If that is nought for every slope, P is a pairing. -/
theorem no_loss_needs_a_pairing (P : Table n R) (h : ∀ v, form P v v = 0) : tr P = neg P := by
  funext i j
  have := form_add P (unit i) (unit j)
  rw [h, h, h, form_unit, form_unit] at this; simp only [tr, neg]; grind

/-- and a pairing loses nothing -/
theorem a_pairing_loses_nothing [NoNatZeroDivisors R] (P : Table n R) (h : tr P = neg P) (v : Fin n → R) :
    form P v v = 0 := by
  have : form P v v = -form P v v := by
    conv => lhs; rw [form, sum_comm]
    simp only [form, ← sum_neg]; congr 1; funext i; congr 1; funext j
    have := congrFun (congrFun h i) j; simp only [tr, neg] at this; grind
  grind
end T2

/-! ## 3. T2, the only rule: with the standard pairing (partner s i, sign e i), for any number of letters -/
section Only
variable {R : Type u} [CommRing R] {n : Nat}

/-- the standard pairing: each letter has one partner -/
structure Partners (n : Nat) (R : Type u) [CommRing R] where
  s : Fin n → Fin n
  e : Fin n → R
  back : ∀ i, s (s i) = i
  other : ∀ i, s i ≠ i
  sign : ∀ i, e (s i) = -e i
  size : ∀ i, e i * e i = 1

def Partners.P (q : Partners n R) : Table n R := fun i j => if j = q.s i then q.e i else 0

/-- the form z_a z_b (twice the square if a = b) -/
def two (a b : Fin n) : Table n R := fun i j => (if i = a ∧ j = b then 1 else 0) + (if i = b ∧ j = a then 1 else 0)

theorem two_part (a b : Fin n) : Part (two a b : Table n R) := by
  funext i j; simp only [tr, two, And.comm (a := j = a), And.comm (a := j = b)]; grind

/-- what G P (z_a z_b) is, entry for entry -/
theorem slope (q : Partners n R) (G : Table n R) (a b i j : Fin n) : mul G (mul q.P (two a b)) i j =
    (if j = b then q.e (q.s a) * G i (q.s a) else 0) + (if j = a then q.e (q.s b) * G i (q.s b) else 0) := by
  have h1 : ∀ k, mul q.P (two a b) k j = q.e k * two a b (q.s k) j := by
    intro k
    have : (fun l => q.P k l * (two a b l j : R)) = fun l => if l = q.s k then q.e k * two a b l j else 0 := by
      funext l; by_cases h : l = q.s k <;> simp [Partners.P, h] <;> grind
    simp only [mul, this, sum_one]
  have h2 : ∀ k c, (q.s k = c) = (k = q.s c) := by
    intro k c; apply propext; constructor
    · intro h; rw [← h, q.back]
    · intro h; rw [h, q.back]
  have h3 : (fun k => G i k * mul q.P (two a b) k j) = fun k =>
      (if k = q.s a then (if j = b then q.e k * G i k else 0) else 0) +
      (if k = q.s b then (if j = a then q.e k * G i k else 0) else 0) := by
    funext k; rw [h1]; simp only [two, h2]
    by_cases x : k = q.s a <;> by_cases y : k = q.s b <;> by_cases z : j = b <;> by_cases w : j = a <;>
      simp only [x, y, z, w, true_and, and_true, and_false, false_and, if_true, if_false] <;> grind
  show sum n (fun k => G i k * mul q.P (two a b) k j) = _
  rw [h3, sum_add, sum_one, sum_one]

/-- the bracket with z_a z_b, entry for entry -/
theorem bracket_two (q : Partners n R) {G : Table n R} (hG : Part G) (a b i j : Fin n) :
    bracket q.P G (two a b) i j =
      (if j = b then q.e (q.s a) * G i (q.s a) else 0) + (if j = a then q.e (q.s b) * G i (q.s b) else 0) +
      (if i = b then q.e (q.s a) * G j (q.s a) else 0) + (if i = a then q.e (q.s b) * G j (q.s b) else 0) := by
  have hP : tr q.P = neg q.P := by
    funext i j; simp only [tr, neg, Partners.P]
    by_cases h : i = q.s j
    · have h' : j = q.s i := by rw [h, q.back]
      have := q.sign j
      rw [if_pos h, if_pos h', h, this]; grind
    · have h' : ¬ j = q.s i := by intro e; apply h; rw [e, q.back]
      rw [if_neg h, if_neg h']; grind
  have h : tr (mul G (mul q.P (two a b))) = neg (mul (two a b) (mul q.P G)) := by
    rw [tr_mul, tr_mul, hG, two_part, hP, mul_neg, neg_mul, mul_assoc]
  have h := congrFun (congrFun h i) j
  simp only [tr, neg, slope] at h
  simp only [bracket, sub, slope]; grind

/-- the square of one letter -/
def sq (a : Fin n) : Table n R := fun i j => if i = a ∧ j = a then 1 else 0
theorem sq_part (a : Fin n) : Part (sq a : Table n R) := by
  funext i j; simp only [tr, sq, And.comm (a := j = a)]

/-- the bracket of a square z_a z_a / 2 with (partner of z_a) z_b is z_a z_b -/
theorem bracket_square (q : Partners n R) (a b : Fin n) (c : R) (i j : Fin n) :
    bracket q.P (smul c (sq a)) (two (q.s a) b) i j =
      c * (q.e a * ((if b = q.s a then 2 else 1) * two a b i j)) := by
  have hp : Part (smul c (sq a : Table n R)) := by
    funext i j; have := congrFun (congrFun (sq_part (R := R) a) i) j; simp only [tr, smul] at *; rw [this]
  have e : (q.s b = a) = (b = q.s a) := by
    apply propext; constructor
    · intro h; rw [← h, q.back]
    · intro h; rw [h, q.back]
  have hs : ∀ i, smul c (sq a : Table n R) i a = if i = a then c else 0 := by
    intro i; simp only [smul, sq, and_true]; by_cases x : i = a <;> simp only [x, if_true, if_false] <;> grind
  have ht : ∀ i, smul c (sq a : Table n R) i (q.s b) = if b = q.s a then (if i = a then c else 0) else 0 := by
    intro i; simp only [smul, sq, e]
    by_cases x : i = a <;> by_cases y : b = q.s a <;>
      simp only [x, y, true_and, false_and, if_true, if_false] <;> grind
  have hc : ∀ x y : Prop, ∀ [Decidable x] [Decidable y],
      (if x ∧ y then (1 : R) else 0) = if x then (if y then 1 else 0) else 0 := by
    intro x y _ _; by_cases h : x <;> by_cases k : y <;> simp only [h, k, true_and, false_and, if_true, if_false]
  rw [bracket_two q hp, q.back, hs, hs, ht, ht]; simp only [two, hc]
  by_cases x : b = q.s a
  · simp only [x, q.back, if_true]
    repeat' split
    all_goals grind
  · simp only [x, if_false]
    repeat' split
    all_goals grind

def total (m : Nat) (f : Fin m → Table n R) : Table n R := fun i j => sum m fun a => f a i j

theorem rule_total (F : Table n R → Table n R) (h0 : F nought = nought)
    (hadd : ∀ A B, F (add A B) = add (F A) (F B)) (m : Nat) (f : Fin m → Table n R) :
    F (total m f) = total m fun a => F (f a) := by
  induction m with
  | zero => exact h0
  | succ m ih =>
    have e : total (m + 1) f = add (total m fun a => f a.castSucc) (f (Fin.last m)) := rfl
    rw [e, hadd, ih]; rfl

theorem as_total {S : Table n R} (h : Part S) :
    smul 2 S = total n fun a => total n fun b => smul (S a b) (two a b) := by
  funext i j
  have h1 : ∀ a, (fun b => S a b * (two a b i j : R)) =
      fun b => (if b = j then (if a = i then S a b else 0) else 0)
        + (if b = i then (if a = j then S a b else 0) else 0) := by
    intro a; funext b; simp only [two, eq_comm (a := i), eq_comm (a := j)]
    by_cases x : a = i <;> by_cases y : b = j <;> by_cases z : b = i <;> by_cases w : a = j <;>
      simp only [x, y, z, w, true_and, and_true, and_false, false_and, if_true, if_false] <;> grind
  have := congrFun (congrFun h i) j
  simp only [total, smul, h1, sum_add, sum_one, tr] at *; grind

/-- T2: a linear rule from parts to parts (P times it is a rule from parts to moves) that goes along with every
    bracket is one number times "leave it as it is" -/
theorem only_rule [NoNatZeroDivisors R] (q : Partners n R) (F : Table n R → Table n R)
    (hadd : ∀ A B, F (add A B) = add (F A) (F B)) (hsm : ∀ (c : R) A, F (smul c A) = smul c (F A))
    (hpart : ∀ S, Part S → Part (F S))
    (hbr : ∀ S T, Part S → Part T → F (bracket q.P S T) = bracket q.P (F S) T)
    (hn : 0 < n) : ∃ c : R, ∀ S, Part S → F S = smul c S := by
  have h0 : F nought = nought := by
    have := hsm 0 nought
    have z : ∀ A : Table n R, smul 0 A = nought := by intro A; funext i j; simp only [smul, nought]; grind
    rwa [z, z] at this
  have inj : ∀ a b, q.s a = q.s b → a = b := by intro a b h; rw [← q.back a, h, q.back]
  have unit : ∀ a x, q.e a * x = 0 → x = 0 := by intro a x h; have := q.size a; grind
  -- the rule leaves the square of a letter alone, up to a number
  have key : ∀ a c, c ≠ q.s a → ∀ i j, bracket q.P (F (sq a)) (two a c) i j = 0 := by
    intro a c hc i j
    have hs : bracket q.P (sq a) (two a c) = (nought : Table n R) := by
      funext i j
      have h1 : ¬ q.s a = a := q.other a
      have h2 : ¬ q.s c = a := by intro h; apply hc; rw [← h, q.back]
      rw [bracket_two q (sq_part a)]; simp only [sq, h1, h2, and_false, if_false, nought]; grind
    rw [← hbr _ _ (sq_part a) (two_part a c), hs, h0]; rfl
  have none : ∀ a i d, d ≠ a → F (sq a) i d = 0 := by
    have first : ∀ a i, F (sq a) i (q.s a) = 0 := by
      intro a i
      have h := key a a (fun h => q.other a h.symm) i a
      rw [bracket_two q (hpart _ (sq_part a))] at h
      apply unit (q.s a)
      by_cases x : i = a
      · subst x; simp only [if_true] at h; grind
      · simp only [x, if_true, if_false] at h; grind
    intro a i d hd
    by_cases x : d = q.s a
    · rw [x]; exact first a i
    · have hc : q.s d ≠ q.s a := fun h => hd (inj _ _ h)
      have h := key a (q.s d) hc i a
      have y : ¬ a = q.s d := by intro h; apply x; rw [h, q.back]
      rw [bracket_two q (hpart _ (sq_part a)), first, first, q.back] at h
      apply unit d
      by_cases x : i = a
      · subst x; simp only [y, if_true, if_false] at h; grind
      · simp only [x, y, if_true, if_false] at h; grind
  have square : ∀ a, F (sq a) = smul (F (sq a) a a) (sq a) := by
    intro a; funext i j
    simp only [smul, sq]
    by_cases y : j = a
    · by_cases x : i = a
      · subst x; subst y; simp; grind
      · have := congrFun (congrFun (hpart _ (sq_part a)) i) j
        simp only [tr] at this
        rw [← this, none a j i x]; simp [x]; grind
    · rw [none a i j y]; simp [y]; grind
  -- and so the product of any two letters
  have product : ∀ a b, F (two a b) = smul (F (sq a) a a) (two a b) := by
    intro a b
    generalize hg : F (sq a) a a = g
    have ha := square a
    rw [hg] at ha
    have hbra := fun c : R => bracket_square q a b c
    have h1 : bracket q.P (sq a) (two (q.s a) b) = smul (q.e a * (if b = q.s a then 2 else 1)) (two a b) := by
      have o : (sq a : Table n R) = smul 1 (sq a) := by funext i j; simp only [smul]; grind
      funext i j; rw [o, hbra]; simp only [smul]; grind
    have h2 := hbr _ _ (sq_part a) (two_part (q.s a) b)
    rw [h1, hsm, ha] at h2
    funext i j
    have h3 := congrFun (congrFun h2 i) j
    rw [hbra] at h3; simp only [smul] at *
    have h4 : q.e a * ((if b = q.s a then 2 else 1) * (F (two a b) i j - g * two a b i j)) = 0 := by grind
    have h5 := unit a _ h4
    by_cases x : b = q.s a
    · simp only [x, if_true] at h5 ⊢; grind
    · simp only [x, if_false] at h5; grind
  have same : ∀ a b, F (sq a) a a = F (sq b) b b := by
    intro a b
    by_cases x : a = b
    · rw [x]
    · have e : (two a b : Table n R) = two b a := by funext i j; simp only [two]; grind
      have h := product b a
      rw [← e, product a b] at h
      have h := congrFun (congrFun h a) b
      have y : ¬ b = a := fun h => x h.symm
      simp only [smul, two, x, y, and_true, and_false, if_true, if_false] at h; grind
  refine ⟨F (sq ⟨0, hn⟩) ⟨0, hn⟩ ⟨0, hn⟩, ?_⟩
  intro S hS
  generalize hg : F (sq ⟨0, hn⟩) ⟨0, hn⟩ ⟨0, hn⟩ = g
  have h1 : F (smul 2 S) = smul g (smul 2 S) := by
    rw [as_total hS, rule_total F h0 hadd]
    funext i j
    simp only [total, smul, mul_sum]
    congr 1; funext a
    have h2 := congrFun (congrFun (rule_total F h0 hadd n fun b => smul (S a b) (two a b)) i) j
    simp only [total] at h2
    show F (fun i j => sum n fun b => smul (S a b) (two a b) i j) i j = _
    have h3 : (fun i j => sum n fun b => smul (S a b) (two a b : Table n R) i j) =
        total n fun b => smul (S a b) (two a b) := rfl
    rw [h3, rule_total F h0 hadd n]
    simp only [total]; congr 1; funext b
    rw [hsm, product, same a ⟨0, hn⟩, hg]; simp only [smul]; grind
  rw [hsm] at h1
  funext i j
  have := congrFun (congrFun h1 i) j
  simp only [smul] at *; grind
/-- done twice, the standard pairing is minus one -/
theorem Partners.square (q : Partners n R) : neg (mul q.P q.P) = one := by
  funext i j
  have h : (fun k => q.P i k * q.P k j) = fun k => if k = q.s i then q.e i * q.P k j else 0 := by
    funext k; by_cases x : k = q.s i <;> simp only [Partners.P, x, if_true, if_false] <;> grind
  have a := q.sign i
  have b := q.size i
  simp only [neg, mul, h, sum_one, one]; simp only [Partners.P, q.back]
  by_cases x : i = j
  · subst x; simp only [if_true]; grind
  · have y : ¬ j = i := fun e => x e.symm
    simp only [x, y, if_false]; grind

/-- the standard pairing is a pairing -/
def Partners.J (q : Partners n R) : Pairing n R where
  W := neg q.P
  P := q.P
  opposite := by
    funext i j; simp only [tr, neg, Partners.P]
    by_cases h : i = q.s j
    · have h' : j = q.s i := by rw [h, q.back]
      have := q.sign j
      rw [if_pos h, if_pos h', h, this]; grind
    · have h' : ¬ j = q.s i := by intro e; apply h; rw [e, q.back]
      rw [if_neg h, if_neg h']; grind
  left := by rw [mul_neg]; exact q.square
  right := by rw [neg_mul]; exact q.square

/-- T2 for moves: a linear rule G from parts to moves that goes along with every bracket is c times P S -/
theorem only_rule_to_moves [NoNatZeroDivisors R] (q : Partners n R) (G : Table n R → Table n R)
    (hadd : ∀ A B, G (add A B) = add (G A) (G B)) (hsm : ∀ (c : R) A, G (smul c A) = smul c (G A))
    (hmove : ∀ S, Part S → Keeps q.J.W (G S))
    (hbr : ∀ S T, Part S → Part T → G (bracket q.P S T) = sub (mul (G S) (mul q.P T)) (mul (mul q.P T) (G S)))
    (hn : 0 < n) : ∃ c : R, ∀ S, Part S → G S = smul c (mul q.P S) := by
  have dist : ∀ A B C : Table n R, mul A (add B C) = add (mul A B) (mul A C) := by
    intro A B C; funext i j; simp only [mul, add, ← sum_add]; congr 1; funext k; grind
  have scal : ∀ (A : Table n R) (c : R) B, mul A (smul c B) = smul c (mul A B) := by
    intro A c B; funext i j; simp only [mul, smul, mul_sum]; congr 1; funext k; grind
  obtain ⟨c, hc⟩ := only_rule q (fun S => mul q.J.W (G S))
    (by intro A B; simp only [hadd, dist]) (by intro c A; simp only [hsm, scal])
    (fun S hS => move_has_part q.J (hmove S hS))
    (by
      intro S T hS hT
      have r : mul (neg q.P) q.P = one := q.J.right
      have l : mul q.P (neg q.P) = one := q.J.left
      show mul (neg q.P) (G (bracket q.P S T)) = bracket q.P (mul (neg q.P) (G S)) T
      rw [hbr S T hS hT, mul_sub]; simp only [bracket]
      have a : mul (neg q.P) (mul (mul q.P T) (G S)) = mul T (mul q.P (mul (neg q.P) (G S))) := by
        rw [← mul_assoc, ← mul_assoc, r, one_mul, ← mul_assoc q.P, l, one_mul]
      rw [a, mul_assoc]) hn
  refine ⟨c, fun S hS => ?_⟩
  have h := congrArg (mul q.P) (hc S hS)
  have l : mul q.P (mul q.J.W (G S)) = G S := back_and_there q.J (G S)
  rw [scal] at h; rw [← h]; exact l.symm
end Only

/-! ## 4. T3: which block does what -/
section Blocks
variable {R : Type u} [CommRing R] {n : Nat}

theorem sum_nought (m : Nat) (f : Fin m → R) (h : ∀ i, f i = 0) : sum m f = 0 := by
  have : f = fun _ => 0 := funext h
  rw [this, sum_zero]

/-- both feet in the set A -/
def On (A : Fin n → Prop) (S : Table n R) : Prop := ∀ i j, ¬ (A i ∧ A j) → S i j = 0

/-- if P pairs no two of ours, a part of ours reads ours and changes outside, and nothing else -/
theorem ours_change_outside (P S : Table n R) (A : Fin n → Prop) (h : ∀ a b, A a → A b → P a b = 0) (hS : On A S)
    (i j : Fin n) (hij : A i ∨ ¬ A j) : mul P S i j = 0 := by
  apply sum_nought; intro k
  by_cases c : A k ∧ A j
  · rcases hij with x | x
    · rw [h i k x c.1]; grind
    · exact absurd c.2 x
  · rw [hS k j c]; grind

/-- the moves of ours all leave one another alone if and only if P pairs no two of ours -/
theorem ours_commute_iff [NoNatZeroDivisors R] (J : Pairing n R) (A : Fin n → Prop) :
    (∀ S T, Part S → Part T → On A S → On A T → bracket J.P S T = nought) ↔ ∀ a b, A a → A b → J.P a b = 0 := by
  constructor
  · intro h a b ha hb
    have o : ∀ c, A c → On A (sq c : Table n R) := by
      intro c hc i j k; simp only [sq]
      by_cases x : i = c ∧ j = c
      · exact absurd (by rw [x.1, x.2]; exact ⟨hc, hc⟩) k
      · simp only [x, if_false]
    have anti := congrFun (congrFun J.oppositeP b) a
    simp only [tr, neg] at anti
    by_cases x : a = b
    · subst x; grind
    · have e := congrFun (congrFun (h _ _ (sq_part a) (sq_part b) (o a ha) (o b hb)) a) b
      have y : ¬ b = a := fun q => x q.symm
      have m : ∀ c i j, mul J.P (sq c) i j = if j = c then J.P i c else 0 := by
        intro c i j
        have : (fun k => J.P i k * (sq c k j : R)) = fun k => if k = c then (if j = c then J.P i k else 0) else 0 := by
          funext k; simp only [sq]
          by_cases u : k = c <;> by_cases v : j = c <;>
            simp only [u, v, true_and, false_and, if_true, if_false] <;> grind
        simp only [mul, this, sum_one]
      have l : ∀ c (X : Table n R) i j, mul (sq c) X i j = if i = c then X c j else 0 := by
        intro c X i j
        have : (fun k => (sq c i k : R) * X k j) = fun k => if k = c then (if i = c then X k j else 0) else 0 := by
          funext k; simp only [sq]
          by_cases u : k = c <;> by_cases v : i = c <;>
            simp only [u, v, true_and, false_and, if_true, if_false] <;> grind
        simp only [mul, this, sum_one]
      simp only [bracket, sub, l, m, x, if_true, if_false, nought] at e; grind
  · intro h S T hS hT oS oT; funext i j
    have z : ∀ U V : Table n R, On A U → On A V → mul U (mul J.P V) i j = 0 := by
      intro U V oU oV
      apply sum_nought; intro k
      by_cases c : A i ∧ A k
      · rw [ours_change_outside J.P V A h oV k j (Or.inl c.2)]; grind
      · rw [oU i k c]; grind
    simp only [bracket, sub, z S T oS oT, z T S oT oS, nought]; grind
end Blocks

/-! ## 5. T6: rulers and turns -/
section Rulers
variable {R : Type u} [CommRing R] {n : Nat}

/-- the turn of a and b into one another; s = -1: both like space, s = 1: one of them like time -/
def turn (a b : Fin n) (s : R) : Table n R := fun i j =>
  if i = a then (if j = b then 1 else 0) else if i = b then (if j = a then s else 0) else 0

/-- a pairing kept by a turn of a and b doesn't pair a with any third -/
theorem turn_kept {W : Table n R} {a b : Fin n} {s : R} (hab : a ≠ b) (h : Keeps W (turn a b s)) (j : Fin n)
    (ja : j ≠ a) (jb : j ≠ b) : W a j = 0 := by
  have h := congrFun (congrFun h b) j
  have ba : ¬ b = a := fun e => hab e.symm
  have h1 : (fun k => tr (turn a b s) b k * W k j) = fun k => if k = a then W k j else 0 := by
    funext k; simp only [tr, turn, ba, if_true, if_false]
    by_cases x : k = a <;> simp only [x, if_true, if_false] <;> grind
  have h2 : (fun k => W b k * turn a b s k j) = fun _ => (0 : R) := by
    funext k; simp only [turn, ja, jb, if_false]; grind
  simp only [add, mul, h1, h2, sum_one, sum_zero, nought] at h; grind

/-- T6 (our sky) and T5 (the walls' ten): two such turns, a with b and a with c, and a has no partner at all.
    So no pairing that is nowhere nought is kept by them. -/
theorem two_turns_too_many [NoNatZeroDivisors R] (J : Pairing n R) {a b c : Fin n} {s t : R} (hab : a ≠ b)
    (hac : a ≠ c) (hbc : b ≠ c) (h1 : Keeps J.W (turn a b s)) (h2 : Keeps J.W (turn a c t)) : (1 : R) = 0 := by
  have z : ∀ j, J.W a j = 0 := by
    intro j
    by_cases x : j = a
    · subst x; have := congrFun (congrFun J.opposite j) j; simp only [tr, neg] at this; grind
    · by_cases y : j = b
      · subst y; exact turn_kept hac h2 j x hbc
      · exact turn_kept hab h1 j x y
  have e := congrFun (congrFun J.right a) a
  have : mul J.W J.P a a = 0 := by apply sum_nought; intro k; rw [z k]; grind
  rw [this] at e; simp only [one, if_true] at e; exact e.symm

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem square_not_under (x : R) : 0 ≤ x * x := by
  have := OrderedRing.sq_nonneg (R := R) (a := x); grind

theorem sum_not_under (m : Nat) (f : Fin m → R) (h : ∀ i, 0 ≤ f i) : 0 ≤ sum m f := by
  induction m with
  | zero => simp only [sum]; grind
  | succ m ih => simp only [sum]; have := ih (fun i => f i.castSucc) (fun i => h _); have := h (Fin.last m); grind

/-- squares that sum to nought are nought -/
theorem squares_nought (m : Nat) (f : Fin m → R) (h : sum m (fun i => f i * f i) = 0) : ∀ i, f i * f i = 0 := by
  induction m with
  | zero => intro i; exact i.elim0
  | succ m ih =>
    simp only [sum] at h
    have h1 := sum_not_under m (fun i => f i.castSucc * f i.castSucc) (fun i => square_not_under _)
    have h2 := square_not_under (f (Fin.last m))
    have h3 : sum m (fun i => f i.castSucc * f i.castSucc) = 0 := by grind
    intro i
    by_cases x : i.val < m
    · exact ih (fun i => f i.castSucc) h3 ⟨i.val, x⟩
    · obtain rfl : i = Fin.last m := by apply Fin.ext; simp; omega
      grind

/-- a ruler with one time, the last direction, and any number of ways -/
def oneTime (n : Nat) : Table (n + 1) R := fun i j => if i = j then (if i = Fin.last n then -1 else 1) else 0

/-- T6: no quarter turn (j j = -1) keeps a ruler with one time -/
theorem no_quarter_turn (j : Table (n + 1) R) (hq : mul j j = neg one)
    (hk : mul (tr j) (mul (oneTime n) j) = oneTime n) : False := by
  have anti : tr (mul (oneTime n) j) = neg (mul (oneTime n) j) := by
    have g : tr (oneTime n : Table (n + 1) R) = oneTime n := by
      funext i k; simp only [tr, oneTime]; by_cases x : i = k
      · subst x; rfl
      · have y : ¬ k = i := fun e => x e.symm
        simp only [x, y, if_false]
    have := congrArg (fun q => mul q j) hk
    simp only [mul_assoc, hq, mul_neg, mul_one] at this
    rw [tr_mul, g, ← this, neg_neg]
  have row : ∀ i k, mul (oneTime n) j i k = (if i = Fin.last n then -1 else 1) * j i k := by
    intro i k
    have : (fun l => (oneTime n i l : R) * j l k)
        = fun l => if l = i then (if i = Fin.last n then -1 else 1) * j l k else 0 := by
      funext l; simp only [oneTime]; by_cases x : i = l
      · subst x; simp only [if_true]
      · have y : ¬ l = i := fun e => x e.symm
        simp only [x, y, if_false]; grind
    simp only [mul, this, sum_one]
  have h0 : j (Fin.last n) (Fin.last n) = 0 := by
    have := congrFun (congrFun anti (Fin.last n)) (Fin.last n)
    simp only [tr, neg, row, if_true] at this; grind
  have h1 := congrFun (congrFun hk (Fin.last n)) (Fin.last n)
  have o : (oneTime n (Fin.last n) (Fin.last n) : R) = -1 := by simp only [oneTime, if_true]
  rw [o] at h1
  have col : mul (tr j) (mul (oneTime n) j) (Fin.last n) (Fin.last n) =
      sum (n + 1) fun i => j i (Fin.last n) * ((if i = Fin.last n then -1 else 1) * j i (Fin.last n)) := by
    show sum (n + 1) (fun i => j i (Fin.last n) * mul (oneTime n) j i (Fin.last n)) = _
    simp only [row]
  rw [col] at h1; simp only [sum, if_true, h0] at h1
  have h2 : ∀ i : Fin n, 0 ≤ j i.castSucc (Fin.last n) *
      ((if i.castSucc = Fin.last n then -1 else 1) * j i.castSucc (Fin.last n)) := by
    intro i
    have : ¬ i.castSucc = Fin.last n := by intro e; have := congrArg Fin.val e; simp at this; omega
    have q := square_not_under (j i.castSucc (Fin.last n))
    simp only [this, if_false]; grind
  have h3 := sum_not_under n _ h2
  have h4 := OrderedRing.zero_lt_one (R := R)
  grind

/-- T6 (a state of rest): ct and cx are what time and x of ours have for partners outside.  A boost of t and x with
    any turn r of the outside along (r: opposite corners, for the outside is all like space) keeps the pairing only
    if both are nought: every pairing of ours with outside picks one state of rest. -/
theorem no_boost {m : Nat} (ct cx : Fin m → R) (r : Table m R) (hr : tr r = neg r)
    (h1 : ∀ j, cx j + sum m (fun k => ct k * r k j) = 0) (h2 : ∀ j, ct j + sum m (fun k => cx k * r k j) = 0) :
    ∀ j, ct j * ct j = 0 ∧ cx j * cx j = 0 := by
  have e1 : sum m (fun j => cx j * cx j) = -sum m (fun j => sum m fun k => cx j * (ct k * r k j)) := by
    rw [← sum_neg]; congr 1; funext j; rw [← mul_sum]; have := h1 j; grind
  have e2 : sum m (fun j => ct j * ct j) = -sum m (fun j => sum m fun k => ct j * (cx k * r k j)) := by
    rw [← sum_neg]; congr 1; funext j; rw [← mul_sum]; have := h2 j; grind
  have e3 : sum m (fun j => sum m fun k => ct j * (cx k * r k j))
      = -sum m (fun j => sum m fun k => cx j * (ct k * r k j)) := by
    rw [sum_comm]; simp only [← sum_neg]; congr 1; funext k; congr 1; funext j
    have := congrFun (congrFun hr k) j; simp only [tr, neg] at this; grind
  have p1 := sum_not_under m (fun j => cx j * cx j) (fun j => square_not_under _)
  have p2 := sum_not_under m (fun j => ct j * ct j) (fun j => square_not_under _)
  intro j
  exact ⟨squares_nought m ct (by grind) j, squares_nought m cx (by grind) j⟩
end Rulers

/-! ## 6. Whole-number tables: the walls' fifteen on eight letters (T5), and controls -/
section Letters
/-- a table with one number in each row: (place, sign) -/
def rows (l : List (Fin 8 × Int)) : Table 8 Int := fun i j =>
  match l[i.val]? with
  | some (k, s) => if j = k then s else 0
  | none => 0

/-- six tables: four square to 1, two to -1 (like four ways and two times), and any two change sign when swapped -/
def b (m : Fin 6) : Table 8 Int := rows (([
   [(1, 1), (0, 1), (3, 1), (2, 1), (5, 1), (4, 1), (7, 1), (6, 1)],
   [(0, 1), (1, -1), (2, 1), (3, -1), (4, 1), (5, -1), (6, 1), (7, -1)],
   [(3, 1), (2, -1), (1, -1), (0, 1), (7, 1), (6, -1), (5, -1), (4, 1)],
   [(3, 1), (2, -1), (1, 1), (0, -1), (7, 1), (6, -1), (5, 1), (4, -1)],
   [(5, 1), (4, -1), (7, -1), (6, 1), (1, -1), (0, 1), (3, 1), (2, -1)],
   [(5, 1), (4, -1), (7, -1), (6, 1), (1, 1), (0, -1), (3, -1), (2, 1)]] : List (List (Fin 8 × Int)))[m.val]?.getD [])
def eta (m : Fin 6) : Int := if m = 3 ∨ m = 5 then -1 else 1
def W8 : Table 8 Int := rows [(6, -1), (7, -1), (4, 1), (5, 1), (2, -1), (3, -1), (0, 1), (1, 1)]
def K8 : Table 8 Int := rows [(7, -1), (6, 1), (5, -1), (4, 1), (3, 1), (2, -1), (1, 1), (0, -1)]

theorem six_directions : ∀ m k : Fin 6, ∀ i j, mul (b m) (b k) i j + mul (b k) (b m) i j =
    if m = k ∧ i = j then 2 * eta m else 0 := by decide +kernel
/-- the fifteen turns b m b k / 2 of the six directions keep a pairing of the letters that is nowhere nought ... -/
theorem fifteen_keep_a_pairing : (∀ i j, tr W8 i j = neg W8 i j) ∧ (∀ i j, mul W8 W8 i j = neg one i j) ∧
    ∀ m k : Fin 6, m < k → ∀ i j, add (mul (tr (mul (b m) (b k))) W8) (mul W8 (mul (b m) (b k))) i j = 0 := by
  decide +kernel
/-- ... and a ruler of the letters with four times (it squares to 1 and its corners sum to nought) -/
theorem fifteen_keep_a_ruler : (∀ i j, tr K8 i j = K8 i j) ∧ (∀ i j, mul K8 K8 i j = one i j) ∧
    sum 8 (fun i => K8 i i) = 0 ∧
    ∀ m k : Fin 6, m < k → ∀ i j, add (mul (tr (mul (b m) (b k))) K8) (mul K8 (mul (b m) (b k))) i j = 0 := by
  decide +kernel

/-- the standard pairing of eight letters: place i with push i + 4 -/
def standard : Partners 8 Int where
  s i := i + 4
  e i := if i.val < 4 then 1 else -1
  back := by decide
  other := by decide
  sign := by decide
  size := by decide
def straight : Table 8 Int := standard.P

/-- T2 for the eight letters over the whole numbers, as an example of `only_rule_to_moves` -/
theorem only_rule_eight (G : Table 8 Int → Table 8 Int) (h1 : ∀ A B, G (add A B) = add (G A) (G B))
    (h2 : ∀ (c : Int) A, G (smul c A) = smul c (G A)) (h3 : ∀ S, Part S → Keeps standard.J.W (G S))
    (h4 : ∀ S T, Part S → Part T →
      G (bracket straight S T) = sub (mul (G S) (mul straight T)) (mul (mul straight T) (G S))) :
    ∃ c : Int, ∀ S, Part S → G S = smul c (mul straight S) :=
  only_rule_to_moves standard G h1 h2 h3 h4 (by decide)

/-! Controls: each breaks one hypothesis, and the conclusion falls. -/
def twoTimes : Table 8 Int := fun i j => if i = j then (if i.val < 2 then -1 else 1) else 0
def quarter : Table 8 Int := rows [(1, 1), (0, -1), (3, 1), (2, -1), (5, 1), (4, -1), (7, 1), (6, -1)]
/-- with two times there is a quarter turn that keeps the ruler -/
theorem control_two_times : (∀ i j, mul quarter quarter i j = neg one i j) ∧
    ∀ i j, mul (tr quarter) (mul twoTimes quarter) i j = twoTimes i j := by decide +kernel
/-- a form with opposite corners gives a flow that breaks the pairing -/
theorem control_opposite_corners : ∃ i j, add (mul (tr (mul straight quarter)) straight)
    (mul straight (mul straight quarter)) i j ≠ 0 := by decide +kernel
/-- a ruler in place of the pairing: the flow of a part breaks it -/
theorem control_ruler_for_pairing : ∃ i j, add (mul (tr (mul one (two (0 : Fin 8) 1))) one)
    (mul one (mul one (two 0 1))) i j ≠ (0 : Int) := by decide +kernel
/-- one turn of our sky alone is not too many: the pairing of x with y (and the rest straight) is kept by it -/
theorem control_one_turn : ∀ i j,
    add (mul (tr (turn (0 : Fin 8) 1 (-1))) quarter) (mul quarter (turn 0 1 (-1))) i j = 0 := by
  decide +kernel
/-- with an outside direction like time (r with equal corners) a boost can go along -/
theorem control_boost : ∃ (ct cx : Fin 2 → Int) (r : Table 2 Int), (∀ i j, tr r i j = r i j) ∧
    (∀ j, cx j + sum 2 (fun k => ct k * r k j) = 0) ∧ (∀ j, ct j + sum 2 (fun k => cx k * r k j) = 0) ∧ ct 0 ≠ 0 :=
  ⟨fun i => if i = 0 then 1 else 0, fun i => if i = 1 then 1 else 0, fun i j => if i = j then 0 else -1, by decide⟩
end Letters
end Law36

#print axioms Law36.all_to_all
#print axioms Law36.thirty_six
#print axioms Law36.alike
#print axioms Law36.only_rule_to_moves
#print axioms Law36.brackets_agree
#print axioms Law36.no_loss_needs_a_pairing
#print axioms Law36.ours_commute_iff
#print axioms Law36.two_turns_too_many
#print axioms Law36.no_quarter_turn
#print axioms Law36.no_boost
#print axioms Law36.six_directions
#print axioms Law36.fifteen_keep_a_pairing
#print axioms Law36.fifteen_keep_a_ruler
#print axioms Law36.control_two_times
#print axioms Law36.parts_are_free
#print axioms Law36.ten_sixteen_ten
#print axioms Law36.there_and_back
#print axioms Law36.only_rule
#print axioms Law36.bracket_is_part
#print axioms Law36.a_pairing_loses_nothing
#print axioms Law36.ours_change_outside
#print axioms Law36.only_rule_eight
#print axioms Law36.control_opposite_corners
#print axioms Law36.control_ruler_for_pairing
#print axioms Law36.control_one_turn
#print axioms Law36.control_boost
