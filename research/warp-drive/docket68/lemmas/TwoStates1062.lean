/- Matter with two states across a plane (item 1062). Core only. The grip is p/q. -/
namespace TwoStates1062

/-- One step up is always under the edge (grip over one): 2a - 1 < a^2. -/
theorem one_step_under (p q : Nat) (h : q < p) : 2 * (p * q) < p * p + q * q := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_lt h
  have h1 : (q + r + 1) * (q + r + 1) = q * q + 2 * (q * (r + 1)) + (r + 1) * (r + 1) := by
    have c := Nat.mul_comm r q
    simp [Nat.add_mul, Nat.mul_add]; omega
  have h2 : (q + r + 1) * q = q * q + q * (r + 1) := by
    have c := Nat.mul_comm r q
    simp [Nat.add_mul, Nat.mul_add]; omega
  have h3 : 0 < (r + 1) * (r + 1) := Nat.mul_pos (by omega) (by omega)
  rw [h1, h2]; omega

/-- With two levels a wall (grip over one, two at the most) two steps together are never under it: 2(2a - 1) >= a^2. -/
theorem two_steps_over (q r : Nat) (h : r ≤ q) : (q + r) * (q + r) + 2 * (q * q) ≤ 4 * ((q + r) * q) := by
  have c := Nat.mul_comm r q
  have h1 : (q + r) * (q + r) = q * q + 2 * (q * r) + r * r := by simp [Nat.add_mul, Nat.mul_add]; omega
  have h2 : (q + r) * q = q * q + q * r := by simp [Nat.add_mul]; omega
  have h3 : r * r ≤ q * r := Nat.mul_le_mul_right r h
  rw [h1, h2]; omega

/-- The third of a row weighs under root 2 times the second: 2 (2a - 2) < 2 (2a - 1). -/
theorem third_under_root_two (p q : Nat) (h0 : 0 < q) (h : 2 * q < p) : 2 * (2 * p - 2 * q) < 2 * (2 * p - q) := by omega

def steps (n : Nat) : Nat := n % 2 + n / 2 % 2 + n / 4 % 2 + n / 8 % 2
/-- Four ways, a step or none in each: sixteen, and five with one step at the most; with both hands nine. -/
theorem five_of_sixteen : ((List.range 16).filter (fun n => steps n ≤ 1)).length = 5 := by decide
theorem nine_with_hands : (((List.range 16).filter (fun n => steps n ≤ 1)).map (fun n => 2 ^ steps n)).foldl (· + ·) 0 = 9 := by decide

end TwoStates1062
