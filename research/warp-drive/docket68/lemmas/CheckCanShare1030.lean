/- CheckCanShare1030: the second reader's theorems on CANSHARE-1030 (item 1030). Lean 4, core only. Bits are whole numbers; a README is a
   whole number (its string); "nothing in common" is told as "unlike", as in Statement998.lean. -/
namespace CheckCanShare1030

/-- What at a place tells README `s` by itself (as in Statement998). -/
def Tells {State : Type} (at_ : Nat → State) (s : Nat) : Prop := ∀ s', at_ s = at_ s' → s = s'

/-- LANDS as the page's formal line has it: what the hole held can be worked back from what is at n. -/
def Lands {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) : Prop := ∃ back : State → Inside, ∀ s, back (atN s) = held s

/-- Along lanes no order of hot and cool fits README and glow into less than 4/3 N. `made`: the room that N bits in and g bits out can have
    made, at the least (squares: 2 M g ≥ N² − g²). -/
theorem least_room (N g M : Nat) (fits : N + g ≤ M) (made : N * N ≤ 2 * (M * g) + g * g) : 3 * M ≥ 4 * N := by
  apply Classical.byContradiction; intro h
  have a : 3 * g + 1 ≤ N := by omega
  have b : 3 * (M * g) ≤ 4 * (N * g) := by
    have := Nat.mul_le_mul_right g (show 3 * M ≤ 4 * N by omega); rwa [Nat.mul_assoc, Nat.mul_assoc] at this
  have c : 3 * (g * g) ≤ N * g := by
    have := Nat.mul_le_mul_right g (show 3 * g ≤ N by omega); rwa [Nat.mul_assoc] at this
  have d : 3 * (N * g) + N ≤ N * N := by
    have := Nat.mul_le_mul_left N a; rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm] at this; exact this
  omega

/-- Beside a hole that tells all, LANDS in its formal line *is* the formal line of PAIRS, «n tells it»: neither larger nor smaller. What falls
    with PAIRS is the pairs, which its formal line never named. -/
theorem lands_is_tells {Inside State : Type} (held : Nat → Inside) (atN : Nat → State) (hole : ∀ s, Tells held s) :
    Lands held atN ↔ ∀ s, Tells atN s :=
  ⟨fun ⟨back, b⟩ s s' h => hole s s' (by rw [← b s, ← b s', h]), fun t => by
    classical
    exact ⟨fun x => if h : ∃ s, atN s = x then held (Classical.choose h) else held 0, fun s => by
      have h : ∃ r, atN r = atN s := ⟨s, rfl⟩
      simp only [h, dite_true]
      exact congrArg held (t s _ (Classical.choose_spec h).symm).symm⟩⟩

/-- After a write into room 2 N our face goes on alone, `h` bits more here, two for each bit of room lost (lanes). What the hole then tells: each such
    bit costs one and a half. All that n gets later comes out of that hole, so n tells no more. -/
theorem each_bit_here_costs (told h N left : Nat) (fits : told + (N + h) ≤ left) (lost : 2 * left + h ≤ 4 * N) :
    2 * told + 3 * h ≤ 2 * N := by omega

/-- So with room for just 2 N our face may not go on at all. -/
theorem not_one_bit (told h N left : Nat) (fits : told + (N + h) ≤ left) (lost : 2 * left + h ≤ 4 * N) (all : N ≤ told) : h = 0 := by omega

/-- To go on here for one more write of N bits it takes room for three and a half. -/
theorem one_more_write (N room left : Nat) (fits : N + (N + N) ≤ left) (lost : 2 * left + N ≤ 2 * room) : 7 * N ≤ 2 * room := by omega

/-- The one hole at the README's own size: README and our glow just fit beside n's glow while the hole has all its room; one bit of room lost
    while both planes glow alike, and it no longer fits. -/
theorem one_hole_goes_on (N here atN room : Nat) (alike : here = atN) (shrunk : room + 1 ≤ N) : ¬ N + here ≤ room + atN := by omega

/-- The last clause of `the_statement`, here and in Statement998.lean, is true with no premise: the object that set out is such a body. -/
theorem old_clause_asks_nothing {Obj : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (code : ∀ a b, name a = name b ↔ same a b) (o : Obj) :
    ∃ body, name body = name o ∧ same body o := ⟨o, rfl, (code o o).1 rfl⟩

/-- The mended clause speaks of what n builds, and it does ask something: a world where nothing comes over breaks it. -/
theorem mended_clause_asks : ∃ (name : Nat → Nat) (atN : Nat → Nat) (turn : Nat → Nat) (o : Nat), name (turn (atN (name o))) ≠ name o :=
  ⟨fun o => o, fun _ => 0, fun x => x, 1, by decide⟩

end CheckCanShare1030
