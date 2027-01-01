/- CheckLaw1031: second reader of LAW-1031 and OWNBODY-1037 (item 1037).  Lean 4, core only, no axiom of ours.
   Not in Lean: every number of nature. -/
namespace CheckLaw1031

/-- «Enough» asks EXITS alone: if each open way out breaks a condition, then where none is broken none is open. -/
theorem enough_asks_exits {Way Cond : Type} (opens : Way → Prop) (broken : Cond → Prop)
    (exits : ∀ w, opens w → ∃ i, broken i) (law : ∀ i, ¬ broken i) : ∀ w, ¬ opens w :=
  fun w h => let ⟨i, b⟩ := exits w h; law i b

/-- «Needed» asks RATE alone. -/
theorem needed_asks_rate {Way Cond : Type} (opens : Way → Prop) (broken : Cond → Prop)
    (rate : ∀ i, broken i → ∃ w, opens w) (stands : ∀ w, ¬ opens w) : ∀ i, ¬ broken i :=
  fun i b => let ⟨w, h⟩ := rate i b; stands w h

/-- RATE doesn't give «enough». -/
theorem rate_isnt_enough : ∃ (opens broken : Unit → Prop), (∀ i, broken i → ∃ w, opens w) ∧ (∀ i, ¬ broken i) ∧ ∃ w, opens w :=
  ⟨fun _ => True, fun _ => False, fun _ h => h.elim, fun _ h => h, (), trivial⟩

/-- A hill that sinks as the square of what is left of the pull (one step is a tenth): warmth 5 of 10 and pull 5 of 10 add up to
    just 10, so the sum says it stands; the hill left is 25 of 100 and warmth asks for 50. -/
theorem adding_isnt_enough : ∃ warm pull : Nat, warm + pull ≤ 10 ∧ (10 - pull) * (10 - pull) < 10 * warm := ⟨5, 5, by decide, by decide⟩

/-- A join whose hill rises under a squeeze stands at shares over one: warmth 30 of 10, squeeze 5, hill 10 + 5 * 5. -/
theorem adding_isnt_needed : ∃ warm squeeze : Nat, ¬ warm + squeeze ≤ 10 ∧ warm ≤ 10 + 5 * squeeze := ⟨30, 5, by decide, by decide⟩

/-- Every hill that bends upward in the pull (from D at nought to nought at n) lies under the straight one, step by step. -/
theorem under_the_straight (D hill n f : Int) (bends : n * hill ≤ (n - f) * D + f * 0) : n * hill ≤ (n - f) * D := by omega

/-- Two makers, one body: the electron's weight times a, the cores' times b, and the ratio is ours only if a = b. -/
theorem two_move_together (e c a b : Rat) (he : e ≠ 0) (hc : c ≠ 0) (hb : b ≠ 0) (same : (a * e) / (b * c) = e / c) : a = b := by grind

theorem square_nonneg (a : Rat) : 0 ≤ a * a := by
  rcases (Rat.le_total : a ≤ 0 ∨ 0 ≤ a) with h | h
  · have b : 0 ≤ -a := by grind
    have := Rat.mul_nonneg b b; grind
  · exact Rat.mul_nonneg h h

/-- Weight w x^2 and a slowing sky's press h/x^2 add.  Some x bears both only if 4 w h ≤ S^2 (u stands for x^2): 0.69 of a fold less. -/
theorem both_press (w h S u : Rat) (hu : 0 < u) (hw : 0 ≤ w) (hh : 0 ≤ h) (bears : w * u * u + h ≤ S * u) :
    4 * (w * h) * (u * u) ≤ (S * u) * (S * u) := by
  have sq := square_nonneg (w * u * u - h)
  have pos : 0 ≤ w * u * u + h := Rat.add_nonneg (Rat.mul_nonneg (Rat.mul_nonneg hw (Rat.le_of_lt hu)) (Rat.le_of_lt hu)) hh
  have top : 0 ≤ S * u := Rat.le_trans pos bears
  have a := Rat.mul_le_mul_of_nonneg_left bears pos
  have b := Rat.mul_le_mul_of_nonneg_right bears top
  have c := Rat.le_trans a b
  grind

end CheckLaw1031
#print axioms CheckLaw1031.enough_asks_exits
#print axioms CheckLaw1031.needed_asks_rate
#print axioms CheckLaw1031.rate_isnt_enough
#print axioms CheckLaw1031.adding_isnt_enough
#print axioms CheckLaw1031.adding_isnt_needed
#print axioms CheckLaw1031.under_the_straight
#print axioms CheckLaw1031.two_move_together
#print axioms CheckLaw1031.both_press
