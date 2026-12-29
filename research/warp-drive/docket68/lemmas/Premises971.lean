/- Item 971, T: small exact steps under the premises of the 65. Lean 4 core only.
  1 old_edge_not_empty   : an edge that is empty for an old hole, and a hole that gives all back, can't both be
  2 one_law              : a balance kept at every place fixes the free number of squared pushes (or the spread stands
  still)
  3 blind_rule           : a rule that can't know the far clocks' setting sends a weight to its like only
  4 equal_by_count       : and with a count that rises, to the equal weight; 'alike run backward' isn't used
  5 light_keeps_count    : a light without weight forbids a step that changes the count
  6 two_lawful_worlds    : two shuffles that lose nothing, alike on all that falls: one sends it on, one keeps it
  7 closed_total, open_total : the total is what goes through the edge: nought if closed, and not always if there is one
  8 same_far_unlike_near : sides unlike, the same far off and not close up
  9 plain_is_square, tied_can_dip : null energy of plain fields; of one that is tied to the bend
 10 nowhere_nought       : no bend at all takes no weight at all -/
namespace Premises971

/-- Glow A, a late piece B, its partner inside C. `sub` is the known rule for three parts (strong subadditivity);
    an empty edge: B with C is one settled state, so BC counts 0 and ABC counts as A alone; an old hole gives back: AB
    < A. -/
theorem old_edge_not_empty (a b ab bc abc : Int) (sub : ab + bc ≥ b + abc) (empty : bc = 0) (settled : abc = a)
    (some_heat : b > 0) (gives_back : ab < a) : False := by omega

/-- `s` = k k v, `t` = k^2 (trace v): the shift tie s = lam t; the balance kept: s = t. -/
theorem one_law (lam s t : Int) (shift : s = lam * t) (kept : s = t) : lam = 1 ∨ t = 0 := by
  have h : (lam - 1) * t = 0 := by rw [Int.sub_mul, ← shift, Int.one_mul, kept]; omega
  cases Int.mul_eq_zero.mp h with
  | inl h => left; omega
  | inr h => right; exact h

theorem blind_rule (u w far : Int) (blind : u * w = u * far) (unlike : w ≠ far) : u = 0 := by
  have h : u * (w - far) = 0 := by rw [Int.mul_sub, blind]; omega
  cases Int.mul_eq_zero.mp h with
  | inl h => exact h
  | inr h => exact absurd (by omega) unlike

theorem equal_by_count (count : Nat → Nat) (rising : ∀ a b, a < b → count a < count b) (go : Nat → Nat)
    (onto_and_lossless : ∀ m, count (go m) = count m) : ∀ m, go m = m := by
  intro m
  have h := onto_and_lossless m
  rcases Nat.lt_trichotomy (go m) m with l | e | g
  · have := rising _ _ l; omega
  · exact e
  · have := rising _ _ g; omega

/-- Print: a light without weight joins only steps in which the charges in and out agree. A neutrino (-1) that turns
into its
    opposite (+1) doesn't. -/
theorem light_keeps_count (joins : Int → Int → Prop) (law : ∀ i o, joins i o → i = o) : ¬ joins (-1) 1 := by
  intro h; have := law _ _ h; omega

/-- Places 0,1: falling; 2: rising; 3: a room at the end. -/
def onward : Fin 4 → Fin 4 := fun i => match i with | 0 => 1 | 1 => 2 | 2 => 0 | 3 => 3
def kept   : Fin 4 → Fin 4 := fun i => match i with | 0 => 1 | 1 => 3 | 2 => 2 | 3 => 0
theorem two_lawful_worlds :
    (∀ j, ∃ i, onward i = j) ∧ (∀ j, ∃ i, kept i = j) ∧ onward 0 = kept 0 ∧
    onward (onward 0) = 2 ∧ kept (kept 0) = 3 := by decide

def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + (f (n+1) - f n)
theorem edge_only (f : Nat → Int) (n : Nat) : total f n = f n - f 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih]; omega
theorem closed_total (f : Nat → Int) (n : Nat) (closed : f n = f 0) : total f n = 0 := by rw [edge_only]; omega
theorem open_total : ∃ (f : Nat → Int) (n : Nat), total f n ≠ 0 := ⟨fun k => k, 1, by simp [total]⟩

theorem same_far_unlike_near : ∃ a b c d : Int, a ≠ b ∧ c = d ∧ a + b = c + d ∧
    a * a * a + b * b * b ≠ c * c * c + d * d * d := ⟨3, 1, 2, 2, by decide, rfl, by decide, by decide⟩

theorem square (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rwa [Int.neg_mul_neg] at h2
theorem plain_is_square (x y : Int) : 0 ≤ x * x + y * y := by
  have := square x; have := square y; omega
theorem tied_can_dip : ∃ slope tie : Int, slope * slope - tie < 0 := ⟨1, 2, by decide⟩

/-- Even stuff of weight w and push p; the two sums of the bend are w + 3p and w - p. -/
theorem nowhere_nought (w p : Int) (a : w + 3 * p = 0) (b : w - p = 0) : w = 0 ∧ p = 0 := by omega

#print axioms old_edge_not_empty
#print axioms one_law
#print axioms equal_by_count
#print axioms two_lawful_worlds
end Premises971
