/-! CheckHolder938.lean -- second reader G of HOLDER-938 (item 938): what the order of the rest place really says.
Lean 4 core.
Pull and push in needs times a common unit N (one need).  a: the gap less one thickness, in thicknesses. -/

/-- at rest without a second wave the push is one need under the pull, so the page's premise "the push is not under
the pull" never holds -/
theorem premise_fails (pull push N : Int) (hN : 0 < N) (rest : pull - push = N) : ¬ pull ≤ push := by omega

/-- with a second wave of height d (d ≥ one need) it does hold: there the page's `steady` is right -/
theorem premise_holds (pull push d N : Int) (hd : N ≤ d) (rest : pull + d - push = N) : pull ≤ push := by omega

/-- the right order without a second wave: over ten thicknesses, a pull over two needs is enough (push/t beats 5
pull/a) -/
theorem steady_right (a pull push N : Int) (hN : 0 < N) (ha : 10 ≤ a) (hp : 2 * N < pull) (rest : pull - push = N) :
    5 * pull < a * push := by
  have h1 : 0 ≤ push := by omega
  have h2 : 10 * push ≤ a * push := Int.mul_le_mul_of_nonneg_right ha h1
  omega

/-- and near the threshold the order can turn round: pull 11, need 10, a = 26 is a hilltop -/
theorem near_threshold : ∃ a pull push N : Int, 0 < N ∧ 10 ≤ a ∧ pull - push = N ∧ a * push < 5 * pull :=
  ⟨26, 11, 1, 10, by decide⟩

/-- where the gap rests and whether our sky is flat are two things: a like share c more on the two pushes moves the
height, not the
place (steps of the height from gap to gap stay) -/
theorem place_and_sky (U : Int → Int) (c D E : Int) : (U D + c) - (U E + c) = U D - U E := by omega

/-- atoms sorted before our light was made f times more stay as many here as there; only what is sorted afterwards can
differ -/
theorem sorted_before (ours theirs new : Nat) (h : ours = theirs) : (ours + new = theirs) ↔ new = 0 := by omega

/-- up for down with charge and mirror turns a phase about; a law with one fixed phase p keeps the move only if p is
its own opposite -/
theorem phase_must_turn (p : Int) (keep : -p = p) : p = 0 := by omega
theorem phase_that_goes_by_updown (c p : Int) : -((-c) * p) = c * p := by rw [Int.neg_mul]; omega
