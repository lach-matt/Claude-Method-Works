/- CHECK-LINKS-998: the row ENCODE in its general form, and the README as one case. Core Lean only. -/

/-- Any kind of whole number that there is at all has a least one. -/
theorem least (P : Nat → Prop) (n : Nat) (h : P n) : ∃ k, P k ∧ ∀ m, P m → k ≤ m := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases g : ∃ m, m < n ∧ P m
    · obtain ⟨m, l, pm⟩ := g; exact ih m l pm
    · exact ⟨n, h, fun m pm => Nat.le_of_not_lt fun l => g ⟨m, l, pm⟩⟩

/-- Lies of parts: `same` says that one can be led into the other with every wall kept, like parts exchanged or not;
    `reads` turns a string (a whole number) into the lie it tells, if it tells one. -/
structure Parts (D : Type) where
  same : D → D → Prop
  eqv : Equivalence same
  reads : Nat → Option D

/-- THE ROW, for any finite thing. Its one premise `play` says that each thing has a lie that some string tells. Then
    there is a code: a lie of the same thing comes back; one string for one thing, unlike strings for unlike things;
    and no shorter string tells it. -/
theorem one_code {D : Type} (T : Parts D) (play : ∀ d, ∃ n e, T.reads n = some e ∧ T.same e d) :
    ∃ c : D → Nat, (∀ d, ∃ e, T.reads (c d) = some e ∧ T.same e d) ∧ (∀ a b, c a = c b ↔ T.same a b) ∧
      ∀ d n e, T.reads n = some e → T.same e d → c d ≤ n := by
  have h : ∀ d, ∃ k, (∃ e, T.reads k = some e ∧ T.same e d) ∧
      ∀ m, (∃ e, T.reads m = some e ∧ T.same e d) → k ≤ m := fun d => by
    obtain ⟨n, e, r⟩ := play d; exact least _ n ⟨e, r⟩
  refine ⟨fun d => Classical.choose (h d), fun d => (Classical.choose_spec (h d)).1, fun a b => ⟨fun q => ?_, fun s => ?_⟩,
    fun d n e r s => (Classical.choose_spec (h d)).2 n ⟨e, r, s⟩⟩
  · obtain ⟨e, r, s⟩ := (Classical.choose_spec (h a)).1
    obtain ⟨f, r', s'⟩ := (Classical.choose_spec (h b)).1
    have q' : Classical.choose (h a) = Classical.choose (h b) := q
    rw [q', r'] at r
    cases r
    exact T.eqv.trans (T.eqv.symm s) s'
  · apply Nat.le_antisymm
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h b)).1
      exact (Classical.choose_spec (h a)).2 _ ⟨e, r, T.eqv.trans s' (T.eqv.symm s)⟩
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h a)).1
      exact (Classical.choose_spec (h b)).2 _ ⟨e, r, T.eqv.trans s' s⟩

/-- Where `play` comes from: walls that are strict leave each thing some room (`opens`), and whole-number lies come as
    near as you like to any lie (`dense`). `Open` is any notion of "with some play". -/
theorem play_of_strict {D : Type} (T : Parts D) (Open : (D → Prop) → Prop)
    (opens : ∀ d, Open fun e => T.same e d) (dense : ∀ U, Open U → (∃ x, U x) → ∃ n e, T.reads n = some e ∧ U e) :
    ∀ d, ∃ n e, T.reads n = some e ∧ T.same e d := fun d => dense _ (opens d) ⟨d, T.eqv.refl d⟩

/-- What no wall tells apart no code tells apart: whoever wants a magnet's sense in the string must put it in `same`. -/
theorem blind {D : Type} (T : Parts D) (c : D → Nat) (h : ∀ a b, T.same a b → c a = c b) (a b : D) (s : T.same a b)
    (read : Nat → Bool) : read (c a) = read (c b) := by rw [h a b s]

inductive Reach {X : Type} (step : X → X → Prop) : X → X → Prop
  | rest (x) : Reach step x x
  | go {x y z} : Reach step x y → step y z → Reach step x z

theorem Reach.trans {X : Type} {step : X → X → Prop} {x y z : X} (p : Reach step x y) (q : Reach step y z) :
    Reach step x z := by
  induction q with
  | rest => exact p
  | go _ s ih => exact .go ih s

/-- The bridge to print: put helpers beside each lie (a direction between two sticks, a root for each wall). If the
    helpers of one lie hang together, and each step below can be done above, the rooms above are the rooms below. -/
theorem same_rooms {E X : Type} (p : E → X) (up : E → E → Prop) (down : X → X → Prop)
    (a : ∀ e f, up e f → Reach down (p e) (p f)) (b : ∀ e y, down (p e) y → ∃ e' f, Reach up e e' ∧ up e' f ∧ p f = y)
    (c : ∀ e f, p e = p f → Reach up e f) (e f : E) : Reach up e f ↔ Reach down (p e) (p f) := by
  constructor
  · intro h
    induction h with
    | rest => exact .rest _
    | go _ s ih => exact ih.trans (a _ _ s)
  · intro h
    have k : ∀ y, Reach down (p e) y → ∃ g, p g = y ∧ Reach up e g := by
      intro y h
      induction h with
      | rest => exact ⟨e, rfl, .rest _⟩
      | go _ s ih =>
        obtain ⟨g, q, r⟩ := ih
        subst q
        obtain ⟨g', f', r', s', q'⟩ := b g _ s
        exact ⟨f', q', .go (r.trans r') s'⟩
    obtain ⟨g, q, r⟩ := k _ h
    exact r.trans (c g f q)

/-- 1.42 arms is more than six arms at right angles can have, or a ring of four, or of three. -/
theorem shut_out : 2 * 100 ^ 2 < 142 ^ 2 ∧ 1 * 100 ^ 2 < 142 ^ 2 := by decide

/-- The README: atoms at places, by element; `table` says which lies are allowed and what may be led into what. -/
theorem readme (Lie : Type) (table : Parts Lie) (play : ∀ d, ∃ n e, table.reads n = some e ∧ table.same e d) :
    ∃ c : Lie → Nat, ∀ a b, c a = c b ↔ table.same a b := by
  obtain ⟨c, _, h, _⟩ := one_code table play; exact ⟨c, h⟩

#print axioms one_code
#print axioms same_rooms
#print axioms play_of_strict
