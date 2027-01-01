/- Item 1009: is the README's light itself what the matter at position n forms of, or by? Lean 4, core only.
   I: READMEs; L: lights; S: all that is there at the beginning, where n has its own fields alone; B: bodies. -/
namespace LightMatter1009

/-- A count that is kept: n had s, light has none; afterwards n has s', a body of b stands there and o of the opposite
    kind are left. What n gave and what is left of the opposite make up the body. -/
theorem count_closes (s s' b o : Int) (kept : s + 0 = s' + b - o) :
    (s - s') + o = b ∧ (o = 0 → s - s' = b) ∧ (s' = s → o = b) := by
  refine ⟨by omega, fun h => by omega, fun h => by omega⟩

/-- n's own fields hold any two lights apart: what they end as is unlike. So 'something at n that answers no two alike'
    is there wherever a law loses nothing, with no matter at n. -/
theorem fields_answer {I S E : Type} (law : S → E) (inj : ∀ x y, law x = law y → x = y) (light : I → S)
    (told : ∀ i j, light i = light j → i = j) : ∀ i j, law (light i) = law (light j) → i = j :=
  fun i j h => told i j (inj _ _ h)

/-- Given n's fields and a law that can be run backward, each README has a beginning that becomes its own body, and
    something beside it: the opposite body, what flies off. (S is all that comes in; that it is light alone isn't said.) -/
theorem beginnings_written_for_the_fields {I S O B : Type} (law : S → O × B) (back : O × B → S) (h : ∀ z, law (back z) = z)
    (beside : O) (own : I → B) : ∃ light : I → S, ∀ i, (law (light i)).2 = own i :=
  ⟨fun i => back (beside, own i), fun i => by rw [h]⟩

/-- Given any way of writing that tells all READMEs apart, there is an answer that turns each into its own body. -/
theorem answer_for_any_light {I L B : Type} (light : I → L) (told : ∀ i j, light i = light j → i = j) (own : I → B)
    (some_body : B) : ∃ answer : L → B, ∀ i, answer (light i) = own i := by
  classical
  refine ⟨fun l => if h : ∃ i, light i = l then own h.choose else some_body, fun i => ?_⟩
  have h : ∃ j, light j = light i := ⟨i, rfl⟩
  simp only [h, dite_true]
  rw [told _ _ h.choose_spec]

/-- To hold the list isn't enough: a law that loses nothing, a light that tells all READMEs apart, and never once the
    README's own body. -/
theorem holding_the_list_isnt_enough : ∃ (law : Bool → Bool) (light : Bool → Bool),
    (∀ x y, law x = law y → x = y) ∧ (∀ i j, light i = light j → i = j) ∧ ∀ i, law (light i) ≠ i :=
  ⟨fun x => !x, fun i => i, by decide, by decide, by decide⟩

/-- Two things alone never join: each has its rest energy at the least, and the joined thing at rest has less than both.
    Something has to go off. -/
theorem two_alone_never_join (m1 m2 M e1 e2 : Nat) (bound : M < m1 + m2) (h1 : m1 ≤ e1) (h2 : m2 ≤ e2) :
    e1 + e2 ≠ M ∧ ∃ off, 0 < off ∧ e1 + e2 = M + off :=
  ⟨by omega, ⟨e1 + e2 - M, by omega, by omega⟩⟩

/-- It needn't be light: with a third thing like the two, one push p each way shares the energy out (slow bodies, in
    units of their weight: p²/4 for the pair, p²/2 for the third). -/
theorem a_third_will_do : ∃ p energy : Nat, 0 < energy ∧ 4 * energy = p * p + 2 * (p * p) :=
  ⟨2, 3, by decide, by decide⟩

/-- Light out of a place of width b, r away from it: what two grains have against each other, times r, is 2 w b at most.
    So nothing of weight m comes up in pairs where r m is over w b. -/
theorem nothing_forms_far_out (w b m r against : Nat) (rays : r * against ≤ 2 * (w * b)) (enough : 2 * m ≤ against) :
    r * m ≤ w * b := by
  have h : r * (2 * m) ≤ r * against := Nat.mul_le_mul_left r enough
  have e : r * (2 * m) = 2 * (r * m) := by rw [Nat.mul_left_comm]
  omega

/-- Made redder all by one factor, a list of grains is still the same list: no two become one. -/
theorem one_factor_keeps_the_list (f : Nat) (hf : 0 < f) :
    ∀ a b : List Nat, a.map (· * f) = b.map (· * f) → a = b
  | [], [], _ => rfl
  | [], _ :: _, h => by simp at h
  | _ :: _, [], h => by simp at h
  | x :: a, y :: b, h => by
    simp only [List.map_cons, List.cons.injEq] at h
    rw [Nat.eq_of_mul_eq_mul_right hf h.1, one_factor_keeps_the_list f hf a b h.2]

end LightMatter1009
