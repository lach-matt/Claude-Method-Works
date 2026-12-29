/-
Tops953.lean: the algebra and order behind TOPS-953.md (item 953).  Lean 4, core only.
Numbers are whole numbers, for signs and order need no more.  W is one over the depth factor: gravity is strongest
where W is lowest.
-/
namespace Tops953

/-! ### 1. Bare sheets, any lean, any drift: one top at every straight moment -/

/-- `W` is bent upward: at the middle of any two spots of space and time (a+a and b+b) it is no higher than their mean -/
def Bent {V : Type} (add : V → V → V) (W : V → Int) : Prop :=
  ∀ a b, 2 * W (add a b) ≤ W (add a a) + W (add b b)

/-- one room of the bulk: W is a flat slope there, in space and time alike -/
theorem flat_piece {V : Type} (add : V → V → V) (L : V → Int) (c : Int) (lin : ∀ a b, L (add a b) = L a + L b) :
    Bent add (fun x => L x + c) := by
  intro a b
  simp only [lin]
  omega

/-- where every sheet pushes outward W is the largest of its pieces; the larger of two bent ones is bent -/
theorem larger_of_two {V : Type} (add : V → V → V) (f g : V → Int) (hf : Bent add f) (hg : Bent add g) :
    Bent add (fun x => max (f x) (g x)) := by
  intro a b
  have p := hf a b
  have q := hg a b
  simp only []
  omega

/-- so for any number of rooms, an endless crowd's too, taken one after another -/
theorem any_number {V : Type} (add : V → V → V) (f : V → Int) (hf : Bent add f) (rooms : List (V → Int))
    (h : ∀ g, g ∈ rooms → Bent add g) : Bent add (rooms.foldr (fun g acc x => max (g x) (acc x)) f) := by
  induction rooms with
  | nil => exact hf
  | cons g rest ih =>
    exact larger_of_two add g _ (h g (List.mem_cons_self ..)) (ih fun k hk => h k (List.mem_cons_of_mem _ hk))

/-- one top: midway between two equally strong places gravity is at least as strong -/
theorem one_top {V : Type} (add : V → V → V) (W : V → Int) (h : Bent add W) (a b : V)
    (like : W (add a a) = W (add b b)) : W (add a b) ≤ W (add a a) := by
  have p := h a b
  omega

/-- with one constant the four rooms round a crossing bend alike: then the two sheets are square in light's measure (m),
and what else the slope has lies along us (p, q) -/
theorem square_by_one_constant (s p q m k : Int) (pp : s + 2 * p + 2 * q + 2 * m = k)
    (pn : s + 2 * p - 2 * q - 2 * m = k)
    (np : s - 2 * p + 2 * q - 2 * m = k) (nn : s - 2 * p - 2 * q + 2 * m = k) : p = 0 ∧ q = 0 ∧ m = 0 := by omega

/-! ### 2. Light's law -/

/-- how fast a front of light opens can only fall along the light, where nothing weighs below nought.  One front leaves a
summit closing in; another ends at a summit opening; where the two touch the later one opens at least as fast.  That
can't be.  So no light goes from one full summit to another. -/
theorem no_light_from_summit_to_summit (leaves mid1 mid2 arrives : Int) (first : leaves < 0) (falls1 : mid1 ≤ leaves)
    (second : 0 < arrives) (falls2 : arrives ≤ mid2) (touch : mid2 ≤ mid1) : False := by omega

/-- light from any spot closes in from where clocks run at half its pace: with W0 there, W here and r the way gone, the
front opens as 3 W less 6 r W', and r W' is at least W - W0 -/
theorem closes_from_half_pace (W W0 rise : Int) (bent : W - W0 ≤ rise) (half : 2 * W0 < W) : 3 * W - 6 * rise < 0 := by
  omega

/-- at a sheet the two sides close in together by its weight, less the growth of the cut -/
theorem a_summit_takes_weight (one two grow weight : Int) (sum : one + two = 2 * grow - weight) (h1 : one < 0)
    (h2 : two < 0) (steady : 0 ≤ grow) : 0 < weight := by omega

/-! ### 3. Spin -/

/-- the pace of clocks that don't turn: its bend summed over all ways is drag squared and what weighs.  At a top that sum
isn't above nought, so something there has to push: drag alone makes no top. -/
theorem a_top_takes_a_push (bends drag weighs : Int) (law : bends = drag * drag + weighs) (drags : drag ≠ 0)
    (top : bends ≤ 0) : weighs < 0 := by
  have h : 0 < drag * drag := by
    rcases Int.lt_or_gt_of_ne drags with p | p
    · exact Int.mul_pos_of_neg_of_neg p p
    · exact Int.mul_pos p p
  omega

/-- a sheet that turns steadily about a crossing: left side a square times (weight squared - force squared), right side
the force squared times what light leaves.  Near the middle the first bracket is below nought and the second above, so
the force is nought there, and so everywhere. -/
theorem no_arm_from_the_middle (x2 low j2 top : Int) (sq : 0 ≤ x2) (law : x2 * low = j2 * top) (near : low < 0)
    (slow : 0 < top) (force : 0 ≤ j2) : j2 = 0 := by
  have a : x2 * low ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos sq (Int.le_of_lt near)
  rcases Int.lt_or_eq_of_le force with p | p
  · have := Int.mul_pos p slow
    omega
  · exact p.symm

/-! ### 4. What a valley costs -/

/-- six metres across the light, ours and the three others: their bends add up to minus what weighs.  If ours turn up and
nothing weighs below nought, the others close in at least as hard. -/
theorem others_close_in (ours others weighs : Int) (law : 3 * ours + 3 * others = -weighs) (up : 0 < ours)
    (nought : 0 ≤ weighs) : others ≤ -ours ∧ others < 0 := by omega

/-- the list is complete: either light never gets across, or our metre, as light reads it, never turns up again, for the
sky changed on the way; or it does, and then something weighs below nought or the hidden ways close in -/
theorem the_list_is_complete (across turnsUp : Prop) (ours others weighs : Int) (law : 3 * ours + 3 * others = -weighs)
    (up : across → turnsUp → 0 < ours) :
    ¬ across ∨ (across ∧ ¬ turnsUp) ∨ weighs < 0 ∨ others < 0 := by
  by_cases a : across
  · by_cases t : turnsUp
    · have := up a t
      by_cases w : weighs < 0
      · exact Or.inr (Or.inr (Or.inl w))
      · exact Or.inr (Or.inr (Or.inr (by omega)))
    · exact Or.inr (Or.inl ⟨a, t⟩)
  · exact Or.inl a

/-- from the top a way inward never comes up again: W bent upward along it, and no lower at the first step than at the
top, is no lower at any step than at the one before -/
theorem never_comes_up (W : Nat → Int) (bent : ∀ n, 2 * W (n + 1) ≤ W n + W (n + 2)) (top : W 0 ≤ W 1) :
    ∀ n, W n ≤ W (n + 1) := by
  intro n
  induction n with
  | zero => exact top
  | succ k ih =>
    have h := bent k
    show W (k + 1) ≤ W (k + 2)
    omega

/-- opposite a copy of our crossing, light goes on opening till the belt: then where the hidden ways are still flat the
clocks run at no less than half our pace -/
theorem closes_before_half_pace (W W0 rise : Int) (bent : W - W0 ≤ rise) (opens : 2 * rise ≤ W) : W ≤ 2 * W0 := by omega

end Tops953
