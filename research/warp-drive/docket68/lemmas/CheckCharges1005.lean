/- CHECK-CHARGES-1005, with item 1008: counts of lines when no pole is anywhere (Lean core only).
   A sky keeps the count through every closed skin that was there before the birth. A way through takes n lines out of one
   sky and puts n into the other. Whole numbers; what the words say of physics is a premise, only the counting is proved. -/

/-- both mouths in one sky, from one spot: the skin round both was there, with nought in it -/
theorem both_in_one_sky (a b : Int) (round_both : a + b = 0) : b = -a := by omega
/-- and any count does -/
theorem both_in_one_sky_any (n : Int) : ∃ a b : Int, a = n ∧ a + b = 0 := ⟨n, -n, rfl, by omega⟩
/-- a mouth that opens by itself had a skin of its own all along, however far its partner lies -/
theorem far_mouths_have_none (a b : Int) (own_a : a = 0) (_own_b : b = 0) (way : b = -a) : a = 0 ∧ b = 0 := by omega
/-- one face in each of two skies, or one hole that both planes run into -/
theorem one_face_each (ours theirs : Int) (round_ours : ours = 0) (_way : theirs = -ours) : ours = 0 ∧ theirs = 0 := by omega
/-- two ways that make a ring: one count is free, and each sky has nought -/
theorem ring_of_two (a b : Int) (ours : a + b = 0) : b = -a ∧ (-a) + (-b) = 0 := by omega
theorem ring_of_two_any (n : Int) : ∃ a b : Int, a = n ∧ a + b = 0 ∧ (-a) + (-b) = 0 := ⟨n, -n, rfl, by omega, by omega⟩

/-- a ring over any number of skies: what comes in by one way goes out by the next, so all ways bear the same -/
theorem ring_all_alike (f : Nat → Int) (sky : ∀ i, f (i + 1) = f i) : ∀ i, f i = f 0 := by
  intro i
  induction i with
  | zero => rfl
  | succ k h => rw [sky k, h]

/-- skies that hang on the rest by one way alone: the ways among them cancel, so that one way bears none -/
theorem one_way_bears_none (inner : List Int) (n : Int)
    (all : inner.sum + (inner.map (fun x => -x)).sum + n = 0) : n = 0 := by
  have h : ∀ l : List Int, l.sum + (l.map (fun x => -x)).sum = 0 := by
    intro l
    induction l with
    | nil => rfl
    | cons a t ih => simp only [List.map_cons, List.sum_cons]; omega
  have := h inner; omega

/-- two skies that were one: what runs over at the places that are left adds up to nought; one place has none -/
theorem one_place_left (l : List Int) (sky : l.sum = 0) (one : l.length = 1) : l = [0] := by
  match l, one with
  | [a], _ => simp at sky; rw [sky]
theorem two_places_left (n : Int) : ∃ l : List Int, l.length = 2 ∧ l.sum = 0 ∧ n ∈ l := ⟨[n, -n], rfl, by simp; omega, by simp⟩
/-- a place that bears n can close only if n poles are left on each side -/
theorem closing_leaves_poles (n left : Int) (kept : left = n) (bears : n ≠ 0) : left ≠ 0 := by omega

/-- a pole that falls in and stays loads the sky it came from, and no other -/
theorem stays_in (ours theirs pole : Int) (h1 : ours = pole) (h2 : theirs = 0) : ours + theirs = pole := by omega
/-- one that goes all the way through loads both, and nothing is left inside -/
theorem goes_through (ours theirs pole : Int) (h1 : ours = pole) (h2 : theirs = -pole) : ours + theirs = 0 := by omega
#print axioms one_way_bears_none
#print axioms one_place_left
