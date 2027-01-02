/- Second reader of STICK-1077. Core Lean. Threads: th in all, br broken on n's plane, ag joined again. -/
namespace CheckStick1077
/-- Our side has let go just if every thread broke and none joined again. -/
theorem lets_go_just_if (th br ag : Nat) (h : br ≤ th) (_g : ag ≤ br) :
    (th - br) + ag = 0 ↔ br = th ∧ ag = 0 := by omega
/-- A broken thread leaves one end of each sign on n's plane: its count stays nought. -/
theorem both_ends_cancel (br : Int) : br * 1 + br * (-1) = 0 := by omega
/-- A top of push a/b of ours, gravity half ours (1/x squared is 2): what we let go of (one weight at the most) is held
    just if 2 (a/b)^2 < a/b, that is a/b under a half. -/
theorem top_holds_if_weak (a b : Nat) (ha : 0 < a) : 2 * (a * a) < a * b ↔ 2 * a < b := by
  have e : 2 * (a * a) = a * (2 * a) := by grind
  rw [e]; exact Nat.mul_lt_mul_left ha
end CheckStick1077
