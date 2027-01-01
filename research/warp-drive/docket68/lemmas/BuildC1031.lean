/-! BuildC1031.lean -- item 1031, builder C.  Lean 4 core only.  What laying a sheet asks of the bulk. -/
namespace BuildC1031

/-- Round the edge where a further wall comes down on our plane there are four rooms, each with one slope
(in-out part x, part along the wall's way y).  Crossing our plane adds t on the left, t' on the right; the wall adds b.
Then the two rooms below differ by just b along the wall's way: the wall goes on, with the same push. -/
theorem wall_goes_on (x y t t' b xr yr : Int)
    (right_x : xr + t' = x + t) (right_y : yr = y + b) : xr - x = t - t' ∧ yr - y = b := by
  constructor <;> omega

/-- So a wall that pushes at all doesn't end there. -/
theorem no_end_at_our_plane (x y t t' b xr yr : Int) (push : b ≠ 0)
    (right_x : xr + t' = x + t) (right_y : yr = y + b) : ¬ (xr = x ∧ yr = y) := by
  intro h; omega

/-- A matter field's sign, room after room along one way: after a turn the next turn goes back. -/
theorem next_turn_is_back (a b c : Int) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1)
    (one : a ≠ b) (two : b ≠ c) : c - b = -(b - a) := by omega

/-- Whole units: no whole number of units of our own sheets' sorts makes the room behind a like one deeper.
(Our sheet leaves half a unit on each side; told in halves.) -/
theorem whole_units_never_lower (u : Int) : 1 ≤ (1 + 2 * u) * (1 + 2 * u) := by
  rcases Int.lt_or_le u 0 with h | h
  · have : 0 ≤ (-u - 1) * (-u) := Int.mul_nonneg (by omega) (by omega)
    have e : (1 + 2 * u) * (1 + 2 * u) = 1 + 4 * ((-u - 1) * (-u)) := by grind
    omega
  · have : 0 ≤ u * (u + 1) := Int.mul_nonneg h (by omega)
    have e : (1 + 2 * u) * (1 + 2 * u) = 1 + 4 * (u * (u + 1)) := by grind
    omega

/-- One further sort (c whole units of it in our own rooms) can't serve two leaning sheets that cross: the crossing
asks x * y = 0 of their parts in it, and one of them is then left with whole units of its own sort alone. -/
theorem one_sort_one_sheet (u v x y c : Int) (square : x * y = 0)
    (first : (1 + 2 * u) * (1 + 2 * u) + (2 * c + 2 * x) * (2 * c + 2 * x) < 1 + 2 * c * (2 * c))
    (second : (1 + 2 * v) * (1 + 2 * v) + (2 * c + 2 * y) * (2 * c + 2 * y) < 1 + 2 * c * (2 * c)) : False := by
  have hu := whole_units_never_lower u
  have hv := whole_units_never_lower v
  rcases Int.mul_eq_zero.mp square with h | h
  · subst h; simp at first; omega
  · subst h; simp at second; omega

/-- Further crossings that come along with a plane and f walls, and those of them on our own plane. -/
def spots : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (spots n).flatMap fun s => [false :: s, true :: s]
def further (f : Nat) : Nat := ((spots (f + 1)).filter fun s => s.any id).length
def onOurs (f : Nat) : Nat := ((spots (f + 1)).filter fun s => s.any id && s.head? == some false).length
theorem further_3_7_15 : (further 1, further 2, further 3) = (3, 7, 15) := by decide
theorem on_ours_1_3_7 : (onOurs 1, onOurs 2, onOurs 3) = (1, 3, 7) := by decide

/-- In 1e-5 MeV: neutron less proton 129333, light's share 100000 or 63000 times a quarter, electron 2.3 x 51100,
what holds the heavy hydrogen's core 222457.  Plain hydrogen goes by both prints, heavy hydrogen stays by both. -/
theorem plain_goes_heavy_stays :
    129333 - 25000 < 117530 ∧ 129333 - 15750 < 117530 ∧
    117530 < 129333 - 25000 + 222457 ∧ 117530 < 129333 - 15750 + 222457 := by decide

end BuildC1031
