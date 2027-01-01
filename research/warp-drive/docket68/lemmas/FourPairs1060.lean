/- Four pairs, four positions (item 1060). Core only. Counts and signs. -/
namespace FourPairs1060

/-- A hole of the README's own size holds N full pairs for one position, and for no second. -/
theorem own_size_serves_one (k N : Nat) (h : 0 < N) (room : k * N ≤ N) : k ≤ 1 := by
  by_cases h2 : 2 ≤ k
  · have : 2 * N ≤ k * N := Nat.mul_le_mul_right N h2
    omega
  · omega

/-- Parted among four it is a quarter each. -/
theorem a_quarter_each (a b c d N : Nat) (room : a + b + c + d ≤ N) (even : a = b ∧ b = c ∧ c = d) : 4 * a ≤ N := by omega

/-- N for each of four asks for more room than the hole that needs no pair at all. -/
theorem more_than_none_asks (N : Nat) (h : 0 < N) : 2 * N < 4 * N := by omega

/-- The g's sign: a product, one factor a way; turning one way turns it. -/
def g (a b c d : Bool) : Bool := xor (xor a b) (xor c d)
theorem one_way_turns_it : ∀ a b c d, g (!a) b c d = !(g a b c d) := by decide

/-- Whoever knows three knows nothing of it: one fourth gives the one answer, the other the other. -/
theorem three_know_nothing : ∀ a b c, g a b c true ≠ g a b c false := by decide
theorem nor_any_other_three : ∀ a b c, g a b true c ≠ g a b false c ∧ g a true b c ≠ g a false b c ∧ g true a b c ≠ g false a b c := by decide
/-- All four know it: eight rooms of the one sign, eight of the other. -/
theorem eight_and_eight :
    ((List.range 16).filter (fun n => g (n.testBit 0) (n.testBit 1) (n.testBit 2) (n.testBit 3))).length = 8 := by decide

/-- One step along one way: eight places; all marks but ours: eighty. -/
theorem places : 2 * 4 = 8 ∧ 3 ^ 4 - 1 = 80 := by decide

end FourPairs1060
