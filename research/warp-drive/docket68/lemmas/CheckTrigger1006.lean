/- Second reading of TRIGGER-1006. Lean 4, core only. A README is a name of any sort I. -/
namespace CheckTrigger1006

/-- Any matter answers: under a law that loses nothing, one and the same matter that swallows two unlike lights
    ends unlike. Loose gas does it too, so this is no sign of a builder. -/
theorem any_matter_answers {L M S : Type} (law : L × M → S) (inj : ∀ x y, law x = law y → x = y) (m : M) :
    ∀ l l', law (l, m) = law (l', m) → l = l' := by
  intro l l' h
  have e := inj _ _ h
  simp at e
  exact e

/-- And answering no two alike isn't building: a world that does it and never once gives the README's own body. -/
theorem answering_is_not_building : ∃ f : Bool → Bool, (∀ i j, f i = f j → i = j) ∧ ∀ i, f i ≠ i :=
  ⟨fun b => !b, by decide, by decide⟩

/-- Where n holds the list beforehand, one 'go', the same for every README, is enough; and before it nothing stands. -/
theorem a_go_will_do {I : Type} : ∃ build : I → Bool → Option I,
    (∀ i, build i true = some i) ∧ ∀ i, build i false = none :=
  ⟨fun i go => if go then some i else none, by simp, by simp⟩

/-- 'Not before the arrival' isn't 'at the arrival': a world where the build never begins before it, hasn't begun at it,
    and does begin. (begun a t: the README came at a, and it is t now.) -/
theorem not_before_is_not_at : ∃ begun : Nat → Nat → Bool,
    (∀ a t, t < a → begun a t = false) ∧ (∀ a, begun a a = false) ∧ ∀ a, ∃ t, begun a t = true :=
  ⟨fun a t => decide (a < t), by intro a t h; simp; omega, by intro a; simp, fun a => ⟨a + 1, by simp⟩⟩

/-- Row R5 as proposed. Two premises: n by itself is the same for every README (blank); the light and what n has turn
    into each README's own body (taker). Then the body comes, and nothing that works before the arrival can name it. -/
theorem row_R5 {I L M B : Type} (light : I → L) (before : I → M) (blank : ∀ i j, before i = before j) (own : I → B)
    (unlike : ∀ i j, own i = own j → i = j) (turn : L → M → B) (taker : ∀ i, turn (light i) (before i) = own i) :
    (∀ i, turn (light i) (before i) = own i) ∧
    (∀ i j, light i = light j → i = j) ∧
    ∀ early : M → B, (∀ i, early (before i) = own i) → ∀ i j : I, i = j :=
  ⟨taker, fun i j h => unlike i j (by rw [← taker i, ← taker j, h, blank i j]),
   fun early e i j => unlike i j (by rw [← e i, ← e j, blank i j])⟩

/-- Item 1009's case: nothing at n but its one lowest state. A law that can be run backward has for every body, whatever
    else comes out with it, a light that becomes it. So no matter that answers need be there beforehand. -/
theorem light_by_itself {L B R : Type} (law : L × Unit → B × R) (back : B × R → L × Unit) (h : ∀ z, law (back z) = z) (b : B) (r : R) :
    ∃ l, (law (l, ())).1 = b :=
  ⟨(back (b, r)).1, by
    have e : ((back (b, r)).1, ()) = back (b, r) := rfl
    rw [e, h]⟩

end CheckTrigger1006
