/-  OneWhole960.lean -- item 960: which part of "all together, one whole" (163) does a law demand, allow, forbid?
    Lean 4 core only, no axioms added.  Amounts and counts; nothing on how a share is found or read. -/
namespace OneWhole960

/-- **The hold.** Energies as squares, room as cubes (a hole of five dimensions: room goes as energy to the power
    3/2).  With one energy (a^2 + b^2 = c^2) two holes, neither of them nought, have less room than the one. -/
theorem one_hole_and_no_two (a b c : Nat) (ha : 0 < a) (hb : 0 < b) (h : a * a + b * b = c * c) :
    a * a * a + b * b * b < c * c * c := by
  have ac : a < c := by
    apply Nat.lt_of_not_le; intro g
    have := Nat.mul_le_mul g g
    have : 0 < b * b := Nat.mul_pos hb hb
    omega
  have bc : b < c := by
    apply Nat.lt_of_not_le; intro g
    have := Nat.mul_le_mul g g
    have : 0 < a * a := Nat.mul_pos ha ha
    omega
  have h1 : a * a * a < a * a * c := Nat.mul_lt_mul_of_pos_left ac (Nat.mul_pos ha ha)
  have h2 : b * b * b < b * b * c := Nat.mul_lt_mul_of_pos_left bc (Nat.mul_pos hb hb)
  have h3 : a * a * c + b * b * c = c * c * c := by rw [← Nat.add_mul, h]
  omega

/-- **The count.** A law that sends unlike READMEs to unlike ends (one-to-one) sends at most m of any list of them into
    m given ends.  So of 2^N at most m: odds of m in 2^N at the most, whatever the law. -/
theorem few_land {α β : Type} [DecidableEq β] (f : α → β) (inj : ∀ x y, f x = f y → x = y) :
    ∀ (S : List β) (xs : List α), xs.Nodup → (∀ x ∈ xs, f x ∈ S) → xs.length ≤ S.length := by
  intro S
  induction S with
  | nil =>
    intro xs _ h
    cases xs with
    | nil => simp
    | cons x t => exact absurd (h x (by simp)) (by simp)
  | cons s S ih =>
    intro xs nd h
    by_cases hx : ∃ x ∈ xs, f x = s
    · obtain ⟨x, hxm, hxs⟩ := hx
      have p : xs.Perm (x :: xs.filter (fun y => decide (f y ≠ s))) := by
        clear ih
        induction xs with
        | nil => simp at hxm
        | cons y t iht =>
          have ndt := (List.nodup_cons.mp nd).2
          have ny := (List.nodup_cons.mp nd).1
          by_cases hy : f y = s
          · have yx : y = x := inj _ _ (hy.trans hxs.symm)
            subst yx
            have : (y :: t).filter (fun z => decide (f z ≠ s)) = t := by
              rw [List.filter_cons]; simp only [hy, ne_eq, not_true, decide_false]
              simp only [Bool.false_eq_true, if_false]
              apply List.filter_eq_self.mpr
              intro z hz
              have : f z ≠ s := fun e => ny ((inj z y (e.trans hy.symm)) ▸ hz)
              simp [this]
            rw [this]
          · have xt : x ∈ t := by
              rcases List.mem_cons.mp hxm with e | e
              · subst e; exact absurd hxs hy
              · exact e
            have := iht ndt (fun z hz => h z (List.mem_cons_of_mem _ hz)) xt
            rw [List.filter_cons]; simp only [hy, ne_eq, not_false_eq_true, decide_true, if_true]
            exact (this.cons y).trans (List.Perm.swap x y _)
      have hl := p.length_eq
      have nd' : (xs.filter (fun y => decide (f y ≠ s))).Nodup := nd.filter _
      have := ih (xs.filter (fun y => decide (f y ≠ s))) nd' (by
        intro z hz
        have hz' := List.mem_filter.mp hz
        rcases List.mem_cons.mp (h z hz'.1) with e | e
        · simp [e] at hz'
        · exact e)
      simp only [List.length_cons] at *
      omega
    · have := ih xs nd (by
        intro z hz
        rcases List.mem_cons.mp (h z hz) with e | e
        · exact absurd ⟨z, hz, e⟩ hx
        · exact e)
      simp only [List.length_cons]
      omega

/-- **A law that takes each piece by itself:** all are over just if each one is. -/
theorem whole_only_if_each {α : Type} (step : α → α) (there : α → Bool) (xs : List α) :
    ((xs.map step).all there) = (xs.all fun x => there (step x)) := by
  induction xs with
  | nil => rfl
  | cons x t ih => simp [ih]

/-- **All m + 1 pieces into one of k places by chance:** k ways of k^(m+1), at most 1 in 2^m. -/
theorem all_one_way_is_rare (k m : Nat) (h : 2 ≤ k) : k * 2 ^ m ≤ k ^ (m + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]
  exact Nat.mul_le_mul_right k (Nat.pow_le_pow_left h m)

/-- **Has less others.**  has + astray is all the room there is; with no word back n can use has - astray.  A list of
    L fits just if twice what is astray and L go into the whole. -/
theorem has_less_others (has astray all L : Nat) (h : has + astray = all) :
    astray + L ≤ has ↔ 2 * astray + L ≤ all := by omega

/-- **Alike places, two or more:** n has no more than the others together, so nothing is left to use. -/
theorem alike_gives_nothing (k x : Nat) (h : 2 ≤ k) : x ≤ (k - 1) * x := by
  have : 1 * x ≤ (k - 1) * x := Nat.mul_le_mul_right x (by omega)
  omega

/-- **Bit for bit:** what n has of the sharing and what the rest has make up all of it, 2N, at every moment.  So n has
    all just if the rest has nothing. -/
theorem all_there_or_not (atn rest N : Nat) (h : atn + rest = 2 * N) : atn = 2 * N ↔ rest = 0 := by omega

/- Broken copies: every one of these is false, and must be refused.
--BAD two holes have as much room as one
theorem bad1 (a b c : Nat) (h : a * a + b * b = c * c) : c * c * c ≤ a * a * a + b * b * b := by
  have := one_hole_and_no_two a b c; grind
--END
--BAD the count without one-to-one
theorem bad2 (f : Nat → Nat) (S xs : List Nat) (nd : xs.Nodup) (h : ∀ x ∈ xs, f x ∈ S) : xs.length ≤ S.length :=
  few_land f (by intro x y e; grind) S xs nd h
--END
--BAD rare at one place too
theorem bad3 (k m : Nat) (h : 1 ≤ k) : k * 2 ^ m ≤ k ^ (m + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]
  exact Nat.mul_le_mul_right k (Nat.pow_le_pow_left h m)
--END
--BAD astray counted once
theorem bad4 (has astray all L : Nat) (h : has + astray = all) : astray + L ≤ has ↔ astray + L ≤ all := by omega
--END
--BAD one place alone gives nothing
theorem bad5 (k x : Nat) (h : 1 ≤ k) : x ≤ (k - 1) * x := by
  have : 1 * x ≤ (k - 1) * x := Nat.mul_le_mul_right x (by omega)
  omega
--END
--BAD n has all though the rest has some
theorem bad6 (atn rest N : Nat) (h : atn + rest = 2 * N) : atn = 2 * N := by omega
--END
--BAD one piece over is all over
theorem bad7 (step : Nat → Nat) (there : Nat → Bool) (xs : List Nat) :
    ((xs.map step).all there) = (xs.any fun x => there (step x)) := by
  induction xs with
  | nil => rfl
  | cons x t ih => simp [ih]
--END
-/

end OneWhole960
