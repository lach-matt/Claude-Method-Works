/- CHECK-RING-1073 (item 1073): two small steps. Core only. -/
namespace CheckRing1073

/-- Lines that only run through (net nought) go out as often as in: neither hand is favoured. -/
theorem through_favours_none (out inn : Nat) (net : (out : Int) - inn = 0) (n : Nat) (all : out + inn = n) :
    2 * out = n ∧ 2 * inn = n := by omega

/-- One sense all round asks net lines: if none runs in and some run out, the net isn't nought. -/
theorem one_sense_is_net (out inn : Nat) (some_out : 0 < out) (none_in : inn = 0) : (out : Int) - inn ≠ 0 := by omega

/-- Plus and its opposite run the same way on a line: turning both sign and hand round changes nothing. -/
theorem both_signs_alike : ∀ plus right out : Bool,
    ((plus == right) == out) = (((!plus) == (!right)) == out) := by decide

end CheckRing1073
