/- CheckAxis1078.lean -- second reader of AXIS-1078.  Lean 4 core. -/
namespace CheckAxis1078
/-- loops 1 with a factor of its own for each loop: shift one loop's heights and its steps stay -/
theorem loop_factor_free (y c z : Int) : (z + c) - (y + c) = z - y := by omega
/-- all couples of three: then only one factor is left -/
theorem one_factor (a b : Nat → Int) (h : ∀ i j, a j - a i = b j - b i) (i : Nat) : a i - b i = a 0 - b 0 := by
  have := h 0 i; omega
/-- push : pull = 3 far off and 2 near by, so the number is 3/4 of it; 3/4 of 3/8 is 9/32 -/
theorem push_number : 3 * 3 * 32 = 9 * (4 * 8) := by decide
/-- 26 = 14 + 1 + 11, loops of S 1+1+4+4+4+6+6 -/
theorem counts : 14 + 1 + 11 = 26 ∧ 1 + 1 + 4 + 4 + 4 + 6 + 6 = 26 := by decide
end CheckAxis1078
