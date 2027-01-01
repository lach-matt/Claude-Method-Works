/- Realized1042: what is only in the corridor, and only while it exists (item 1042, question four). Lean 4, core only.
   N: the README's bits. tn, tu: the bits that n's sky, ours, tells by itself; tnh, tuh: the same with the hole added. All is counted in
   half bits, so nothing is cut in two. Taken as a hypothesis and not proved here: the lemma of the piece (strong subadditivity;
   realized_1042.py, r01), as `low` and `top`. Not in Lean, and told so: every course in time, and the hole's field in `always_cut`. -/
namespace Realized1042

/-- n's part; ours; and what only the hole adds, to n's telling and to ours. -/
def atN (N tn tuh : Int) : Int := N + tn - tuh
def here (N tu tnh : Int) : Int := N + tu - tnh
def corridor (tn tu tnh tuh : Int) : Int := (tnh - tn) + (tuh - tu)

/-- The three make one README: a way of counting, and no law yet. -/
theorem three_make_one (N tn tu tnh tuh : Int) : atN N tn tuh + here N tu tnh + corridor tn tu tnh tuh = 2 * N := by
  unfold atN here corridor; omega

/-- ONLY WHILE. The corridor's part is never more than the hole's room; so it is nought before there is a hole and once it is gone. -/
theorem only_while (tn tu tnh tuh room : Int) (low : 0 ≤ corridor tn tu tnh tuh) (top : corridor tn tu tnh tuh ≤ 2 * room)
    (gone : room = 0) : corridor tn tu tnh tuh = 0 := by omega

/-- Then all of it is n's or ours; which, the law doesn't say. -/
theorem then_here_or_there (N tn tu tnh tuh room : Int) (low : 0 ≤ corridor tn tu tnh tuh)
    (top : corridor tn tu tnh tuh ≤ 2 * room) (gone : room = 0) : atN N tn tuh + here N tu tnh = 2 * N := by
  unfold atN here corridor at *; omega

theorem either_way : (atN 1 1 0 = 2 ∧ here 1 0 1 = 0) ∧ (atN 1 0 1 = 0 ∧ here 1 1 0 = 2) := by decide

/-- AT BOTH AT ONCE. When all of the README is in the corridor, n and we each tell nothing alone, and either one with the hole tells all. -/
theorem at_both_at_once (N tn tu tnh tuh : Int) (a : 0 ≤ tn) (b : 0 ≤ tu) (c : tnh ≤ N) (d : tuh ≤ N)
    (full : corridor tn tu tnh tuh = 2 * N) : tn = 0 ∧ tu = 0 ∧ tnh = N ∧ tuh = N := by unfold corridor at *; omega

/-- It needn't last as long as the corridor: a hole with room left, and nothing of the README in it alone. -/
theorem corridor_may_outlast : ∃ N tn tu tnh tuh room : Int, 0 < room ∧ corridor tn tu tnh tuh = 0 ∧ atN N tn tuh = 2 * N ∧ 0 < N :=
  ⟨3, 3, 0, 3, 0, 1, by decide⟩

/-- «All but sure», brought to the end: n's part is the whole README just when n tells all of it and the rest nothing. -/
theorem sure_is (N tn tuh : Int) (a : tn ≤ N) (b : 0 ≤ tuh) : atN N tn tuh = 2 * N ↔ tn = N ∧ tuh = 0 := by
  unfold atN; omega

/-- So the old debt holds PAIRS' formal line, «n tells it». -/
theorem sure_gives_pairs (N tn tuh : Int) (a : tn ≤ N) (b : 0 ≤ tuh) (h : atN N tn tuh = 2 * N) : tn = N := ((sure_is N tn tuh a b).1 h).1

/-- And it asks more than the theorem needs: where a copy is left here n can tell all, and its part is a half. -/
theorem sure_asks_more : ∃ N tn tuh : Int, 0 < N ∧ tn = N ∧ atN N tn tuh = N := ⟨1, 1, 1, by decide⟩

/-- A half says nothing by itself: n may tell all, or nothing. -/
theorem half_says_nothing : atN 1 1 1 = 1 ∧ atN 1 0 0 = 1 := by decide

/-- 740. If nothing of it is ours, the corridor's part is over just when n's is the whole README; and then n tells it, by itself. -/
theorem over_when_n_has_it (N tn tu tnh tuh : Int) (a : tn ≤ N) (b : 0 ≤ tuh) (none_here : here N tu tnh = 0) :
    (corridor tn tu tnh tuh = 0 ↔ atN N tn tuh = 2 * N) ∧ (corridor tn tu tnh tuh = 0 → tn = N) := by
  unfold atN here corridor at *; omega

/-- n's part changes only as something passes, and by no more than that: `x` a piece of q bits that goes from the rest (told `r` without it,
    `rx` with it) to n. -/
theorem comes_only_by_passing (N t tx r rx q : Int) (low : 0 ≤ (tx - t) + (rx - r)) (top : (tx - t) + (rx - r) ≤ 2 * q) :
    atN N t rx ≤ atN N tx r ∧ atN N tx r ≤ atN N t rx + 2 * q := by unfold atN; omega

theorem then_it_stays (N t tx r rx : Int) (low : 0 ≤ (tx - t) + (rx - r)) (top : (tx - t) + (rx - r) ≤ 2 * 0) :
    atN N tx r = atN N t rx := by unfold atN; omega

/-- A README that goes as one. What may be found at n: nothing (`none`), if the chance that it is here isn't nought; the README, if the chance
    that it is at n isn't nought. -/
def found (isHere isThere : Prop) (s : Nat) : Option Nat → Prop
  | none => isHere
  | some r => isThere ∧ r = s

def NothingInCommon (A B : Option Nat → Prop) : Prop := ∀ o, ¬ (A o ∧ B o)

/-- Two debts are one: for such a README, if it is here or there at all (Q2), PAIRS' line, at(s) and at(s') have nothing in common,
    holds just when nothing is left of «here», and then it is there. -/
theorem all_but_sure_is_pairs (isHere isThere : Prop) (somewhere : isHere ∨ isThere) :
    (∀ s s', s ≠ s' → NothingInCommon (found isHere isThere s) (found isHere isThere s')) ↔ (¬ isHere ∧ isThere) := by
  constructor
  · intro h
    have no : ¬ isHere := fun x => h 0 1 (by decide) none ⟨x, x⟩
    exact ⟨no, somewhere.resolve_left no⟩
  · intro h s s' ne o; cases o with
    | none => intro x; exact h.1 x.1
    | some r => intro x; exact ne (x.1.2.symm.trans x.2.2)

/-- Two whole planes cut each other, whatever stands between them at one spot: gap D + A/x - x*x/l is below nought for some x. -/
theorem always_cut (D A l : Nat) : ∃ x, 0 < x ∧ (D * x + A) * l < x * x * x := by
  refine ⟨D * l + A * l + 1, Nat.succ_pos _, ?_⟩
  generalize hx : D * l + A * l + 1 = x
  have one : 1 ≤ x := by omega
  have e : (D * x + A) * l = D * l * x + A * l := by rw [Nat.add_mul, Nat.mul_right_comm]
  have a : A * l ≤ A * l * x := Nat.le_mul_of_pos_right _ one
  have s : x * x = D * l * x + A * l * x + x := by
    conv => lhs; lhs; rw [← hx]
    rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
  have c : x * x ≤ x * x * x := Nat.le_mul_of_pos_right _ one
  omega

end Realized1042
