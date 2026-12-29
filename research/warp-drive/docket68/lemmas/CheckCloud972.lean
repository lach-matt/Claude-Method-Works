/- CHECK-CLOUD-972 (items 972 to 974, second reader).  Core only, no library. -/
namespace CheckCloud972

/-- Two sheets run straight through each other in any two directions; a and b are half the jumps of F's slope.  If the
    bulk has one energy in all four corners (|slope|^2 alike in each), the sheets are square. -/
theorem one_energy_square (g1 g2 a1 a2 b1 b2 : Int)
    (h1 : (g1+a1+b1)*(g1+a1+b1) + (g2+a2+b2)*(g2+a2+b2) = (g1+a1-b1)*(g1+a1-b1) + (g2+a2-b2)*(g2+a2-b2))
    (h2 : (g1-a1+b1)*(g1-a1+b1) + (g2-a2+b2)*(g2-a2+b2) = (g1-a1-b1)*(g1-a1-b1) + (g2-a2-b2)*(g2-a2-b2)) :
    a1*b1 + a2*b2 = 0 := by grind

/-- and with no slope left over, square sheets do have one energy -/
theorem square_one_energy (a1 a2 b1 b2 : Int) (h : a1*b1 + a2*b2 = 0) :
    (a1+b1)*(a1+b1) + (a2+b2)*(a2+b2) = (a1-b1)*(a1-b1) + (a2-b2)*(a2-b2) := by grind

/-- crooked sheets: the corners differ by 4 times the lean -/
theorem lean_costs (a1 a2 b1 b2 : Int) :
    ((a1+b1)*(a1+b1) + (a2+b2)*(a2+b2)) - ((a1-b1)*(a1-b1) + (a2-b2)*(a2-b2)) = 4*(a1*b1 + a2*b2) := by grind

/-- A half-turn wave whose turn feels its path: a doubled set 2(L+1)^2 is two sets, (L+1)(L+2) and L(L+1). -/
theorem half_turn_sets (L : Nat) : 2*((L+1)*(L+1)) = (L+1)*(L+2) + L*(L+1) := by grind
theorem half_turn_first : (List.range 4).map (fun L => (L+1)*(L+2)) = [2, 6, 12, 20] := by decide

/-- Gravity's sixteen mixed parts have an arrow in the hidden ways: a set of 4(L+1)^2 is four sets. -/
theorem arrow_sets (L : Nat) : 4*((L+1)*(L+1)) = (L+2)*(L+2) + 2*(L*(L+2)) + L*L := by grind

/-- Two like sheets one step to either side, level between: the top is a stretch.  F = |z-1| + |z+1| (whole steps). -/
def F (z : Int) : Nat := (z-1).natAbs + (z+1).natAbs
theorem level_top : F (-1) = 2 ∧ F 0 = 2 ∧ F 1 = 2 := by decide
theorem level_least (z : Int) : 2 ≤ F z := by unfold F; omega

/-- A walker's chain with a cut: if the one link between two halves has no weight, two different waves cost nothing. -/
def cost (k : Int) (x y : Int) : Int := k*((x-y)*(x-y))
theorem cut_two : cost 0 1 0 = 0 ∧ cost 0 0 1 = 0 := by decide
theorem joined_one (k x y : Int) (hk : 0 < k) (h : cost k x y = 0) : x = y := by
  unfold cost at h
  have h2 : (x-y)*(x-y) = 0 := by
    rcases Int.mul_eq_zero.mp h with h | h
    · omega
    · exact h
  rcases Int.mul_eq_zero.mp h2 with h | h <;> omega

/-- Strokes drawn by the sheets' own normals point outward for either hand: (n.z)(n.z) summed is never under nought. -/
theorem strokes_hide_the_hand (y1 y2 : Int) : 0 ≤ y1*y1 + y2*y2 := by
  have h1 : 0 ≤ y1*y1 := by
    rcases Int.le_total 0 y1 with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have h2 : 0 ≤ y2*y2 := by
    rcases Int.le_total 0 y2 with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

end CheckCloud972
/- broken copies -/
--BAD theorem b1 (a1 a2 b1 b2 : Int) : (a1+b1)*(a1+b1) + (a2+b2)*(a2+b2) = (a1-b1)*(a1-b1) + (a2-b2)*(a2-b2) := by grind
--BAD theorem b2 (a1 a2 b1 b2 : Int) (h : (a1+b1)*(a1+b1)+(a2+b2)*(a2+b2) = (a1-b1)*(a1-b1)+(a2-b2)*(a2-b2)) : a1*b1 =
-- 0 := by grind
--BAD theorem b3 (L : Nat) : 2*((L+1)*(L+1)) = (L+1)*(L+2) + L*(L+2) := by grind
--BAD theorem b4 (L : Nat) : 4*((L+1)*(L+1)) = (L+2)*(L+2) + L*(L+2) + L*L := by grind
--BAD theorem b5 (z : Int) : 3 ≤ CheckCloud972.F z := by unfold CheckCloud972.F; omega
--BAD theorem b6 (k x y : Int) (h : CheckCloud972.cost k x y = 0) : x = y := by unfold CheckCloud972.cost at h; grind
