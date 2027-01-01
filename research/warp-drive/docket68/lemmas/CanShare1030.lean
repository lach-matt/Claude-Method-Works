/- CanShare1030: item 1030. "Position n shares a README" means: its geometry can form there, under n's laws and from n's
   stock. What that word does, and the theorem's statement with it and without PAIRS. Lean 4, core only.
   A README is a whole number (its string); bits are whole numbers. "Nothing in common" is told as "unlike", as in
   Statement998.lean. Second reader: CHECK-CANSHARE-1030.md; its corrections are worked in. Not in Lean, and told so in CANSHARE-1030.md: every number, and what quanta add to `hole_tells`. -/
namespace CanShare1030

/-! ## 1. The CAN -/

/-- Two places share a README if its geometry can form at each, each by its own laws and from its own stock. -/
def Shares {Uni : Type} (Can : Uni → Nat → Prop) (u v : Uni) (s : Nat) : Prop := Can u s ∧ Can v s

/-- It goes both ways. -/
theorem goes_both_ways {Uni : Type} (Can : Uni → Nat → Prop) (u v : Uni) (s : Nat) :
    Shares Can u v s ↔ Shares Can v u s := ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩

/-- For one and the same README it passes on. -/
theorem passes_on {Uni : Type} (Can : Uni → Nat → Prop) (u v w : Uni) (s : Nat)
    (h : Shares Can u v s) (k : Shares Can v w s) : Shares Can u w s := ⟨h.1, k.2⟩

/-- "They share some README" doesn't pass on: x(n) has elements 1 to 120, y(n) 121 to 240 as its stock lies, e(n) all. -/
theorem some_readme_doesnt_pass_on : ∃ (Can : Fin 3 → Nat → Prop),
    (∃ s, Shares Can 0 1 s) ∧ (∃ s, Shares Can 1 2 s) ∧ ¬ ∃ s, Shares Can 0 2 s :=
  ⟨fun u s => (u = 0 ∧ s ≤ 120) ∨ u = 1 ∨ (u = 2 ∧ 121 ≤ s), ⟨1, by simp [Shares]⟩, ⟨121, by simp [Shares]⟩, by
    rintro ⟨s, h, k⟩; simp at h k; omega⟩

/-- No signal and no tie: whatever else differs between two whole worlds, what ties their places included, a place with the
    same amounts can form the same READMEs. -/
theorem no_signal_no_tie {World Amounts : Type} (amounts : World → Amounts) (can : Amounts → Nat → Prop) (w w' : World)
    (same : amounts w = amounts w') (s : Nat) : can (amounts w) s ↔ can (amounts w') s := by rw [same]

/-- And it is not a tie either: a tied world and an untied one, each with a place that can and each with one that can't. -/
theorem can_isnt_a_tie : ∃ (Can Tied : Bool × Bool → Prop), (∃ w, Can w ∧ ¬ Tied w) ∧ (∃ w, Tied w ∧ ¬ Can w) :=
  ⟨fun w => w.1 = true, fun w => w.2 = true, ⟨(true, false), by decide⟩, ⟨(false, true), by decide⟩⟩

/-- It is the same for all READMEs within the walls, so nothing that is made of it picks one. -/
theorem tells_none {β : Type} (Can : Nat → Prop) (made : Prop → β) (s s' : Nat) (h : Can s) (h' : Can s') :
    made (Can s) = made (Can s') := by
  have e : Can s = Can s' := propext ⟨fun _ => h', fun _ => h⟩
  rw [e]

/-- What asks for more is shared by fewer: if all that s asks for is asked for by s' too, who can form s' can form s. -/
theorem more_asked_fewer_share {Uni Ask : Type} (asks : Nat → Ask → Prop) (meets : Uni → Ask → Prop) (s s' : Nat)
    (less : ∀ a, asks s a → asks s' a) (u : Uni) (h : ∀ a, asks s' a → meets u a) : ∀ a, asks s a → meets u a :=
  fun a x => h a (less a x)

/-! ## 2. What PAIRS did: room, pairs, and what comes out at n -/

/-- The ledger. `all_` is the disorder of hole and n's things together, the README not known; `here` the glow on our side.
    So README and the glow that stays here fit into room, pairs, and what of the glow came out at n. -/
theorem the_ledger (told here atN pairs room all_ N : Nat) (part : all_ ≤ room + pairs + atN) (given : told + here ≤ all_)
    (whole : N ≤ told) : N + here ≤ room + pairs + atN := by omega

/-- On our plane alone, at the README's own size, as many bits glowing out here as come in: N pairs. -/
theorem own_size_our_plane (here pairs room N : Nat) (ledger : N + here ≤ room + pairs + 0) (own : room = N) (w : N ≤ here) :
    N ≤ pairs := by omega

/-- The one hole that both planes run into: what glows out here glows out there. No pair is asked, at the README's own size. -/
theorem one_hole_asks_none (here atN room N : Nat) (own : room = N) (alike : here = atN) : N + here ≤ room + 0 + atN := by omega

/-- A hole that keeps its size, no pairs: room for 2N at the least, for as many bits glow out as come in. -/
theorem twice_the_room (told shared inn glow room N : Nat) (fits : told + shared ≤ room) (all : N ≤ told) (full : inn = N)
    (writes : inn ≤ glow) (shares : glow ≤ shared) : 2 * N ≤ room := by omega

/-- What at a place tells README `s` by itself (as in Statement998). -/
def Tells {State : Type} (at_ : Nat → State) (s : Nat) : Prop := ∀ s', at_ s = at_ s' → s = s'

/-- EDGE, NOLOSS, ROOM: as long as there is room the README lies in the hole beside the glow's other halves, and one lossless
    stirring `mix` has gone over the two. Then the hole by itself has all of the README, however it is stirred. -/
theorem hole_tells {Inside : Type} (held : Nat → Inside) (mix : Nat → Nat → Inside) (halves : Nat → Nat)
    (lossless : ∀ a b a' b', mix a b = mix a' b' → a = a' ∧ b = b') (fits : Nat → Prop) (all : ∀ s, fits s)
    (young : ∀ s, fits s → held s = mix s (halves s)) : ∀ s, Tells held s := fun s s' h =>
  (lossless _ _ _ _ (((young s (all s)).symm.trans h).trans (young s' (all s')))).1

/-- After the write: n by itself needs room for the README, the first glow and what comes out here later. Of B bits that
    come out from then on, here at most half of what is over. *Needed, and at every moment; not enough for the end alone:* the next one. -/
theorem how_much_may_come_out_here (N glow here atN B : Nat) (need : N + glow + here ≤ atN) (all : atN + here = B) :
    2 * here + N + glow ≤ B := by omega

/-- If our face goes on first, with room for just 2N at the write's end and two bits of glow for each bit of room lost: not one bit may come
    out here, for all that n gets later comes out of what the hole then still tells. -/
theorem our_face_first (told h N left : Nat) (fits : told + (N + h) ≤ left) (lost : 2 * left + h ≤ 4 * N) (all : N ≤ told) : h = 0 := by omega

/-- By halves neither side has it. -/
theorem by_halves_neither (N glow here atN : Nat) (pos : 0 < N) (half : atN = here) : ¬ N + glow + here ≤ atN := by omega

/-! ## 3. The statement with the CAN and without PAIRS -/

/-- LANDS: what the hole holds when the write is done comes out at n, so it can be worked back from what is at n. -/
def Lands {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) : Prop :=
  ∃ back : State → Inside, ∀ s, back (atN s) = held s

/-- What the hole tells and n gets, n tells. -/
theorem n_tells {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) (hole : ∀ s, Tells held s)
    (lands : Lands held atN) : ∀ s, Tells atN s := fun s s' h => by
  obtain ⟨back, b⟩ := lands
  exact hole s s' (by rw [← b s, ← b s', h])

/-- Beside a hole that tells all, LANDS in this formal line is the formal line of PAIRS, «n tells it»: neither larger nor smaller. What falls
    with PAIRS is the pairs, which its formal line never named. -/
theorem lands_is_tells {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) (hole : ∀ s, Tells held s) :
    Lands held atN ↔ ∀ s, Tells atN s := ⟨n_tells held atN hole, fun t => by
  classical
  exact ⟨fun x => if h : ∃ s, atN s = x then held (Classical.choose h) else held 0, fun s => by
    have h : ∃ r, atN r = atN s := ⟨s, rfl⟩
    simp only [h, dite_true]
    exact congrArg held (t s _ (Classical.choose_spec h).symm).symm⟩⟩

/-- `gather` GATHER. `arrival` WORLD, LAW, ROOM. `hold` LOADED, with SIDES, THIN, HEAVY. `write` GATHER, LAW, GLOW: the
    README is sent in, at least as many bits glow out (LAW, GLOW), and no more than there is room for beside it (asked of GATHER).
    `young` EDGE, ROOM, and GATHER's «all of it»: nothing of the README is left here or goes off in the glow; with
    `lossless` NOLOSS: as in `hole_tells`. `kept` NOLOSS, END. `lands` LANDS. `taker` TAKER. `shared` is the CAN, a condition
    on n and no claim on the world. Nowhere a pair. *The last clause speaks of what n builds;* «there is a body with that name», as first
    written here and in Statement998.lean, is true with no premise: the object that set out is one. -/
theorem the_statement {Obj Ours Inside State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (size : Nat → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (can : Nat → Prop)
    (gathered : Nat → Prop) (room inn out : Nat → Nat) (onPlane : Nat → Prop) (held : Nat → Inside) (ours : Nat → Ours)
    (atN : Nat → State)
    (gather : ∀ s, gathered s) (arrival : ∀ s, gathered s → 2 * size s ≤ room s) (hold : ∀ s, gathered s → onPlane s)
    (write : ∀ s, onPlane s → inn s = size s ∧ inn s ≤ out s ∧ size s + out s ≤ room s)
    (mix : Nat → Nat → Inside) (halves : Nat → Nat) (lossless : ∀ a b a' b', mix a b = mix a' b' → a = a' ∧ b = b')
    (young : ∀ s, size s + out s ≤ room s → held s = mix s (halves s))
    (kept : ∀ s s', (ours s, atN s) = (ours s', atN s') → s = s')
    (lands : Lands held atN) (turn : State → Obj)
    (taker : ∀ s, can s → Tells atN s → name (turn (atN s)) = s) (o : Obj) (shared : can (name o)) :
    (2 * size (name o) ≤ room (name o) ∧ onPlane (name o) ∧ size (name o) ≤ out (name o)) ∧ Tells held (name o) ∧
    (∀ s s', (ours s, atN s) = (ours s', atN s') → s = s') ∧
    (name (turn (atN (name o))) = name o ∧ same (turn (atN (name o))) o) := by
  have w := write _ (hold _ (gather (name o)))
  have h := hole_tells held mix halves lossless (fun s => size s + out s ≤ room s)
    (fun s => (write s (hold s (gather s))).2.2) young
  have t := taker _ shared (n_tells held atN h lands _)
  exact ⟨⟨arrival _ (gather _), hold _ (gather _), w.1 ▸ w.2.1⟩, h _, kept, t, (code _ _).1 t⟩

/-- Row R5 with the CAN and without PAIRS. BLANK: nothing begins before; LANDS and TAKER: the body stands. -/
theorem row_R5 {Obj Inside State Before Early : Type} (name : Obj → Nat) (can : Nat → Prop) (before : Nat → Before)
    (held : Nat → Inside) (atN : Nat → State) (turn : State → Obj) (blank : ∀ s s', before s = before s')
    (hole : ∀ s, Tells held s) (lands : Lands held atN)
    (taker : ∀ s, can s → Tells atN s → name (turn (atN s)) = s) (s : Nat) (shared : can s) :
    name (turn (atN s)) = s ∧ ∀ (early : Before → Early) (s' : Nat), early (before s) = early (before s') :=
  ⟨taker s shared (n_tells held atN hole lands s), fun early s' => by rw [blank s s']⟩

/-- LANDS can't be left out: the hole has all of the README, and n ends alike for each (all came out here). -/
theorem lands_is_needed : ∃ (held atN : Nat → Nat), (∀ s, Tells held s) ∧ ¬ ∀ s, Tells atN s :=
  ⟨fun s => s, fun _ => 0, fun _ _ h => h, fun t => absurd (t 0 1 rfl) (by decide)⟩

/-- LANDS by itself isn't PAIRS: what comes over tells nothing if the hole told nothing. -/
theorem lands_alone_tells_nothing : ∃ (held atN : Nat → Nat), Lands held atN ∧ ¬ ∀ s, Tells atN s :=
  ⟨fun _ => 0, fun _ => 0, ⟨fun _ => 0, fun _ => rfl⟩, fun t => absurd (t 0 1 rfl) (by decide)⟩

/-- The CAN by itself isn't a body: the geometry can form and nothing forms it (TAKER). -/
theorem can_isnt_does : ∃ (can : Nat → Prop) (atN turn : Nat → Nat), (∀ s, can s) ∧ (∀ s, Tells atN s) ∧
    ∃ s, turn (atN s) ≠ s := ⟨fun _ => True, fun s => s, fun _ => 0, fun _ => trivial, fun _ _ h => h, 1, by decide⟩

end CanShare1030
