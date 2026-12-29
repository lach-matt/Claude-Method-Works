/-! Second reader's cores on QUANTUM-976. Lean 4, no library, no gaps.
    K: the weight's motion; U1, U2: pull energy if the thing is found at place 1 or 2; P: a purse. -/

/-- Any purse that is one sure amount, however large and however it changes, drops out: while both finds are possible and
    both sums are among the two of the start, the difference is the old one, the old one turned round, or nought. -/
theorem plain_purse_no_help (K P U1 U2 E1 E2 : Int)
    (one : K + U1 + P = E1 ∨ K + U1 + P = E2) (two : K + U2 + P = E1 ∨ K + U2 + P = E2) :
    U1 - U2 = E1 - E2 ∨ U1 - U2 = E2 - E1 ∨ U1 - U2 = 0 := by omega

/-- Against "nothing can have moved": pulls (1, 1) and (1, -1), energies -(s + b) and -(s - b). A weight on b = b0 that
    goes any way s along the common part, gaining s, keeps both sums of the start. -/
theorem common_part_is_free (s b0 : Int) : s + -(s + b0) = -b0 ∧ s + -(s - b0) = b0 := by omega

theorem so_it_can_move : ∃ s b0 : Int, s ≠ 0 ∧ s + -(s + b0) = -(0 + b0) ∧ s + -(s - b0) = -(0 - b0) :=
  ⟨1, 5, by omega⟩

/-- Pushed by the mean of two pulls a and b (twice it: a + b), the weight changes the difference at a rate
    |a|² - |b|²: at once, but where both places pull equally hard. -/
theorem mean_push_moves_it (a1 a2 b1 b2 : Int) :
    (a1 - b1) * (a1 + b1) + (a2 - b2) * (a2 + b2) = (a1 * a1 + a2 * a2) - (b1 * b1 + b2 * b2) := by
  have h : ∀ x y : Int, (x - y) * (x + y) = x * x - y * y := by
    intro x y
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
  rw [h, h]; omega

/-- A purse that is itself quantum may give what hangs on the place: then the weight may go anywhere. -/
theorem quantum_purse_pays (K U1 U2 E1 E2 : Int) : ∃ p1 p2 : Int, K + U1 + p1 = E1 ∧ K + U2 + p2 = E2 :=
  ⟨E1 - K - U1, E2 - K - U2, by omega⟩

/-- "The whole runs back" by itself lets a plain q follow the mean m of a wave: each state has one before and one
after. -/
def follow (x : Int × Int) : Int × Int := (x.1, x.2 + x.1)
def unfollow (x : Int × Int) : Int × Int := (x.1, x.2 - x.1)
theorem mean_follower_runs_back (x : Int × Int) :
    unfollow (follow x) = x ∧ follow (unfollow x) = x ∧ (x.1 ≠ 0 → (follow x).2 ≠ x.2) := by
  obtain ⟨m, q⟩ := x
  refine ⟨?_, ?_, ?_⟩
  · simp [follow, unfollow]
  · simp [follow, unfollow]
  · simp only [follow]; omega

/-- "No outcome drops out" by itself lets fringes go: a step that keeps each outcome's chance (p1, p2) and loses the
fringe
    f takes two different states to one, so it can't run back. -/
def fade (x : Int × Int × Int) : Int × Int × Int := (x.1, x.2.1, 0)
theorem all_outcomes_kept (x : Int × Int × Int) : (fade x).1 = x.1 ∧ (fade x).2.1 = x.2.1 := ⟨rfl, rfl⟩
theorem yet_no_way_back : ¬ ∃ back : Int × Int × Int → Int × Int × Int, ∀ x, back (fade x) = x := by
  intro ⟨back, h⟩
  have a := h (1, 1, 0)
  have b := h (1, 1, 1)
  have e : fade (1, 1, 0) = fade (1, 1, 1) := rfl
  rw [e, b] at a
  exact absurd a (by decide)

/-- The turn asks for a kept amount and two places only, falling and rising. No word on quanta is in it. -/
theorem turn_without_quanta (fall rise fall' rise' : Int) (kept : fall + rise = fall' + rise') (gone : fall' = 0)
    (start : rise = 0) : rise' = fall := by omega
