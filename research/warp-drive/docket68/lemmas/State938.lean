/-  State938: two arrangements and their sum (item 938, reading B).  Lean 4 core only, no axioms added.
    An arrangement says which planes stand in it, and on which of them the README's hole is.
    m = ours stands in it, n = theirs does.  Statements are about this small model, for any number of terms and steps.
    -/
namespace State938

inductive Side | ours | theirs deriving DecidableEq

structure Arr where
  m : Bool
  n : Bool
  at_ : Side
deriving DecidableEq

/-- the README's hole needs its plane under it -/
def fits (a : Arr) : Prop := (a.at_ = Side.ours → a.m = true) ∧ (a.at_ = Side.theirs → a.n = true)

def both (a : Arr) : Prop := a.m = true ∧ a.n = true

/-- a step of the law: the README may go over, the planes that stand go on standing (903, 3 (iii)) -/
structure Step (a b : Arr) : Prop where
  fa : fits a
  fb : fits b
  km : a.m = b.m
  kn : a.n = b.n

inductive Leads : Arr → Arr → Prop
  | refl (a) : Leads a a
  | step {a b c} : Leads a b → Step b c → Leads a c

theorem planes_kept {a b : Arr} (h : Leads a b) : a.m = b.m ∧ a.n = b.n := by
  induction h with
  | refl => exact ⟨rfl, rfl⟩
  | step _ s ih => exact ⟨ih.1.trans s.km, ih.2.trans s.kn⟩

/-- **a trip needs both planes, at its start and at its end** -/
theorem trip_needs_both {a b : Arr} (h : Leads a b) (fa : fits a) (fb : fits b)
    (ha : a.at_ = Side.ours) (hb : b.at_ = Side.theirs) : both a ∧ both b := by
  have k := planes_kept h
  have am := fa.1 ha
  have bn := fb.2 hb
  exact ⟨⟨am, k.2.trans bn⟩, ⟨k.1.symm.trans am, bn⟩⟩

/-- reading B: ours alone never leads to theirs alone -/
theorem b_never {a b : Arr} (h : Leads a b) (_am : a.m = true) (an : a.n = false) (_bm : b.m = false) (bn : b.n = true) :
    False := by
  have k := planes_kept h
  rw [an, bn] at k
  exact Bool.noConfusion k.2

/-- with both planes in both it goes in one step -/
theorem c_goes : Leads ⟨true, true, Side.ours⟩ ⟨true, true, Side.theirs⟩ :=
  .step (.refl _) ⟨⟨fun _ => rfl, fun _ => rfl⟩, ⟨fun _ => rfl, fun _ => rfl⟩, rfl, rfl⟩

/-- whatever takes both planes (pull, bill, line through both): v if both stand, else nought -/
def pair (v : Int) (a : Arr) : Int := if a.m && a.n then v else 0

theorem b_free (v : Int) (a : Arr) (h : a.m = false ∨ a.n = false) : pair v a = 0 := by
  unfold pair; cases h with
  | inl h => simp [h]
  | inr h => simp [h]

/-- **what lets the README go also lets the planes pull** -/
theorem trip_pays {v : Int} (hv : v ≠ 0) {a b : Arr} (h : Leads a b) (fa : fits a) (fb : fits b)
    (ha : a.at_ = Side.ours) (hb : b.at_ = Side.theirs) : pair v a ≠ 0 ∧ pair v b ≠ 0 := by
  have t := trip_needs_both h fa fb ha hb
  unfold pair
  constructor
  · simp [t.1.1, t.1.2, hv]
  · simp [t.2.1, t.2.2, hv]

/-! ### sums of arrangements: ψ gives each its amount -/
def sum (p q : Int) (x y : ι → Int) : ι → Int := fun a => p * x a + q * y a

/-- what stands in neither state stands in no sum of them -/
theorem none_in_sum (S : ι → Prop) (x y : ι → Int) (hx : ∀ a, S a → x a = 0) (hy : ∀ a, S a → y a = 0) (p q : Int) :
    ∀ a, S a → sum p q x y a = 0 := by
  intro a h; simp [sum, hx a h, hy a h]

/-- the law acts on amounts as a table does -/
def act (H : ι → ι → Int) : List ι → (ι → Int) → ι → Int
  | [], _, _ => 0
  | j :: l, x, i => H i j * x j + act H l x i

/-- **the sum's course is the sum of the courses: neither state acts on the other** -/
theorem act_sum (H : ι → ι → Int) (l : List ι) (p q : Int) (x y : ι → Int) (i : ι) :
    act H l (sum p q x y) i = p * act H l x i + q * act H l y i := by
  induction l with
  | nil => simp [act]
  | cons j l ih =>
    simp only [act, ih, sum, Int.mul_add, Int.mul_left_comm (H i j)]
    omega

def acts (H : ι → ι → Int) (l : List ι) (x : ι → Int) : Nat → ι → Int
  | 0 => x
  | k + 1 => act H l (acts H l x k)

theorem act_off (H : ι → ι → Int) (l : List ι) (x : ι → Int) (i : ι) (h : ∀ j, H i j * x j = 0) : act H l x i = 0 := by
  induction l with
  | nil => rfl
  | cons j l ih => simp [act, h j, ih]

/-- **a number that the law keeps**: nothing is ever found where it has another value -/
theorem kept (H : ι → ι → Int) (q : ι → Int) (hq : ∀ i j, H i j ≠ 0 → q i = q j) (l : List ι) (x : ι → Int) (c : Int)
    (hx : ∀ i, q i ≠ c → x i = 0) (k : Nat) : ∀ i, q i ≠ c → acts H l x k i = 0 := by
  induction k with
  | zero => exact hx
  | succ k ih =>
    intro i hi
    apply act_off
    intro j
    by_cases hj : q j = c
    · have : H i j = 0 := Classical.byContradiction fun h => hi ((hq i j h).trans hj)
      simp [this]
    · simp [ih j hj]

/-- one shape for the mean, like amounts, one place: the mean is each of them, whatever the shares -/
theorem mean_like (p q t : Int) : p * t + q * t = (p + q) * t := (Int.add_mul p q t).symm

/-! ### lanes: a charge runs by sign, hand and the line's way; true = out -/
def out (s h l : Bool) : Bool := xor (xor s h) l
def turned (s h l s' h' l' : Bool) : Nat := (xor s s').toNat + (xor h h').toNat + (xor l l').toNat

theorem in_then_out : ∀ s h l s' h' l' : Bool, out s h l = false → out s' h' l' = true →
    turned s h l s' h' l' = 1 ∨ turned s h l s' h' l' = 3 := by decide

end State938
