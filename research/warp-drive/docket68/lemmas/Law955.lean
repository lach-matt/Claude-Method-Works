/-
Law955.lean: the steps of LAW-955.md that are algebra or order (item 955).  Lean 4, core only.
Whole numbers stand for sizes in any unit, so a fraction is a pair of them.
-/
namespace Law955

/-! ## 1. A front of light that shrinks comes to an end -/

/-- X0: how wide a bundle of the front is where it leaves the trap; X: later on; c: the least pace at which the front
shrinks on the trap; l: light's own length along the ray.  Where energy along light is never below nought the width lies
under its first straight line, 6 X <= X0 (6 - c l).  So by c l = 6 nothing is left of it. -/
theorem a_shrinking_front_ends (X X0 c l : Int) (h0 : 0 < X0) (under : 6 * X ≤ X0 * (6 - c * l))
    (far : 6 ≤ c * l) : X ≤ 0 := by
  have h : X0 * (c * l - 6) ≥ 0 := Int.mul_nonneg (by omega) (by omega)
  have e : X0 * (6 - c * l) = - (X0 * (c * l - 6)) := by
    rw [← Int.mul_neg]; congr 1; omega
  omega

/-- What light from a place has to meet before it turns back.  G is the sum along the ray of what it meets, each part
counted by how far out it is met; T is six times the pace at which the bundle widens, 6 at the start, and never less
than 6 - G. -/
theorem to_turn_light_back_takes_six (T G : Int) (rule : 6 - G ≤ T) (turned : T ≤ 0) : 6 ≤ G := by omega

/-! ## 2. The law, and what follows from it by order alone -/

/-- What is used of a sky: which event's light gets to which, what is far out, and which rooms are traps. -/
structure Sky (Event Room : Type) where
  reach : Event → Event → Prop
  self : ∀ p, reach p p
  onward : ∀ p q r, reach p q → reach q r → reach p r
  far : Event → Prop
  trap : Room → Prop
  holds : Room → Event → Prop
  /-- the law of light: from inside a trap no light gets far out -/
  law : ∀ K p f, trap K → holds K p → far f → ¬ reach p f

variable {Event Room : Type}

/-- light gets away from an event -/
def Sky.away (S : Sky Event Room) (p : Event) : Prop := ∃ f, S.far f ∧ S.reach p f

/-- No trap holds a place that light gets away from. -/
theorem no_trap_holds_it (S : Sky Event Room) (p : Event) (h : S.away p) : ¬ ∃ K, S.trap K ∧ S.holds K p := by
  intro ⟨K, t, k⟩
  obtain ⟨f, ff, r⟩ := h
  exact S.law K p f t k ff r

/-- Once light no longer gets away it never does again: a place has one last moment, by its own clock, and needs no
clock from outside. -/
theorem lost_once_lost_for_good (S : Sky Event Room) (p q : Event) (later : S.reach p q) (lost : ¬ S.away p) :
    ¬ S.away q := by
  intro ⟨f, ff, r⟩
  exact lost ⟨f, ff, S.onward p q f later r⟩

/-- The way that light takes out crosses no face: light gets away from every spot on it. -/
theorem the_way_out_is_free (S : Sky Event Room) (p x f : Event) (ff : S.far f) (_ : S.reach p x)
    (r : S.reach x f) : S.away x := ⟨f, ff, r⟩

/-- Two places whose light gets to one and the same spot far out are joined by a way on which no trap holds anything:
out along the one's light and back along the other's. -/
theorem joined_with_no_horizon (S : Sky Event Room) (f : Event) (ff : S.far f) (x : Event)
    (on_a_way_out : S.reach x f) : ¬ ∃ K, S.trap K ∧ S.holds K x :=
  no_trap_holds_it S x ⟨f, ff, on_a_way_out⟩

/-! ## 3. The first road: true by its words, for anything at all -/

/-- "Before the first moment at which P holds, P doesn't hold" is true for every P whatever.  So it tells what "the
opening" means, and nothing of nature. -/
theorem true_for_anything (P : Nat → Prop) (t0 : Nat) (first : ∀ t, P t → t0 ≤ t) (t : Nat) (before : t < t0) :
    ¬ P t := fun h => Nat.lt_irrefl t (Nat.lt_of_lt_of_le before (first t h))

/-- "Holds both" isn't enough for the row.  An old hole round one place alone (from moment 1), the corridor round both
(from moment 5): before 5 nothing holds both, and at 3 one place is trapped all the same. -/
def oldHole (t : Nat) : Bool := decide (1 ≤ t)
def corridor (t : Nat) : Bool := decide (5 ≤ t)
theorem both_is_too_little : (∀ t, t < 5 → corridor t = false) ∧ oldHole 3 = true := by
  refine ⟨?_, by decide⟩
  intro t h
  simp only [corridor, decide_eq_false_iff_not]; omega

/-! ## 4. The second road: in the bulk a long thin trap costs next to nothing -/

/-- A thin ring in n = m + 4 ways of space.  Its tube of width e bends outward by (n-2)/e, and the ring's own weight
takes off 2(n-1)(n-3)/((n-2) e).  What is taken off is the greater in every n from 4 up: a trap, however little the
ring weighs. -/
theorem a_thin_ring_is_wrapped (m : Nat) : (m + 2) * (m + 2) < 2 * ((m + 3) * (m + 1)) := by
  simp only [Nat.mul_add, Nat.add_mul]; omega

/-- In our own three ways of space it isn't: nothing is taken off at this order. -/
theorem not_in_three : ¬ (1 * 1 < 2 * (2 * 0)) := by decide

end Law955
