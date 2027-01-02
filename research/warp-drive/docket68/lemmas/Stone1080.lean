/- Stone1080.lean: what law builds by itself, and what a list has to do (item 1080; inorganic bodies alone).  Core Lean.
   Page: STONE-1080.md.  `name t` is a thing's README: (what law gives, what the list has to give).
   Each given is a hypothesis; nothing here says that any of them holds in a world. -/
namespace Stone1080

/-- If what stands there in the end doesn't hang on what came, then no two READMEs are both met: law by itself makes one thing. -/
theorem law_alone_makes_one {Msg Thing Readme : Type} (build : Msg → Thing) (name : Thing → Readme) (come : Readme → Msg)
    (deaf : ∀ m m', build m = build m') (met : ∀ s, name (build (come s)) = s) (s s' : Readme) : s = s' := by
  have h := met s
  rw [deaf (come s) (come s'), met s'] at h
  exact h.symm

/-- Where every README is met, unlike READMEs come as unlike messages: as many bits have to act as tell them apart. -/
theorem unlike_must_come_unlike {Msg Thing Readme : Type} (build : Msg → Thing) (name : Thing → Readme) (come : Readme → Msg)
    (met : ∀ s, name (build (come s)) = s) (s s' : Readme) (h : come s = come s') : s = s' := by
  have a := met s
  rw [h, met s'] at a
  exact a.symm

/-- TAKER for an inorganic README told in two parts: what law gives at n, and what the list has to lay. -/
def Taker {Cell Rest Thing : Type} (name : Thing → Cell × Rest) (thing : Cell × Rest → Thing) : Prop := ∀ s, name (thing s) = s
def Law {Cell Rest Thing : Type} (name : Thing → Cell × Rest) (thing : Cell × Rest → Thing) : Prop := ∀ s, (name (thing s)).1 = s.1
def Lays {Cell Rest Thing : Type} (name : Thing → Cell × Rest) (thing : Cell × Rest → Thing) : Prop := ∀ s, (name (thing s)).2 = s.2

/-- Law (with stuff and cooling) and the smaller given together are TAKER, and no more. -/
theorem law_and_lays_are_taker {Cell Rest Thing : Type} (name : Thing → Cell × Rest) (thing : Cell × Rest → Thing) :
    (Law name thing ∧ Lays name thing) ↔ Taker name thing :=
  ⟨fun h s => Prod.ext (h.1 s) (h.2 s), fun h => ⟨fun s => by rw [h s], fun s => by rw [h s]⟩⟩

/-- A README with nothing but law's part: no list has to act. -/
theorem a_whole_crystal_needs_law_alone {Cell Thing : Type} (name : Thing → Cell × Unit) (thing : Cell × Unit → Thing)
    (h : Law name thing) : Taker name thing := fun s => Prod.ext (h s) rfl

/-- Law isn't enough where the list has a part: a world of two flaws in which law holds and TAKER doesn't. -/
theorem law_isnt_enough : ∃ thing : Unit × Bool → Unit × Bool, Law id thing ∧ ¬ Taker id thing :=
  ⟨fun _ => ((), true), fun _ => rfl, fun h => by have := congrArg Prod.snd (h ((), false)); exact absurd this (by decide)⟩

/-- And LAYS is the smaller given: a world that has it and not TAKER. -/
theorem lays_isnt_taker : ∃ thing : Bool × Unit → Bool × Unit, Lays id thing ∧ ¬ Taker id thing :=
  ⟨fun _ => (true, ()), fun _ => rfl, fun h => by have := congrArg Prod.fst (h (false, ())); exact absurd this (by decide)⟩

/-- No best length: where one demand rises with N and another falls, every other N is worse in one of them. -/
theorem no_best_length (rise fall : Nat → Nat) (up : ∀ a b, a < b → rise a < rise b) (down : ∀ a b, a < b → fall b < fall a)
    (n m : Nat) (h : n ≠ m) : rise n < rise m ∨ fall n < fall m := by
  rcases Nat.lt_or_gt_of_ne h with h | h
  · exact Or.inl (up n m h)
  · exact Or.inr (down m n h)

#print axioms law_alone_makes_one
#print axioms unlike_must_come_unlike
#print axioms law_and_lays_are_taker
#print axioms a_whole_crystal_needs_law_alone
#print axioms law_isnt_enough
#print axioms lays_isnt_taker
#print axioms no_best_length
end Stone1080
