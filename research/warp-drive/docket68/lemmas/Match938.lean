/- Match938.lean -- item 938 C.  Lean 4 core only, no Mathlib.  Turns of the light field in sixths. -/
namespace Match938

/-- what the light field feels, by the sixth of a turn -/
abbrev Height (α : Type) := Int → α

/-- THE MATCH: the walls' exchange (a third of a turn) and a move that swaps the planes with half a turn
    leave only what comes back every sixth, whatever the law, the gap, the order -/
theorem match_by_law {α : Type} (V : Height α) (walls : ∀ n, V (n + 2) = V n) (swap : ∀ n, V (n + 3) = V n) :
    ∀ n, V (n + 1) = V n := by
  intro n
  have a := swap (n - 2)
  have b := walls (n - 2)
  have e1 : n - 2 + 3 = n + 1 := by omega
  have e2 : n - 2 + 2 = n := by omega
  rw [e1] at a; rw [e2] at b
  rw [a, ← b]

/-- why the swap holds: the law reads the same after the move, and the pair is carried into itself -/
theorem swap_from_move {Pair α : Type} (E : Pair → Int → α) (S : Pair → Pair) (k : Int)
    (law : ∀ p n, E (S p) (n + k) = E p n) (p : Pair) (same : S p = p) : ∀ n, E p (n + k) = E p n := by
  intro n; have h := law p n; rw [same] at h; exact h

/-- a move that leaves the light field alone says nothing: a height that comes back every third only is allowed -/
theorem half_turn_is_silent : ∃ V : Height Int, (∀ n, V (n + 2) = V n) ∧ (∀ n, V (n + 0) = V n) ∧ V 1 ≠ V 0 :=
  ⟨fun n => n % 2, by intro n; show (n + 2) % 2 = n % 2; omega, by intro n; simp, by decide⟩

/-- the part that changes sign with half a turn is then nought -/
theorem odd_part_nought (V : Height Int) (swap : ∀ n, V (n + 3) = V n) (odd : ∀ n, V (n + 3) = -V n) : ∀ n, V n = 0 := by
  intro n; have a := swap n; have b := odd n; omega

/-- a strip that is its own mirror image isn't bent in its middle -/
theorem middle_unbent (bend : Int) (mirror : bend = -bend) : bend = 0 := by omega

/-- two together: at rest pull = need + push; stiffness = M push - m pull -/
theorem two_together (M m push need pull : Int) (rest : pull = need + push) :
    M * push - m * pull = (M - m) * push - m * need := by
  rw [rest, Int.sub_mul, Int.mul_add]; omega

/-- a pull alone is never steady -/
theorem pull_alone (m need : Int) (hm : 0 ≤ m) (hn : 0 ≤ need) : 0 * 0 - m * (need + 0) ≤ 0 := by
  have := Int.mul_nonneg hm hn; rw [Int.add_zero]; omega

/-- a push alone never rests -/
theorem push_alone (need push : Int) (hn : 0 < need) (hp : 0 ≤ push) : (0 : Int) ≠ need + push := by omega

/-- 729's cells: a strip of number n stands (N^2 - n^2) over the bulk; never over N^2, the need itself -/
theorem cell_stops (N n : Int) : N * N - n * n ≤ N * N := by
  have h : 0 ≤ n * n := by
    cases Int.le_total 0 n with
    | inl p => exact Int.mul_nonneg p p
    | inr p => have := Int.mul_nonneg (Int.neg_nonneg.mpr p) (Int.neg_nonneg.mpr p); rwa [Int.neg_mul_neg] at this
  omega

/-- our plane is made without a charge: then the strip keeps our number, up to its sign, and isn't nought -/
theorem neutral_not_nought (N strip : Int) (hN : 0 < N) (neutral : strip = N) : strip ≠ 0 := by omega

end Match938
