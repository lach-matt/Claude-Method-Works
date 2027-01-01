/- CheckGivens1044: second reader of GIVENS-1044. Lean 4, core only. Bits are whole numbers.
   Not in Lean, and told so on the page: every measured number, and that a real hole stirs what it holds. -/
namespace CheckGivens1044

/-- 1. A hole that keeps its size, `first` pairs from its start, `late` halves sent in, and the README on carriers of its own beside
    them: one bit glows out for each that comes in. Then `late` drops out. -/
theorem beside (N late first room : Nat) : (N + (N + late) ≤ room + first + late) ↔ (2 * N ≤ room + first) := by omega

/-- 2. The README borne by the halves themselves: what comes in is `late`, and so is the glow. Then a hole with no pair of its own and
    room for just N does it. -/
theorem borne (N late first room : Nat) : (N + late ≤ room + first + late) ↔ (N ≤ room + first) := by omega

/-- So at the README's own size a hole that begins without a pair fails one way and does it the other way. -/
theorem same_hole_two_ways (N : Nat) (h : 0 < N) : ¬ (N + (N + N) ≤ N + 0 + N) ∧ N + N ≤ N + 0 + N := by omega

/-- 3. A hole whose room goes from R0 to Rf, README beside the halves; `heat`: what goes in and doesn't glow out makes room. -/
theorem least_room_beside (N late P0 R0 Rf glow : Nat) (ledger : N + glow ≤ late + P0 + Rf) (heat : late + N + R0 ≤ Rf + glow) :
    2 * N + R0 ≤ 2 * Rf + P0 := by omega

/-- 4. The statement without pairs. The hole tells the README (`tells`), and what it holds can be had from what is at n (`only`, LANDS).
    Then n tells it. With PAIRS the last line is the premise itself; here it follows from two claims. -/
theorem lands {A B : Type} (held : Nat → A) (at_n : Nat → B) (tells : ∀ s s', held s = held s' → s = s')
    (only : ∃ back : B → A, ∀ s, back (at_n s) = held s) : ∀ s s', at_n s = at_n s' → s = s' := by
  intro s s' e
  obtain ⟨back, h⟩ := only
  exact tells s s' (by rw [← h s, ← h s', e])

/-- 5. One constant gives like bends, or bends that undo each other: then our plane would have no push. So ONE needs a push. -/
theorem one_constant (k1 k2 L : Int) (h1 : k1 * k1 = L) (h2 : k2 * k2 = L) : k1 = k2 ∨ k1 + k2 = 0 := by
  have e : (k1 - k2) * (k1 + k2) = 0 := by
    have : (k1 - k2) * (k1 + k2) = k1 * k1 - k2 * k2 := by rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm k2 k1]; omega
    rw [this, h1, h2]; omega
  cases Int.mul_eq_zero.mp e with
  | inl h => exact Or.inl (by omega)
  | inr h => exact Or.inr h

theorem and_a_push (k1 k2 L : Int) (h1 : k1 * k1 = L) (h2 : k2 * k2 = L) (push : 0 < k1 + k2) : k1 = k2 := by
  cases one_constant k1 k2 L h1 h2 with
  | inl h => exact h
  | inr h => omega

end CheckGivens1044
