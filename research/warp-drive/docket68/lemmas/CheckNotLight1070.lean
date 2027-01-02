/- CHECK-NOTLIGHT-1070: the finite parts of the second reading. Lean core only. -/
namespace CheckNotLight1070

/-- what gets off has a lane at the edge and a road outside: never more than either has -/
theorem no_more_than_either (edge road got : Nat) (a : got ≤ edge) (b : got ≤ road) : got ≤ min edge road :=
  Nat.le_min.mpr ⟨a, b⟩

/-- charge in sixths, four Higgs parts as two pairs: the lines they see aren't nought, so they have a hill -/
theorem higgs_sees_lines (k : Nat) (h : 0 < k) : 3 * k ≠ 0 := by omega

/-- lines squared times their weight is what pulls: weight in parts of 1/126 against 1/90, and 142 per 120 lines -/
theorem grip_by_weaker_lines : 142 * 142 * 90 < 120 * 120 * 126 + 120 * 120 * 1 ∧ 120 * 120 * 126 < 142 * 142 * 91 := by decide

/-- but fed as fast as it is ended, it stands: so «can't» needs «unless fed» -/
theorem fed_it_stands (n fed lost : Int) (h : fed = lost) : n + fed - lost = n := by omega

end CheckNotLight1070
