/- second reading of LEADS-1039: what is logic or whole numbers in it.  Core Lean, no axiom beyond Lean's own. -/

/-- the page's law and mine are one: D + 6 - N with one more for each way still open (D - 4 - N of them) is 2(D - N) + 2 -/
theorem one_law (D N : Int) : (D + 6 - N) + (D - 4 - N) = 2 * (D - N) + 2 := by omega

/-- the first fall, close up: k walls of one push `a` and our plane of a smaller push `l` give eight unlike numbers, whatever a and l -/
theorem eight_falls (a l k k' p p' : Nat) (hl : 0 < l) (ha : l < a) (hk : k < 4) (hk' : k' < 4) (hp : p < 2) (hp' : p' < 2)
    (h : k * a + p * l = k' * a + p' * l) : k = k' ∧ p = p' := by
  have e : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
  have e' : k' = 0 ∨ k' = 1 ∨ k' = 2 ∨ k' = 3 := by omega
  have f : p = 0 ∨ p = 1 := by omega
  have f' : p' = 0 ∨ p' = 1 := by omega
  rcases e with rfl | rfl | rfl | rfl <;> rcases e' with rfl | rfl | rfl | rfl <;> rcases f with rfl | rfl <;>
    rcases f' with rfl | rfl <;> simp at h ⊢ <;> omega

/-- walls that push unlike: the same fall for two walls as for one other.  The number of walls can't be read from it -/
theorem unlike_cant_tell : ∃ a b c : Nat, a ≠ b ∧ b ≠ c ∧ a ≠ c ∧ a + b = c := ⟨1, 2, 3, by decide⟩

/-- what one sees past a wall, as the count runs from short waves to long -/
inductive Seen | climbsAgain | no  deriving DecidableEq

/-- `far`: farther past a wall than (l/a)^0.7.  Off our plane the count climbs again only if the place isn't so far -/
def seen (onPlane far : Bool) : Seen := if onPlane || far then .no else .climbsAgain

/-- so "on our plane if it never climbs again" is right near the walls and wrong far past them -/
theorem sign_right_near (p : Bool) : (seen p false = .no) ↔ p = true := by cases p <;> decide
theorem sign_wrong_far : seen false true = .no ∧ false ≠ true := by decide

/-- STOCK as a count of cores and electrons doesn't hold FED: two places, one count, one feeds and one doesn't -/
structure Place where
  grains : Nat
  free : Nat
def stock (need : Nat) (w : Place) : Prop := need ≤ w.grains
def fed (loss : Nat) (w : Place) : Prop := loss ≤ w.free
theorem count_isnt_fed : ∃ u v : Place, u.grains = v.grains ∧ stock 36 u ∧ stock 36 v ∧ fed 1 u ∧ ¬ fed 1 v :=
  ⟨⟨36, 1⟩, ⟨36, 0⟩, rfl, Nat.le_refl _, Nat.le_refl _, Nat.le_refl _, by unfold fed; decide⟩

/-- a thing with two reserves, or asked for two steps, has no one number: reserve over step differs -/
theorem not_one_number : ∃ r r' s s' : Nat, r / s ≠ r' / s ∧ r / s ≠ r / s' := ⟨200, 5200000, 1, 86400, by decide⟩

/-- light's weight with its touch on the bend, and without: -4 and 2 in four ways; the known kinds' sum goes from 1 to 73 -/
theorem touch_turns_the_sum : (4 : Int) + 45 + 12 * (4 - 8) = 1 ∧ (4 : Int) + 45 + 12 * (4 - 2) = 73 := by decide

#print axioms eight_falls
#print axioms count_isnt_fed
#print axioms sign_right_near
