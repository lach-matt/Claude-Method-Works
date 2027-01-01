/- Second reader of FORETOLD-1021. Lean 4, core only. S: READMEs. -/
section
variable {S L M B C Held Loose : Type}

/-- The book goes along: a code that gives each README back with its own book gives it back at every place, whatever book the place has. -/
theorem book_goes_along (enc : B → S → M) (dec : B → M → S) (ok : ∀ b s, dec b (enc b s) = s) (ours : B) :
    ∃ read : B → B × M → S, ∀ theirs s, read theirs (ours, enc ours s) = s := ⟨fun _ m => dec m.1 m.2, fun _ s => ok ours s⟩
/-- Without it a place with another book can read another README out of the same bits. -/
theorem other_book_fails : ∃ (enc : Bool → Bool → Bool) (dec : Bool → Bool → Bool), (∀ b s, dec b (enc b s) = s) ∧ ∃ b b' s, dec b' (enc b s) ≠ s :=
  ⟨fun b s => xor b s, fun b m => xor b m, by decide, false, true, true, by decide⟩
/-- "Foretold" counts from where one starts: any number comes out, for some starting list. -/
theorem foretold_hangs_on_start (left any : Nat) : ∃ bare, bare - left = any := ⟨any + left, by omega⟩
/-- What a place draws by its own chance is the same whichever README comes: it tells none from another. -/
theorem drawn_tells_none (draw : C → L) (at_n : S → C → L) (h : ∀ s c, at_n s c = draw c) (s t : S) (c : C) : at_n s c = at_n t c := by rw [h, h]
/-- If the place draws the loose part, the list isn't met to the last bit: of two READMEs alike but for that part it misses one. -/
theorem loose_drawn_misses (draw : Held → C → Loose) (h : Held) (c : C) {x y : Loose} (ne : x ≠ y) : draw h c ≠ x ∨ draw h c ≠ y := by
  by_cases e : draw h c = x
  · exact Or.inr fun f => ne (e.symm.trans f)
  · exact Or.inl e
/-- The counter-case to "motion adds none": one known start of the whole, a law with no chance in it, and every later moment is foretold. -/
theorem known_start_tells_all (run : S → Nat → S) (start : S) (was : S → S) (known : ∀ s, was s = start) (now : S → S) (t : Nat)
    (law : ∀ s, now s = run (was s) t) (a b : S) : now a = now b := by rw [law, law, known, known]
/-- A number in PAIRS that is counted from the shorter code has the foretold part taken off already; taking it off again is a fault. -/
theorem once_only (bare foretold left : Nat) (h : left = bare - foretold) (pos : 0 < foretold) (le : foretold < left) : left - foretold ≠ bare - foretold := by omega
end
#print axioms book_goes_along
#print axioms loose_drawn_misses
#print axioms once_only
