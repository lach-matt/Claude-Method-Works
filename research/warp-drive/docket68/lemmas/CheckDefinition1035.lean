/- CheckDefinition1035: what the second reader of DEFINITION-1035 adds (Lean 4, core only).
   A list is a whole number; a course tells, for each time and each list, its odds in shares of one unit.
   `law r s`: what list `s` does where the relations are `r` (warmth is one of them). No number of nature is in it. -/
namespace CheckDefinition1035

def Course := Nat → Nat → Nat
def still (s : Nat) : Course := fun _ x => if x = s then 1 else 0
def goes (s : Nat) : Course := fun t x => if t = 0 then (if x = s then 1 else 0) else (if x = 0 then 1 else 0)

theorem unlike (s : Nat) (h : s ≠ 0) : still s ≠ goes s := by
  intro e
  have h1 := congrFun (congrFun e 1) s
  simp [still, goes, h] at h1

/-- "As it behaved where it was written" is no part of a list: one list, written in two places that let it act unlike,
    has no one behaviour by that rule. -/
theorem home_isnt_in_the_list {R : Type} (law : R → Nat → Course) (r r' : R) (s : Nat) (h : law r s ≠ law r' s) :
    ¬ ∃ asked : Nat → Course, asked s = law r s ∧ asked s = law r' s :=
  fun ⟨_, a, b⟩ => h (a ▸ b)

/-- "As its own counts tell" is: `told` reads the relations off the list, and then the list by itself says what is asked. -/
theorem told_is_in_the_list {R : Type} (law : R → Nat → Course) (told : Nat → R) :
    ∃ asked : Nat → Course, ∀ s r, r = told s → law r s = asked s := ⟨fun s => law (told s) s, fun _ _ h => h ▸ rfl⟩

/-- TAKER with the list alone isn't enough: what stands there has the list to the last bit, and the wrong warmth. -/
theorem warm_is_needed : ∃ (law : Nat → Nat → Course) (told built : Nat → Nat) (s : Nat),
    built s = s ∧ ∀ warmth, warmth ≠ told s → law warmth (built s) ≠ law (told s) s := by
  refine ⟨fun r s => if r = 1 then goes s else still s, fun _ => 1, id, 5, rfl, fun w hw => ?_⟩
  have h : w ≠ 1 := hw
  simpa [h] using unlike 5 (by decide)

/-- With the warmth it is: n brings its own other numbers (RECON), what builds brings list and warmth (TAKER). -/
theorem list_and_warmth {N W : Type} (law : N → W → Nat → Course) (n : N) (near : N → Prop) (warm : Nat → W) (home : N)
    (walls : ∀ u, near u → ∀ w s, law u w s = law home w s) (hn : near n) (s y : Nat) (w : W) (taker : y = s ∧ w = warm s) :
    law n w y = law home (warm s) s := by rw [taker.1, taker.2, walls n hn]

/-- "Within twice" isn't handed on: 1 beside 2, 2 beside 4, but not 1 beside 4. So it makes no families. -/
def Twice (a b : Nat) : Prop := a ≤ 2 * b ∧ b ≤ 2 * a
theorem twice_isnt_handed_on : ∃ a b c, Twice a b ∧ Twice b c ∧ ¬ Twice a c := ⟨1, 2, 4, by unfold Twice; omega, by unfold Twice; omega, by unfold Twice; omega⟩

/-- A yes or no about the whole is. -/
theorem yes_or_no_is {X : Type} (lives : X → Bool) (a b c : X) (h : lives a = lives b) (h' : lives b = lives c) :
    lives a = lives c := h.trans h'

/-- Two ways to lie in one room: one list, unlike futures. So the list's odds are less than the whole potential. -/
theorem one_list_two_futures : ∃ (list next : Nat → Nat), list 0 = list 1 ∧ next 0 ≠ next 1 ∧
    ¬ ∃ f : Nat → Nat, ∀ x, next x = f (list x) :=
  ⟨fun _ => 0, id, rfl, by decide, fun ⟨f, h⟩ => absurd ((h 0).trans (h 1).symm) (by decide)⟩

end CheckDefinition1035
#print axioms CheckDefinition1035.home_isnt_in_the_list
#print axioms CheckDefinition1035.warm_is_needed
#print axioms CheckDefinition1035.list_and_warmth
#print axioms CheckDefinition1035.twice_isnt_handed_on
#print axioms CheckDefinition1035.one_list_two_futures
