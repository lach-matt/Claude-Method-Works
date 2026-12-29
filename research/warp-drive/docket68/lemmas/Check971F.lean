/- Item 971, second reader of F. Lean 4 core only.
  1 creep_has_no_top  : a steady small push that nothing damps passes every mark
  2 damped_stays      : the same push on a swing that halves each step stays under twice the push, for ever
  3 lines_pull_along  : if more field costs more, lines pull along at least as hard as across
  4 hill_stays        : a correction that is nowhere higher than the hill leaves every shake's energy at nought or above
  5 last_size         : a face that never shrinks and a weight that never grows hold the last size between two marks
  6 bend_cancels      : the two powers in the law of the inside cancel, in any number of round directions -/
namespace Check971F

theorem creep_has_no_top (e : Nat) (push : e > 0) (mark : Nat) : ∃ n, n * e > mark :=
  ⟨mark + 1, Nat.lt_of_lt_of_le (Nat.lt_succ_self mark) (Nat.le_mul_of_pos_right _ push)⟩

theorem damped_stays (e : Nat) (x : Nat → Nat) (start : x 0 ≤ 2 * e) (step : ∀ n, 2 * x (n + 1) ≤ x n + 2 * e) :
    ∀ n, x n ≤ 2 * e := by
  intro n
  induction n with
  | zero => exact start
  | succ k ih => have := step k; omega

/-- along = cost; across = cost − field × rise of the cost with the field -/
theorem lines_pull_along (cost field rise : Int) (f : 0 ≤ field) (more_costs_more : 0 ≤ rise) :
    cost - field * rise ≤ cost := by
  have := Int.mul_nonneg f more_costs_more; omega

theorem hill_stays (motion hill change size : Int) (m : 0 ≤ motion) (s : 0 ≤ size) (small : -change ≤ hill) :
    0 ≤ motion + (hill + change) * size := by
  have h : 0 ≤ hill + change := by omega
  have := Int.mul_nonneg h s; omega

theorem last_size (first last whole : Nat) (face : first * first ≤ last * last) (weight : last ≤ whole) :
    first ≤ last ∧ last ≤ whole :=
  ⟨Nat.mul_self_le_mul_self_iff.mp face, weight⟩

/-- powers of the size, doubled: (n − 3) − 2(n − 1) and (n − 1) − 2n are one and the same -/
theorem bend_cancels (n : Int) : (n - 3) - 2 * (n - 1) = (n - 1) - 2 * n := by omega

end Check971F
