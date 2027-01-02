/- Statement998: the theorem's own statement (item 998), clause by clause, each premise a hypothesis.
   Lean 4, core only.  A README is a whole number (its string); bits are whole numbers.
   Not in Lean, and told so in STATEMENT-998.md: every number, "round", "white", and the turn inside. -/
namespace Statement998

/-- What is at position n in the end tells README `s` by itself: no other README leaves n alike. -/
def Tells {State : Type} (atN : Nat → State) (s : Nat) : Prop := ∀ s', atN s = atN s' → s = s'

/-- `gather` GATHER. `arrival` WORLD, LAW, ROOM. `hold` LOADED, with THIN, HEAVY (until item 1066 SIDES, too). `write` GATHER: the README is
    sent in, as many bits as it has; LAW, GLOW, ROOM: at least as many glow out. `kept` NOLOSS, END: in the end what
    is here and what is at n together tell it. `pairs` PAIRS: n held enough pairs beforehand and gets what the hole holds,
    so that it has all of it by itself. `taker` TAKER. Then: a hole with room, held; the glow; all of it out; and
    where n shares the README (`stands`: the geometry that it defines can form there), the object stands at n.
    Its last clause speaks of what n builds from what is there. Until item 1030 it said only that some body has that
    name, which the object that set out meets by itself (`old_clause_asks_nothing` in CheckCanShare1030.lean). -/
theorem the_statement {Obj Ours State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (size : Nat → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (stands : Nat → Prop)
    (gathered : Nat → Prop) (room inn out : Nat → Nat) (held : Nat → Prop) (ours : Nat → Ours) (atN : Nat → State)
    (gather : ∀ s, gathered s) (arrival : ∀ s, gathered s → size s ≤ room s) (hold : ∀ s, gathered s → held s)
    (write : ∀ s, held s → inn s = size s ∧ inn s ≤ out s)
    (kept : ∀ s s', (ours s, atN s) = (ours s', atN s') → s = s')
    (pairs : ∀ s, Tells atN s) (turn : State → Obj)
    (taker : ∀ s, stands s → Tells atN s → name (turn (atN s)) = s) (o : Obj) (walls : stands (name o)) :
    (size (name o) ≤ room (name o) ∧ held (name o) ∧ size (name o) ≤ out (name o)) ∧
    (∀ s s', (ours s, atN s) = (ours s', atN s') → s = s') ∧ (name (turn (atN (name o))) = name o ∧ same (turn (atN (name o))) o) := by
  have w := write _ (hold _ (gather (name o)))
  have t := taker _ walls (pairs _)
  exact ⟨⟨arrival _ (gather _), hold _ (gather _), w.1 ▸ w.2⟩, kept, t, (code _ _).1 t⟩

/-- Item 1040: «behaving the same way».  `share` is RECON's: where n shares README `s`, what is there with that list, as warm as
    the list tells, behaves as defined.  `taker` is TAKER in its words of 1040.  Then what n builds has the object's list, its
    geometry, and behaves as defined.  That the warmth can't be left out: `list_alone_isnt_enough` in Law1031.lean. -/
theorem it_behaves_as_defined {Obj State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (stands : Nat → Prop) (atN : Nat → State) (turn : State → Obj)
    (warm : Obj → Prop) (behaves : Obj → Nat → Prop) (share : ∀ y s, stands s → name y = s → warm y → behaves y s)
    (pairs : ∀ s, Tells atN s) (taker : ∀ s, stands s → Tells atN s → name (turn (atN s)) = s ∧ warm (turn (atN s)))
    (o : Obj) (walls : stands (name o)) :
    same (turn (atN (name o))) o ∧ behaves (turn (atN (name o))) (name o) :=
  let t := taker _ walls (pairs _)
  ⟨(code _ _).1 t.1, share _ _ walls t.1 t.2⟩

/-- PAIRS can't be left out: if n is alike for two READMEs whose bodies can stand there, nothing at n makes the one body
    from the one and the other from the other, whatever it is that builds. -/
theorem pairs_are_needed {Obj State : Type} (name : Obj → Nat) (atN : Nat → State) (stands : Nat → Prop) (s s' : Nat)
    (h : stands s) (h' : stands s') (unlike : s ≠ s') (alike : atN s = atN s') :
    ¬ ∃ turn : State → Obj, ∀ r, stands r → name (turn (atN r)) = r := fun ⟨turn, t⟩ =>
  unlike (by rw [← t s h, ← t s' h', alike])

/-- TAKER can't be left out: n can have all of the README, and no body. -/
theorem taker_is_needed : ∃ (atN : Nat → Nat) (turn : Nat → Nat), (∀ s, Tells atN s) ∧ ∃ s, turn (atN s) ≠ s :=
  ⟨fun s => s, fun _ => 0, fun _ _ h => h, 1, by decide⟩

/-- How many pairs: a hole with just the README's room that shares out every bit that glows, with n holding the partners
    of `pairs` of them, tells at most `pairs` bits; so for all `N` of them at least `N` pairs are needed. -/
theorem how_many_pairs (told shared out inn M pairs N : Nat) (room : told + shared ≤ M) (own : M = N)
    (shares : out ≤ shared + pairs) (glow : inn ≤ out) (full : inn = N) (all : N ≤ told) : N ≤ pairs := by omega

/-- Without pairs the hole has to have room for the README and for all that glows out. -/
theorem or_room_for_both (told shared out M N : Nat) (room : told + shared ≤ M) (shares : out ≤ shared)
    (all : N ≤ told) : N + out ≤ M := by omega

end Statement998
