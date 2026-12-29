/-  OwnMotion952.lean -- item 952: how much gravity itself moves, one amount for a whole universe.  Lean 4 core only.
    d ways of room; K how fast it grows in all, KK the square of all its changes, A2 the square of what is left when
    plain growth is taken off: d KK = K K + d A2.  The other theorems tell the examples of the page. -/
namespace OwnMotion952

/-- The law of one moment in any number of ways: growth and the room's bend are paid by weight and by the rest's
    square. -/
theorem books (d K KK A2 bend weight : Int) (split : d * KK = K * K + d * A2)
    (law : bend + K * K - KK = weight) : (d - 1) * (K * K) + d * bend = d * weight + d * A2 := by grind

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h

/-- The amount is nought only when nothing moves. -/
theorem amount_nought (a b : Int) (h : a * a + b * b = 0) : a = 0 ∧ b = 0 := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  have e : a * a = 0 := by omega
  have f : b * b = 0 := by omega
  constructor
  · rcases Int.mul_eq_zero.mp e with q | q <;> exact q
  · rcases Int.mul_eq_zero.mp f with q | q <;> exact q

/-- Two unlike skies can have one amount: it tells the whole, and not each wave. -/
theorem not_wave_by_wave : ∃ a b c d : Int, a * a + b * b = c * c + d * d ∧ ¬ (a = c ∧ b = d) ∧ ¬ (a = d ∧ b = c) :=
  ⟨7, 1, 5, 5, by decide, by decide, by decide⟩

/-- The outside swings (u) while our room grows (h): the square of all, less the total's, is 12 u u less 6 h h ... -/
theorem swing (h u : Int) :
    3 * ((h - 2 * u) * (h - 2 * u)) + 4 * (u * u) - (3 * h - 2 * u) * (3 * h - 2 * u)
      = 12 * (u * u) - 6 * (h * h) := by grind

/-- ... and the amount itself, for an even swing, (12/7) (h - 3 u)(h - 3 u). -/
theorem swing_own (h u : Int) :
    7 * (3 * ((h - 2 * u) * (h - 2 * u)) + 4 * (u * u)) - (3 * h - 2 * u) * (3 * h - 2 * u)
      = 12 * ((h - 3 * u) * (h - 3 * u)) := by grind

/-- For a wave of the outside's size that runs along us it is 12 u u: two of our ways, four outside; no total growth. -/
theorem swing_wave (u : Int) : 2 * (-2 * u) + 4 * u = 0 ∧ 2 * ((-2 * u) * (-2 * u)) + 4 * (u * u) = 12 * (u * u) := by
  constructor <;> grind

/-- A hole told by another crowd: -2, 1, 1 (times c/r^3): no growth, and six squares of motion. -/
theorem hole_told_otherwise : (-2 : Int) + 1 + 1 = 0 ∧ (-2 : Int) * -2 + 1 * 1 + 1 * 1 = 6 := by decide

/-- At each place the motion has 20 numbers in seven ways and 2 in three; with the heights the 40 of OWED-908. -/
theorem counts : 7 * 8 / 2 - 1 - 7 = 20 ∧ 3 * 4 / 2 - 1 - 3 = 2 ∧ 20 + 20 = 40 := by decide

/- broken copies: each has to be refused
--BAD theorem b1 (d K KK A2 bend weight : Int) (split : d * KK = K * K + d * A2)
    (law : bend + K * K - KK = weight) : (d - 1) * (K * K) + d * bend = d * weight - d * A2 := by grind
--END
--BAD theorem b2 (a b : Int) (h : a * a - b * b = 0) : a = 0 ∧ b = 0 := by
  have ha := sq_nonneg a
  have hb := sq_nonneg b
  have e : a * a = 0 := by omega
  have f : b * b = 0 := by omega
  constructor
  · rcases Int.mul_eq_zero.mp e with q | q <;> exact q
  · rcases Int.mul_eq_zero.mp f with q | q <;> exact q
--END
--BAD theorem b3 (h u : Int) :
    7 * (3 * ((h - 2 * u) * (h - 2 * u)) + 4 * (u * u)) - (3 * h - 2 * u) * (3 * h - 2 * u) = 84 * (u * u) := by grind
--END
--BAD theorem b4 (u : Int) : 2 * (-2 * u) + 4 * u = 0 ∧ 2 * ((-2 * u) * (-2 * u)) + 4 * (u * u) = 6 * (u * u) := by
  constructor <;> grind
--END
--BAD theorem b5 : 7 * 8 / 2 - 1 - 7 = 36 := by decide
--END
-/

end OwnMotion952
