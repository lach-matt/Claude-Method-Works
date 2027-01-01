/- CheckRowsC: what is short in the second reading of the 33 rows of part C and of the theorem's statement.
   Lean 4, core only. A README is a whole number (its string); bits are whole numbers. -/
namespace CheckRowsC

/-! Where the README is when all of it is out. -/

/-- One bit `s` of the README, one pair `k` born with the glow: the hole (and so position n) gets `s xor k`, our side
    gets `k`. Whatever n reads, both READMEs are still possible; the same for our side; the two together tell it. -/
theorem nothing_alone_all_together :
    (∀ atN s : Bool, ∃ k, xor s k = atN) ∧ (∀ glow s : Bool, ∃ k, k = glow ∧ ∃ atN, xor s k = atN) ∧
    ∀ s s' k k' : Bool, (xor s k, k) = (xor s' k', k') → s = s' := by decide

/-- If position n had a partner for that pair beforehand (`k`, the same whatever the README is), it tells the README
    by itself: each README its own reading. -/
theorem pairs_mend (k : Bool) : ∀ s s' : Bool, xor s k = xor s' k → s = s' := by cases k <;> decide

/-- I1 with WRITEs, for one hole: what it tells by itself and what it shares fit into its room (`room`). If it shares as
    many bits as glowed out (`shares`) and at least as many glowed out as came in (`glow`), a hole with just the README's
    room tells none of it by itself, unless n held `pairs` of them beforehand. -/
theorem own_size_tells_none (told shared out inn M pairs N : Nat) (room : told + shared ≤ M) (own : M = N)
    (shares : out ≤ shared + pairs) (glow : inn ≤ out) (full : inn = N) : told ≤ pairs := by omega

/-- To tell all N bits by itself the hole needs room for the README and for all that glowed out. -/
theorem room_for_all (told shared out M N : Nat) (room : told + shared ≤ M) (shares : out ≤ shared) (all : N ≤ told) :
    N + out ≤ M := by omega

/-! TAKER asks that position n has the whole README. -/

/-- If what stands at n turns every README into its own body, then no two READMEs leave n alike. -/
theorem taker_asks_for_all {State Obj : Type} (name : Obj → Nat) (atN : Nat → State) (turn : State → Obj)
    (stands : Nat → Prop) (taker : ∀ s, stands s → name (turn (atN s)) = s) :
    ∀ s s', stands s → stands s' → atN s = atN s' → s = s' := fun s s' h h' e => by
  rw [← taker s h, ← taker s' h', e]

/-- So where n by itself is alike for two READMEs, there is no TAKER: the premise can't be had. -/
theorem no_taker_when_alike {State Obj : Type} (name : Obj → Nat) (atN : Nat → State) (stands : Nat → Prop)
    (s s' : Nat) (h : stands s) (h' : stands s') (unlike : s ≠ s') (alike : atN s = atN s') :
    ¬ ∃ turn : State → Obj, ∀ r, stands r → name (turn (atN r)) = r := fun ⟨turn, t⟩ =>
  unlike (taker_asks_for_all name atN turn stands t s s' h h' alike)

/-! The statement, clause by clause. -/

/-- `gather` GATHER; `arrival` LAW, ROOM; `hold` LOADED and what goes with it; `write` LAW, EDGE, ROOM: at least as many bits
    glow out as come in; `kept` NOLOSS and END: in the end what is here and what is at n together tell it; `taker`.
    Then: a hole with room, held; the glow; all of it out; and where the body can stand the object stands at n, its
    README and its geometry the same, and n has all of the README. BLANK isn't used. -/
theorem the_statement {Obj Ours State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (size : Nat → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (stands : Nat → Prop)
    (gathered : Nat → Prop) (room inn out : Nat → Nat) (held : Nat → Prop) (ours : Nat → Ours) (atN : Nat → State)
    (gather : ∀ s, gathered s) (arrival : ∀ s, gathered s → size s ≤ room s) (hold : ∀ s, gathered s → held s)
    (write : ∀ s, held s → inn s = size s ∧ inn s ≤ out s)
    (kept : ∀ s s', (ours s, atN s) = (ours s', atN s') → s = s')
    (turn : State → Obj) (taker : ∀ s, stands s → name (turn (atN s)) = s) (o : Obj) (walls : stands (name o)) :
    (size (name o) ≤ room (name o) ∧ held (name o) ∧ size (name o) ≤ out (name o)) ∧
    (∀ s s', (ours s, atN s) = (ours s', atN s') → s = s') ∧
    (∀ s s', stands s → stands s' → atN s = atN s' → s = s') ∧
    ∃ body, name body = name o ∧ same body o := by
  have w := write _ (hold _ (gather (name o)))
  exact ⟨⟨arrival _ (gather _), hold _ (gather _), w.1 ▸ w.2⟩, kept, taker_asks_for_all name atN turn stands taker,
    turn (atN (name o)), taker _ walls, (code _ _).1 (taker _ walls)⟩

/-! The bridge (row OURS). -/

/-- A law for every round hole speaks of the README's hole just when somebody says that it is one. -/
theorem bridge {Hole : Type} (round law : Hole → Prop) (any : ∀ h, round h → law h) (ours : Hole) (is : round ours) :
    law ours := any ours is

theorem bridge_is_needed : ∃ (round law : Bool → Prop) (ours : Bool), (∀ h, round h → law h) ∧ ¬ law ours :=
  ⟨fun h => h = true, fun h => h = true, false, fun _ h => h, by decide⟩

/-! The flash and the hole's size: a hole that is a little roomier still holds the README; one a bit too small doesn't. -/
theorem spare_room_is_enough (N M loss : Nat) (spare : N + loss ≤ M) : N ≤ M - loss := by omega

end CheckRowsC
