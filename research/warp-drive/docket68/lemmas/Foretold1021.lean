/- FORETOLD-1021: what law alone can hold of one README, and what is left to be told. Lean 4, core only.
   S: READMEs. L: what follows from laws alone. Counts of bits stand in foretold_1021.py.
   Second reader: CHECK-FORETOLD-1021.md; its corrections are worked in (the book that goes along is new). -/

section Law
variable {S L X E M : Type}

/-- From laws alone: the same for every README. -/
def ByLaw (f : S → L) : Prop := ∀ s t, f s = f t

/-- One way: whatever is made of it, it tells no README from another ... -/
theorem law_tells_none {f : S → L} (h : ByLaw f) (g : L → X) (s t : S) : g (f s) = g (f t) := by rw [h s t]
/-- ... and the other: what tells no README from another, whatever is made of it, is the same for all. -/
theorem tells_none_is_law {f : S → L} (h : ∀ (g : L → Prop) s t, g (f s) = g (f t)) : ByLaw f := by
  intro s t; have := h (fun x => x = f t) s t; simpa using this
/-- So a foretelling that tells but two READMEs apart isn't from laws alone: it was made for one. -/
theorem made_for_it {f : S → L} {s t : S} (h : f s ≠ f t) : ¬ ByLaw f := fun k => h (k s t)

/-- With the law in hand on both sides, what is still told has to tell every README from every other. -/
theorem rest_tells_all {f : S → L} (h : ByLaw f) (msg : S → M) (back : L → M → S) (ok : ∀ s, back (f s) (msg s) = s)
    {s t : S} (e : msg s = msg t) : s = t := by
  rw [← ok s, ← ok t, h s t, e]

/-- The counter-case: a foretelling made for this README tells all of it ... -/
theorem counter_case : ∃ f : S → S, ∀ s, f s = s := ⟨id, fun _ => rfl⟩
/-- ... but out of a list with one foretelling for each README, saying which one is right is as much as the README. -/
theorem which_one_costs (list : E → S) (which : S → E) (ok : ∀ s, list (which s) = s) {s t : S} (e : which s = which t) : s = t := by
  rw [← ok s, ← ok t, e]
/-- What is worked out from something holds no more than that something. -/
theorem worked_out_adds_none (known : S → E) (work : E → L) {s t : S} (e : known s = known t) : work (known s) = work (known t) := by rw [e]
/-- The book goes along: a code that gives each README back with its own book does so at every place, whatever book the place has. -/
theorem book_goes_along {B : Type} (enc : B → S → M) (dec : B → M → S) (ok : ∀ b s, dec b (enc b s) = s) (ours : B) :
    ∃ read : B → B × M → S, ∀ theirs s, read theirs (ours, enc ours s) = s := ⟨fun _ m => dec m.1 m.2, fun _ s => ok ours s⟩
/-- A law of motion that runs one to one: a later moment tells two courses apart just if the earlier one does.
    (So it saves nothing if the earlier moment is as open as the later; a start that is known foretells all.) -/
theorem motion_adds_none (step : S → S) (inj : ∀ s t, step s = step t → s = t) (s t : S) : step s = step t ↔ s = t :=
  ⟨inj s t, fun e => by rw [e]⟩
end Law

/-- n things can't be told apart by fewer than n names. -/
theorem no_fewer : ∀ (m n : Nat) (f : Nat → Nat), (∀ i, i < n → f i < m) → (∀ i j, i < n → j < n → f i = f j → i = j) → n ≤ m := by
  intro m
  induction m with
  | zero => intro n f h _; cases n with
    | zero => exact Nat.le_refl 0
    | succ k => exact absurd (h 0 (Nat.succ_pos k)) (Nat.not_lt_zero _)
  | succ m ih =>
    intro n f h inj
    cases n with
    | zero => exact Nat.zero_le _
    | succ k =>
      -- give the name m, if anyone has it, to the last one, and drop the last
      apply Nat.succ_le_succ
      apply ih k (fun i => if f i = m then f k else f i)
      · intro i hi
        have a := h i (by omega); have b := h k (by omega)
        by_cases c : f i = m
        · have d : f k ≠ m := fun e => by have := inj i k (by omega) (by omega) (by rw [c, e]); omega
          simp only [c, if_true]; omega
        · simp only [c, if_false]; omega
      · intro i j hi hj e
        by_cases c : f i = m <;> by_cases d : f j = m
        · exact inj i j (by omega) (by omega) (by rw [c, d])
        · simp only [c, d, if_true, if_false] at e; have := inj k j (by omega) (by omega) e; omega
        · simp only [c, d, if_true, if_false] at e; have := inj i k (by omega) (by omega) e; omega
        · simp only [c, d, if_false] at e; exact inj i j (by omega) (by omega) e

/-- Both ways at once: if the law leaves k READMEs open, k names are enough, and no fewer. -/
theorem just_k (k : Nat) : (∃ f : Nat → Nat, (∀ i, i < k → f i < k) ∧ ∀ i j, i < k → j < k → f i = f j → i = j) ∧
    ∀ m, (∃ f : Nat → Nat, (∀ i, i < k → f i < m) ∧ ∀ i j, i < k → j < k → f i = f j → i = j) → k ≤ m :=
  ⟨⟨id, fun _ h => h, fun _ _ _ _ e => e⟩, fun m ⟨f, h, inj⟩ => no_fewer m k f h inj⟩

/-- Ties asked for = told + glow - room. In a hole of the README's own size (room = told) that gives off at least 141 bits for each
    hundred that go in, they are 1.41 for each bit that no law foretells: what law takes off the bare list, it takes off here 1.41 times. -/
theorem ties_after_foretelling (bare foretold told room glow ties : Nat) (a : told + foretold = bare) (own : room = told)
    (g : 141 * told ≤ 100 * glow) (h : told + glow ≤ ties + room) : 141 * bare ≤ 100 * ties + 141 * foretold := by omega

#print axioms law_tells_none
#print axioms just_k
#print axioms tells_none_is_law
