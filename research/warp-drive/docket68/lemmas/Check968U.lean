/- Check968U.lean: item 968, second reader U.  Lean 4, core only, no gaps.
   Algebra and order only; which premise each one takes is told in CHECK-968-U.md. -/
namespace Check968U

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have h1 : 0 ≤ -x := by omega
    have h2 := Int.mul_nonneg h1 h1
    rw [Int.neg_mul_neg] at h2; exact h2

theorem square_gap (a x : Int) : (a - x) * (a - x) = a * a + x * x - 2 * (a * x) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x a]; omega

/-- L028: two things answer in two colours, a b and x y; the pull is a x + b y.  Among partners of one strength none is
    drawn more than the likest, which draws a a + b b -/
theorem likest_draws_most (a b x y : Int) (same : x * x + y * y = a * a + b * b) :
    a * x + b * y ≤ a * a + b * b := by
  have h1 := sq_nonneg (a - x); have h2 := sq_nonneg (b - y)
  rw [square_gap] at h1 h2; omega

/-- L028: and only the likest draws so much -/
theorem only_the_likest (a b x y : Int) (same : x * x + y * y = a * a + b * b)
    (most : a * x + b * y = a * a + b * b) : (a - x) * (a - x) = 0 ∧ (b - y) * (b - y) = 0 := by
  have h1 := sq_nonneg (a - x); have h2 := sq_nonneg (b - y)
  rw [square_gap] at h1 h2 ⊢; rw [square_gap]; omega

def sum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sum n f + f n

/-- a sky that dips once, at its first step, and is above nought ever after -/
def dip : Nat → Int
  | 0 => -1
  | _ + 1 => 1

/-- L057, L097: no stretch from the start sums to less than minus one, the whole way sums to more than nought, and at one
    step it is below nought: a sum along a ray says nothing of "at every epoch" -/
theorem sum_is_no_epoch : (∀ n, -1 ≤ sum n dip) ∧ (∀ n, 3 ≤ n → 0 < sum n dip) ∧ dip 0 < 0 := by
  have h : ∀ n, sum (n + 1) dip = (n : Int) - 1 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => show sum (n + 1) dip + 1 = _; rw [ih]; omega
  refine ⟨fun n => ?_, fun n hn => ?_, by decide⟩
  · cases n with
    | zero => decide
    | succ n => rw [h]; omega
  · cases n with
    | zero => omega
    | succ n => rw [h]; omega

/-- L015, with no assumption: a turn is an inside, and a throat as wide as the mouth leaves none -/
theorem wide_or_turn (wide inside turn : Prop) (h1 : wide → ¬inside) (h2 : turn → inside) : ¬(wide ∧ turn) :=
  fun h => h1 h.1 (h2 h.2)

/-- L015, with no assumption: what keeps one size while light goes through can't give the whole E at its end -/
theorem size_or_whole (through size whole : Prop) (h : through ∧ size → ¬whole) (t : through) : ¬(size ∧ whole) :=
  fun g => h ⟨t, g.1⟩ g.2

/-- L055: steps, and coming back by steps -/
inductive Way {α : Type} (step : α → α → Prop) : α → α → Prop
  | one {x y} : step x y → Way step x y
  | more {x y z} : Way step x y → step y z → Way step x z

/-- L055: "nothing gets back" is just that before-and-after, told by steps, is an order: the shared time is the law -/
theorem law_is_order {α : Type} (step : α → α → Prop) :
    (∀ x, ¬Way step x x) ↔ ∀ x y, Way step x y → ¬Way step y x := by
  have join : ∀ x y z, Way step x y → Way step y z → Way step x z := by
    intro x y z h g
    induction g with
    | one s => exact .more h s
    | more _ s ih => exact .more ih s
  exact ⟨fun h x y a b => h x (join _ _ _ a b), fun h x a => h x x a a⟩

/-- L086 and the count: what must be paid in every way out is no measure of what one way owes -/
theorem least_is_not_each : ∃ a b : List Nat, a.length = 12 ∧ b.length = 7 ∧ (a.filter b.contains).length = 6 :=
  ⟨[19, 23, 29, 30, 64, 70, 87, 100, 104, 117, 119, 121], [29, 30, 64, 70, 81, 87, 104], by decide⟩

end Check968U
