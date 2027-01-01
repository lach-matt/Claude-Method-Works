/-! Frame1031.lean -- item 1031, Lean 4 core only.  Counts of regions and places; the border at five directions;
two amounts that fail together and two that hold only together. -/

def spots : List (List Int) :=
  let c := [-1, 0, 1]
  c.flatMap fun a => c.flatMap fun b => c.flatMap fun d => c.map fun e => [a, b, d, e]

/-- on our plane or off it; how many of the three walls hold -/
def kind : List Int → Bool × Nat
  | [a, b, c, d] => (a == 0, ([b, c, d].filter (· == 0)).length)
  | _ => (false, 9)

/-- the same with each wall told apart -/
def kindW (s : List Int) : List Bool := s.map (· == 0)

theorem places_81 : spots.length = 81 := by decide
theorem regions_8 : (spots.map kind).eraseDups.length = 8 := by decide
theorem by_sheets_5 : (spots.map fun s => (s.filter (· == 0)).length).eraseDups.length = 5 := by decide
theorem unlike_walls_16 : (spots.map kindW).eraseDups.length = 16 := by decide
theorem ours_is_one : (spots.filter fun s => kind s == (true, 3)).length = 1 := by decide
theorem depth_is_two : (spots.filter fun s => kind s == (false, 3)).length = 2 := by decide
theorem on_our_plane_26 : (spots.filter fun s => (kind s).1 && (kind s).2 != 3).length = 26 := by decide

/-- a round path stands if the pull, one over the distance to the D-2, falls slower than the cube -/
theorem paths_stand (D : Nat) (h : 4 ≤ D) : D - 2 < 3 ↔ D < 5 := by omega
/-- loose grains, stiffness (D+1)/(D-1), hold a clump up if that beats 2(D-2)/(D-1): the same border -/
theorem clumps_stand (D : Nat) (h : 4 ≤ D) : 2 * (D - 2) < D + 1 ↔ D < 5 := by omega

/-- in 1e-5 MeV: neutron less proton 129333, light's part 100000, electron 51100.
light 1.25 alone, electron 2.3 alone: hydrogen stays; both: it goes -/
theorem fail_together :
    51100 < 129333 - 25000 ∧ 23 * 51100 < 10 * 129333 ∧ ¬ 23 * 51100 < 10 * (129333 - 25000) := by decide
/-- electron 3.5 alone: it goes; with light 0.3: it stays -/
theorem hold_together : ¬ 35 * 51100 < 10 * 129333 ∧ 35 * 51100 < 10 * (129333 + 70000) := by decide
