/-  CheckOneWhole960.lean -- second reader, item 960.  Lean 4 core, no axioms added.  Counts and amounts only. -/
namespace CheckOneWhole960

/-- Any split of one energy, not halves alone, loses room in the bulk (energies as squares, room as cubes):
    the gap is u^2 v^2 (2u^2 + 2v^2 + (u - v)^2). -/
theorem any_split_gap (u v : Int) :
    (u ^ 2 + v ^ 2) ^ 3 - (u ^ 3 + v ^ 3) ^ 2 = u ^ 2 * v ^ 2 * (2 * u ^ 2 + 2 * v ^ 2 + (u - v) ^ 2) := by grind

/-- Not all the pieces need come.  The hole has room n and went to position n whole, the glow is g; others hold y of
    the glow.  What they and the partner hold together (n + y) is no more than what n has (n + g - y) while y is at
    most half of g: then they share nothing with the partner, and n has all of it. -/
theorem half_the_glow_may_stay (n g y : Nat) : 2 * y ≤ g → n + y ≤ n + g - y := by omega

/-- ... and just so far. -/
theorem and_no_more (n g y : Nat) (h : n + y ≤ n + g - y) : 2 * y ≤ g := by omega

/-- One law at every stage: what position n has of the sharing, 2N in all, lacks just what is elsewhere. -/
theorem elsewhere_is_missing (atn els N : Nat) (h : atn + els = 2 * N) : atn = 2 * N - els := by omega

end CheckOneWhole960
