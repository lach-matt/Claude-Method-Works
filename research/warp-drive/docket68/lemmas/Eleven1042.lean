/- Eleven1042: the eleven open questions as debts, and what they come down to (item 1042). Lean 4, core only.
   A README is a whole number (its string); "n tells it" is told as in Statement998.lean.
   Part 1 is about the way out (questions 1, 8, 9). Part 2 is bookkeeping: it is exact for the questions AS THE PAGE TELLS
   THEM, and it proves nothing about the world. -/
namespace Eleven1042

/-- What at a place tells README `s` by itself (as in Statement998). -/
def Tells {State : Type} (at_ : Nat → State) (s : Nat) : Prop := ∀ s', at_ s = at_ s' → s = s'

/-- LANDS (1030): what the hole held can be worked back from what is at n in the end. -/
def Lands {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) : Prop :=
  ∃ back : State → Inside, ∀ s, back (atN s) = held s

/-- "The face lasts": once it has shut nothing of the README is still to come at n: `late` is alike for all. -/
def FaceLasts {Late : Type} (late : Nat → Late) : Prop := ∀ s s', late s = late s'

/-! ### Part 1: questions one, eight and nine -/

/-- Question one. Where the hole tells the README and LANDS holds, n tells it. No pair is spoken of anywhere. -/
theorem no_pair_is_asked {Inside State : Type} (held : Nat → Inside) (atN : Nat → State)
    (hole : ∀ s, Tells held s) (lands : Lands held atN) : ∀ s, Tells atN s := by
  intro s s' h
  obtain ⟨back, b⟩ := lands
  exact hole s s' (by rw [← b s, ← b s', h])

/-- Question eight isn't enough by itself: the face lasts till all that comes at n is out, and all the same the README is here. -/
theorem a_lasting_face_isnt_enough : ∃ (held early late here : Nat → Nat), (∀ s, Tells held s) ∧ FaceLasts late ∧
    (∀ s, Tells here s) ∧ ¬ Lands held (fun s => (early s, late s)) :=
  ⟨fun s => s, fun _ => 0, fun _ => 0, fun s => s, fun _ _ h => h, fun _ _ => rfl, fun _ _ h => h,
   fun ⟨back, b⟩ => by have h0 := b 0; have h1 := b 1; rw [h0] at h1; exact absurd h1 (by decide)⟩

/-- And it isn't needed: next to nothing gets out while the face is white, all of it comes later, and LANDS holds. -/
theorem the_face_neednt_last : ∃ (held early late : Nat → Nat), (∀ s, Tells held s) ∧ ¬ FaceLasts late ∧
    Lands held (fun s => (early s, late s)) :=
  ⟨fun s => s, fun _ => 0, fun s => s, fun _ _ h => h, fun h => absurd (h 0 1) (by decide), fun x => x.2, fun _ => rfl⟩

/-- What it is, then, is one road to question nine: if all that the hole held passes n's face before that shuts, LANDS holds. -/
theorem a_road_to_nine {Inside Early Late : Type} (held : Nat → Inside) (early : Nat → Early) (late : Nat → Late)
    (inTime : Lands held early) : Lands held (fun s => (early s, late s)) := by
  obtain ⟨back, b⟩ := inTime
  exact ⟨fun x => back x.1, b⟩

/-- Question nine is the one that is needed: without LANDS, beside a hole that tells all, n doesn't tell every README. -/
theorem nine_is_needed {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) (no : ¬ Lands held atN) :
    ¬ ∀ s, Tells atN s := fun t => by
  classical
  exact no ⟨fun x => if h : ∃ s, atN s = x then held (Classical.choose h) else held 0, fun s => by
    have h : ∃ r, atN r = atN s := ⟨s, rfl⟩
    simp only [h, dite_true]
    exact congrArg held (t s _ (Classical.choose_spec h).symm).symm⟩

/-! ### Part 2: bookkeeping. Eight names, eleven questions -/

/-- The eleven debts as the page tells them, in the eight names. -/
def owed (gather loaded lands taker turn sides shares near : Bool) : List Bool :=
  [ lands                        -- 1  what do the pairs do to the way?  (they buy room; the rest is nine's)
  , gather                       -- 2  what sends the README in along the lines?
  , near                         -- 3  what rests the two planes?
  , lands && near                -- 4  by what law is n realized here, and only then?
  , sides                        -- 5  how alike are our plane's two sides?
  , gather && loaded && near     -- 6  how does it come to be, with both planes in it?
  , turn                         -- 7  what law lets it go, and pays?
  , lands                        -- 8  does the edge stay open?  (one road to nine)
  , lands                        -- 9  what sends all of it to n?
  , taker                        -- 10 what catches it, where does its energy go?
  , shares && taker ]            -- 11 is their matter there, and what says "now"?

/-- The eight give all eleven, and all eleven give the eight back: nothing is lost and nothing added. -/
theorem eight_are_the_eleven : ∀ a b c d e f g h : Bool,
    ((owed a b c d e f g h).all id = true) ↔ (a && b && c && d && e && f && g && h) = true := by decide

/-- None of the eight can go: leave any one out, keep the other seven, and a question stays open. -/
theorem none_can_go :
    (owed false true true true true true true true).all id = false ∧ (owed true false true true true true true true).all id = false ∧
    (owed true true false true true true true true).all id = false ∧ (owed true true true false true true true true).all id = false ∧
    (owed true true true true false true true true).all id = false ∧ (owed true true true true true false true true).all id = false ∧
    (owed true true true true true true false true).all id = false ∧ (owed true true true true true true true false).all id = false := by decide

/-- What the theorem has (all but NEAR) leaves three open: 3, 4 and 6, and each of them only for the one hole's second plane. -/
theorem only_the_one_hole_asks_near : owed true true true true true true true false =
    [true, true, false, false, true, false, true, true, true, true, true] := by decide

/-- The four things that the trip still needs, by themselves, close five: 1, 2, 8, 9 and 10; half of 11 is theirs, too. -/
theorem the_four_needs_close : owed true true true true false false false false =
    [true, true, false, false, false, false, false, true, true, true, false] := by decide

/-- Added by the second reader. The ledger of 1030: a hole of just the README's size that glows here needs pairs, or glow at n, and so
    n's plane on it; with neither it needs more room. So NEAR fills a place that the pairs, or room, can fill as well. -/
theorem pairs_near_or_room (N here room pairs atN : Nat) (ledger : N + here ≤ room + pairs + atN) (glows : 0 < here) :
    0 < pairs ∨ 0 < atN ∨ N < room := by omega

end Eleven1042
