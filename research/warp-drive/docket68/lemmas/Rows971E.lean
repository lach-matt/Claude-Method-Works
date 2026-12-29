-- Item 971, list E: the algebra under the gaps (Lean 4, core only)

/-- the ledger of row E3 closes for every energy and every ceiling: so that it closes says nothing -/
theorem ledger_always (E ceiling : Nat) :
    ∃ copy rest : Nat, copy ≤ ceiling ∧ E = copy + rest :=
  ⟨min E ceiling, E - min E ceiling, by omega, by omega⟩

/-- one sky, one total: if ours gives all of E back and the second face gives out E as well, as much lay there before -/
theorem one_sky (E lay ours theirs : Nat) (kept : E + lay = ours + theirs)
    (h1 : ours = E) (h2 : theirs = E) : lay = E := by omega

/-- nothing lay there: then not both -/
theorem one_sky_empty (E ours theirs : Nat) (pos : 0 < E) (kept : E + 0 = ours + theirs) :
    ¬ (ours = E ∧ theirs = E) := by omega

def drops (w : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => drops w n + (w n - w (n + 1))

/-- whatever way a hole ends, by steps of any size, what it has given out is what it weighed less what is left -/
theorem any_ending (w : Nat → Int) (n : Nat) : drops w n = w 0 - w n := by
  induction n with
  | zero => simp [drops]
  | succ k ih => simp only [drops, ih]; omega

/-- two unlike things with one list: nobody can write a rule that gets each back from it -/
theorem no_way_back {A B : Type} (list : A → B) (x y : A) (unlike : x ≠ y) (same : list x = list y) :
    ¬ ∃ back : B → A, back (list x) = x ∧ back (list y) = y := by
  intro ⟨back, hx, hy⟩
  apply unlike
  rw [← hx, ← hy, same]
