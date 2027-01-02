/- Second reader of STAND36-1069 and SHELL36-1069 (item 1069): what is finite.  Lean 4 core only. -/
namespace X1

/-- slopes of ln(pace) on the way out: 2, 1, -2. Both steps push outward, gravity is held, and the second sheet (one unit on) is the stronger. -/
theorem stronger_neighbour : (1 : Int) - 2 < 0 ∧ (-2 : Int) - 1 < 0 ∧ (2 : Int) > 0 ∧ (-2 : Int) < 0 ∧ (0 : Int) + 1 * 1 > 0 := by decide
/-- slopes 1, 0, -1: both push outward, the two sheets are alike strong: «one place» is too much -/
theorem alike_strong : (0 : Int) - 1 < 0 ∧ (-1 : Int) - 0 < 0 ∧ (0 : Int) + 0 * 1 = 0 := by decide

/-- a path of p ways and the turns left at a spot of it; three ways have no spot with just two turns -/
def spots : Nat → List Nat | 0 => [0] | 1 => [0] | 2 => [0, 1] | 3 => [0, 1, 3] | _ => [0, 1, 2, 3, 4, 6]
theorem held : ∀ p ∈ [0, 1, 2, 3], ∀ s ∈ spots p, 10 + p + s ≠ 15 ∧ 10 + p + s ≤ 16 := by decide
theorem fifteen_if_alike_everywhere : 10 + 4 + 1 = 15 ∧ 1 ∈ spots 4 ∧ ∀ s ∈ spots 4, 10 + 4 + s ≤ 20 := by decide

/-- m hidden ways -/
def parts (m : Nat) : Nat × Nat := ((4 + m) * (5 + m) / 2, 4 * m)
theorem one_and_four : parts 1 = (15, 4) ∧ parts 4 = (36, 16) := by decide

/-- the sixteen lone low spots: a quarter turn of an atom's dial moves each of them -/
def pm : List Int := [1, -1]
theorem no_lone_spot_stays : ∀ a ∈ pm, ∀ b ∈ pm, ∀ c ∈ pm, ∀ e ∈ pm, ¬ (-b = a ∧ a = b ∧ -e = c ∧ c = e) := by decide

/-- 11 and 25 on both sides, made unlike: the table's gaps (shut 5 + 10 + 10), gravity's parts (turning 16 + 9) -/
theorem eleven_twentyfive : 5 + 10 + 10 = 25 ∧ 16 + 9 = 25 ∧ 36 - 25 = 11 ∧ 10 + 1 = 11 ∧ [5, 10, 10] ≠ [16, 9] := by decide

/-- places of the 81 with one, two or three sheets -/
theorem sixty_four : 81 - 16 - 1 = 64 ∧ 32 + 24 + 8 = 64 := by decide
end X1
