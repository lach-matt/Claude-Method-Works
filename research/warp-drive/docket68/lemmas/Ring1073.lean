/- RING-1073 (item 1073): the small finite steps under the sums of ring_1073.py. Core only. -/
namespace Ring1073

/-- A rule that somebody can undo leaves the order of a whole file whole. -/
theorem undone {α β : Type} (f : α → β) (g : β → α) (h : ∀ x, g (f x) = x) (l : List α) :
    (l.map f).map g = l := by
  induction l with
  | nil => rfl
  | cons a t ih => simp [h a, ih]

/-- If two lanes end in one, nobody can undo it. -/
theorem two_in_one {α β : Type} (f : α → β) (a b : α) (ne : a ≠ b) (same : f a = f b) :
    ¬ ∃ g : β → α, ∀ x, g (f x) = x := by
  intro ⟨g, h⟩
  exact ne (by rw [← h a, ← h b, same])

/-- A rule that hangs on the ring's pattern can be one to one for each pattern, and still no one rule undoes it:
who undoes it needs the pattern. -/
theorem needs_the_pattern : ∃ f : Bool → Bool → Bool,
    (∀ w, ∃ g : Bool → Bool, ∀ x, g (f w x) = x) ∧ ¬ ∃ g : Bool → Bool, ∀ w x, g (f w x) = x := by
  refine ⟨fun w x => xor w x, ?_, ?_⟩
  · intro w; exact ⟨fun y => xor w y, by cases w <;> decide⟩
  · intro ⟨g, h⟩
    have a := h false false
    have b := h true true
    simp at a b
    rw [a] at b; exact Bool.noConfusion b

/-- Charge and lines as signs (true: plus; true: lines run out of the hole). In its lowest step the spin lies along
the lines for plus and against them for minus; it runs in. `right` says whether it is right-handed. -/
def spinOut (plus out : Bool) : Bool := plus == out
def right (plus out : Bool) : Bool := !(spinOut plus out)
/-- The W takes left-handed electrons and right-handed positrons. -/
def weak (plus out : Bool) : Bool := if plus then right plus out else !(right plus out)

/-- Lines that run out of the hole: neither the electron nor the positron that runs in has weak charge.
Lines that run in: both have. -/
theorem lines_decide : ∀ plus out, weak plus out = !out := by decide

/-- Lanes: a lepton pair's 2k go over into k and k; of a quark pair's 2k and k the other way k go on, k turn back. -/
theorem lanes_over (k : Nat) : k + k = 2 * k ∧ 2 * k - k = k ∧ (2 * k - k) + k = 2 * k := by omega

/-- Ten lanes a line less two; six less one: the eight and five that the hole glows on. -/
theorem eight_and_five : (3 + 7 - 2 = 8) ∧ (2 + 4 - 1 = 5) := by decide

/-- What is told here and what is told there add up to twice what one half holds: a bit told here is one less there. -/
theorem told_here_lost_there (here there twice : Nat) (h : here + there = twice) (h' : Nat) (hh : h' ≤ there) :
    (here + h') + (there - h') = twice := by omega

end Ring1073
