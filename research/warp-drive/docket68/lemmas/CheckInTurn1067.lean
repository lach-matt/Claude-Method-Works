/- Second reader of TURNPLANE-1067 and WHOLEPROTONS-1067, core Lean only. Whole numbers stand for amounts in any one unit. -/
namespace CheckInTurn1067

/-- Counter-case to «as one and no inner edge are one claim»: whoever has more energy than the top of f needs, by e * e,
    never stands still by itself, be there an inner edge (f above nought somewhere within) or not. -/
theorem quick_ones_never_stand (e top : Int) (h : top < e * e) (f : Int) (hf : f ≤ top) : e * e - f ≠ 0 := by omega

/-- So a hole with an inner edge can send all such fallers through with none of them stopped: f is 1 at a place within. -/
theorem an_inner_edge_and_none_stands : ∃ (f : Nat → Int), (∃ r, f r < 0) ∧ (∃ r, 0 < f r) ∧ ∀ r, (2 : Int) * 2 - f r ≠ 0 :=
  ⟨fun r => if r = 0 then 1 else -1, ⟨1, by decide⟩, ⟨0, by decide⟩, by intro r; dsimp; split <;> decide⟩

/-- The premise TURN as it stands and as it is offered. -/
structure Old (turns face watch nothing round one : Prop) : Prop where
  t : turns
  f : face
  w : watch
  n : nothing
  r : round
  o : one
structure New (turns face watch nothing one : Prop) : Prop where
  t : turns
  f : face
  w : watch
  n : nothing
  o : one

/-- The old words give the new ones, whatever the claims are. -/
theorem old_gives_new (a b c d r o : Prop) (h : Old a b c d r o) : New a b c d o := ⟨h.t, h.f, h.w, h.n, h.o⟩

/-- And not the other way: the new ones ask for less. -/
theorem new_gives_old : ¬ (∀ a b c d r o : Prop, New a b c d o → Old a b c d r o) := fun h =>
  (h True True True True False True ⟨trivial, trivial, trivial, trivial, trivial⟩).r

/-- What starts on our plane (angle nought) and goes no further than `reach` isn't at the pole. It says nothing of what was off the plane before. -/
theorem from_the_plane (reach pole : Nat) (h : reach < pole) (s : Nat) (hs : s = 0) : s + reach < pole := by omega

/-- A file that feeds its hole up from e0 to e1 brings more than glows out: so «as much in as out» is a choice, the hole kept at its size. -/
theorem fed_up_brings_more (e0 e1 file glow : Int) (kept : e0 + file = e1 + glow) (grow : e0 < e1) : glow < file := by omega

end CheckInTurn1067
