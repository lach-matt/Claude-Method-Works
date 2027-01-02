/- Item 1043, second reader X3 of parts E and G.  Core only, no axiom of our own.
   `lo`, `hi`: a table closed under the lowest and the highest common box of any two of its rows. -/

/-- Both boxes asked, causes free to cross: one of the two causes is idle.  So no equation in which two causes count. -/
theorem one_cause_idle (f : Nat → Nat → Nat)
    (lo : ∀ a a' b b', f (min a a') (min b b') = min (f a b) (f a' b'))
    (hi : ∀ a a' b b', f (max a a') (max b b') = max (f a b) (f a' b')) :
    (∀ a b b', f a b = f a b') ∨ (∀ a a' b, f a b = f a' b) := by
  -- on each rectangle of causes one of the two is idle along both its sides
  have rect : ∀ a a' b b', a ≤ a' → b ≤ b' →
      (f a b = f a b' ∧ f a' b = f a' b') ∨ (f a b = f a' b ∧ f a b' = f a' b') := by
    intro a a' b b' h k
    have l := lo a a' b' b
    have u := hi a a' b' b
    rw [Nat.min_eq_left h, Nat.min_eq_right k] at l
    rw [Nat.max_eq_right h, Nat.max_eq_left k] at u
    omega
  have up1 : ∀ a b b', b ≤ b' → f a b ≤ f a b' := by
    intro a b b' k
    have l := lo a a b b'
    rw [Nat.min_self, Nat.min_eq_left k] at l
    omega
  have up2 : ∀ a a' b, a ≤ a' → f a b ≤ f a' b := by
    intro a a' b h
    have l := lo a a' b b
    rw [Nat.min_self, Nat.min_eq_left h] at l
    omega
  by_cases H : ∀ a b b', f a b = f a b'
  · exact Or.inl H
  · refine Or.inr ?_
    have ⟨a0, H1⟩ := Classical.not_forall.mp H
    have ⟨b1, H2⟩ := Classical.not_forall.mp H1
    have ⟨b2, H3⟩ := Classical.not_forall.mp H2
    intro a a' b
    -- one wide rectangle round everything named
    let p := min a0 (min a a'); let q := max a0 (max a a')
    let r := min b (min b1 b2); let s := max b (max b1 b2)
    have hp0 : p ≤ a0 := by omega
    have hp1 : p ≤ a := by omega
    have hp2 : p ≤ a' := by omega
    have hq0 : a0 ≤ q := by omega
    have hq1 : a ≤ q := by omega
    have hq2 : a' ≤ q := by omega
    have hr0 : r ≤ b := by omega
    have hr1 : r ≤ b1 := by omega
    have hr2 : r ≤ b2 := by omega
    have hs0 : b ≤ s := by omega
    have hs1 : b1 ≤ s := by omega
    have hs2 : b2 ≤ s := by omega
    have rs : r ≤ s := Nat.le_trans hr0 hs0
    -- at a0 the second cause counts, so the first is idle on both strips beside a0
    have c1 := up1 a0 r b1 hr1; have c2 := up1 a0 b1 s hs1
    have c3 := up1 a0 r b2 hr2; have c4 := up1 a0 b2 s hs2
    have L := rect p a0 r s hp0 rs
    have R := rect a0 q r s hq0 rs
    have W := rect p q r b (Nat.le_trans hp0 hq0) hr0
    have d1 := up2 p a r hp1; have d2 := up2 a q r hq1
    have A := rect p a r s hp1 rs
    have A' := rect p a' r s hp2 rs
    have e1 := up2 p a b hp1; have e2 := up2 a q b hq1
    have e3 := up2 p a' b hp2; have e4 := up2 a' q b hq2
    have Z := rect p q b s (Nat.le_trans hp0 hq0) hs0
    have m1 := up1 p r b hr0; have m2 := up1 p b s hs0
    have n1 := up1 q r b hr0; have n2 := up1 q b s hs0
    omega

/-- Asked by the lowest box alone the sentence is too wide: the scarcer of two stuffs sets the yield, both count, and the
lowest common box of any two rows is the law's own. -/
theorem scarcer_is_kept (a a' b b' : Nat) : min (min a a') (min b b') = min (min a b) (min a' b') := by omega
theorem scarcer_both_count : min 1 2 ≠ min 2 2 ∧ min 2 1 ≠ min 2 2 := by decide
/-- Its highest common box is not. -/
theorem scarcer_top_fails : max (min 1 2) (min 2 1) ≠ min (max 1 2) (max 2 1) := by decide

/-- Rows that don't cross, effect rising in both: the lowest common box is the lower row itself, nothing new is asked. -/
theorem in_step_asks_nothing (f : Nat → Nat → Nat) (a a' b b' : Nat) (h : a ≤ a') (k : b ≤ b') (up : f a b ≤ f a' b') :
    min a a' = a ∧ min b b' = b ∧ min (f a b) (f a' b') = f a b := by omega

/-- «Right each time» is owed to the one-way wall and not to the program.  Places (strength, weight), one column turned;
a yes that spreads upward along both causes is kept by both boxes, and so is a no. -/
theorem yes_is_kept (Y : Nat → Nat → Prop) (up : ∀ a a' w w', a ≤ a' → w ≤ w' → Y a w → Y a' w')
    (a a' w w' : Nat) (p : Y a w) (q : Y a' w') : Y (min a a') (max w w') ∧ Y (max a a') (min w w') := by
  rcases Nat.le_total a a' with h | h <;> rcases Nat.le_total w w' with k | k
  · rw [Nat.min_eq_left h, Nat.max_eq_right h, Nat.max_eq_right k, Nat.min_eq_left k]
    exact ⟨up _ _ _ _ (Nat.le_refl _) k p, up _ _ _ _ h (Nat.le_refl _) p⟩
  · rw [Nat.min_eq_left h, Nat.max_eq_right h, Nat.max_eq_left k, Nat.min_eq_right k]; exact ⟨p, q⟩
  · rw [Nat.min_eq_right h, Nat.max_eq_left h, Nat.max_eq_right k, Nat.min_eq_left k]; exact ⟨q, p⟩
  · rw [Nat.min_eq_right h, Nat.max_eq_left h, Nat.max_eq_left k, Nat.min_eq_right k]
    exact ⟨up _ _ _ _ (Nat.le_refl _) k q, up _ _ _ _ h (Nat.le_refl _) q⟩

/-- The CAN is not the DOES: that the defined geometry is a place of rest doesn't say that anything ends there. -/
theorem rest_isnt_arrival : ∃ (S : Type) (step : S → S) (home start : S), step home = home ∧ ∀ n, Nat.repeat step n start ≠ home :=
  ⟨Bool, id, true, false, rfl, fun n => by
    have h : ∀ k, Nat.repeat (id : Bool → Bool) k false = false := fun k => by
      induction k with
      | zero => rfl
      | succ k ih => exact ih
    rw [h n]; decide⟩

#print axioms one_cause_idle
#print axioms yes_is_kept
#print axioms rest_isnt_arrival
