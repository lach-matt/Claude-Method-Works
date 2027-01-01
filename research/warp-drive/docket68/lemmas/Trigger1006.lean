/- Item 1006: does the README's arrival start the build? Lean 4, core only.
   A README is a name of any sort I; what n has, the light, the matter's answer and the body are states of any sort. -/
namespace Trigger1006

/-- One light on one matter: if W chances are shared out and each of the bodies in the list gets q at the least,
    there are no more than W/q of them. -/
theorem chances_add_up (q : Nat) : ∀ (ps : List Nat) (W : Nat), ps.sum ≤ W → (∀ p ∈ ps, q ≤ p) → ps.length * q ≤ W
  | [], W, _, _ => by simp
  | p :: ps, W, h, hq => by
    have h1 : q ≤ p := hq p (by simp)
    have h2 := chances_add_up q ps (W - p) (by simp at h; omega) (fun x hx => hq x (by simp [hx]))
    simp at h
    have : (ps.length + 1) * q = ps.length * q + q := Nat.succ_mul _ _
    simp only [List.length_cons]; omega

/-- If each README gives its own body, no two READMEs come as the same light. -/
theorem light_must_tell {I L B : Type} (light : I → L) (build : L → B)
    (own : ∀ i j, build (light i) = build (light j) → i = j) : ∀ i j, light i = light j → i = j :=
  fun i j h => own i j (by rw [h])

/-- ... and the matter at n answers no two of them alike. -/
theorem matter_must_answer {I L A B : Type} (light : I → L) (answer : L → A) (join : A → B)
    (own : ∀ i j, join (answer (light i)) = join (answer (light j)) → i = j) :
    ∀ i j, answer (light i) = answer (light j) → i = j :=
  fun i j h => own i j (by rw [h])

/-- What is the same for every README can't name the right one of two: so before the arrival, and after all of it has
    gone by, nothing at n can tell which body. -/
theorem nothing_tells {I S : Type} (at_n : I → S) (same : ∀ i j, at_n i = at_n j) (guess : S → I)
    (right : ∀ i, guess (at_n i) = i) : ∀ i j : I, i = j :=
  fun i j => by rw [← right i, ← right j, same i j]

/-- A law that can be run backward has for every body a light and a matter that become it, with no builder named. -/
theorem a_start_for_every_body {L M B : Type} (law : L × M → L × B) (back : L × B → L × M)
    (h : ∀ z, law (back z) = z) (out : L) (b : B) : ∃ l m, (law (l, m)).2 = b :=
  ⟨(back (out, b)).1, (back (out, b)).2, by
    show (law (back (out, b))).2 = b
    rw [h]⟩

/-- A law that loses nothing: one light makes one body of two unlike heaps only if unlike light goes out. -/
theorem old_disorder_goes_out {L M B : Type} (law : L × M → L × B) (inj : ∀ x y, law x = law y → x = y)
    (l : L) (m m' : M) (ne : m ≠ m') (sameBody : (law (l, m)).2 = (law (l, m')).2) :
    (law (l, m)).1 ≠ (law (l, m')).1 := by
  intro h
  have e : law (l, m) = law (l, m') := Prod.ext h sameBody
  have := inj _ _ e
  simp at this; exact ne this

/-- So heaps that one light makes into one body are no more than the ways out. -/
theorem no_more_heaps_than_ways_out : ∀ (a b : Nat) (f : Nat → Nat), (∀ i, i < a → f i < b) →
    (∀ i j, i < a → j < a → f i = f j → i = j) → a ≤ b
  | 0, b, _, _, _ => Nat.zero_le b
  | a + 1, b, f, lt, inj => by
    have hb : f a < b := lt a (Nat.lt_succ_self a)
    have h := no_more_heaps_than_ways_out a (b - 1) (fun i => if f i < f a then f i else f i - 1)
      (by
        intro i hi; have h1 := lt i (by omega)
        have h2 : f i ≠ f a := fun e => by have := inj i a (by omega) (by omega) e; omega
        show (if f i < f a then f i else f i - 1) < b - 1
        split <;> omega)
      (by
        intro i j hi hj e
        have h2 : f i ≠ f a := fun e => by have := inj i a (by omega) (by omega) e; omega
        have h3 : f j ≠ f a := fun e => by have := inj j a (by omega) (by omega) e; omega
        apply inj i j (by omega) (by omega)
        replace e : (if f i < f a then f i else f i - 1) = (if f j < f a then f j else f j - 1) := e
        split at e <;> split at e <;> omega)
    omega

/-- The matter that answers needs no order of its own: a blank one, one state only, can take every README. -/
theorem blank_will_do {I : Type} : ∃ answer : I → Unit → I, ∀ i j, answer i () = answer j () → i = j :=
  ⟨fun i _ => i, fun _ _ h => h⟩

/-- Needed and not enough: a world in which nothing is built without the arrival, nothing by the arrival alone, and the
    body where a taker is. -/
theorem needed_not_enough : ∃ stands : Bool → Bool → Bool,
    (∀ taker, stands false taker = false) ∧ stands true false = false ∧ stands true true = true :=
  ⟨fun arrival taker => arrival && taker, by decide⟩

end Trigger1006
