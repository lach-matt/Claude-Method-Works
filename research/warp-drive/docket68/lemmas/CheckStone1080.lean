/- CheckStone1080.lean: second reader of STONE-1080 (item 1080; inorganic bodies alone). Core Lean, whole numbers. -/
namespace CheckStone1080

abbrev P := Int × Int × Int
def sub (a b : P) : P := (a.1 - b.1, a.2.1 - b.2.1, a.2.2 - b.2.2)
def dot (a b : P) : Int := a.1 * b.1 + a.2.1 * b.2.1 + a.2.2 * b.2.2
def det (a b c : P) : Int :=
  a.1 * (b.2.1 * c.2.2 - b.2.2 * c.2.1) - a.2.1 * (b.1 * c.2.2 - b.2.2 * c.1) + a.2.2 * (b.1 * c.2.1 - b.2.1 * c.1)
/-- six times the room between the ends of four arms: what line h1 asks the sign of -/
def room (a b c d : P) : Int := det (sub b a) (sub c a) (sub d a)

/-- on a crystal's face, right over a missing neighbour: nought, so neither right nor left -/
theorem face_over_gap_is_flat : room (1, 0, 0) (-1, 0, 0) (0, 1, 0) (0, -1, 0) = 0 := by decide
/-- on a face with a neighbour *in the face* missing: not flat -/
theorem face_beside_gap_isnt : room (1, 0, 0) (-1, 0, 0) (0, 1, 0) (0, 0, -1) ≠ 0 := by decide
/-- at a crystal's edge, whole: not flat -/
theorem edge_isnt : room (1, 0, 0) (-1, 0, 0) (0, -1, 0) (0, 0, -1) ≠ 0 := by decide
/-- a metal in a salt's pattern, arms to its partner and to a like one: right on line h5's wall, a half -/
theorem on_the_wall_of_h5 : 2 * (dot (1, 0, 0) (-1, -1, 0)) ^ 2 = 
    dot (1, 0, 0) (1, 0, 0) * dot (-1, -1, 0) (-1, -1, 0) := by
  decide

#print axioms face_over_gap_is_flat
#print axioms on_the_wall_of_h5
end CheckStone1080
