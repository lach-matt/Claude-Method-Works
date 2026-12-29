/- Grow940: six steps of GROW-940.md, core Lean 4 only.
   balance   : a lane brings b*b, two planes let out 2, the room for its bits costs 2*b (all in one unit).  If b*b =
   2*b+2
               nothing is left over, at any size: the hole's heat isn't in it.
   hot_first : a hole r wide has room for r^3 and weighs r^2.  With the part r^2/R^2 of the weight in, its room is a
               smaller part of the whole: a stream of one warmth all along brings more than there is room for.
   grown     : a hole whose room is just what came in is full as soon as anything glowed: least(room, in + glow) = room.
   fixed     : a hole of full room is full only when what came in and what glowed make up that room.
   alone     : what the hole by itself shares with n (s, 2s = room + in - glow) is less than its room while it glows.
   lines     : the lines a hole can bear go as r^2 as its weight does, so weight to a line is one number. -/
theorem balance (b : Rat) (h : b * b = 2 * b + 2) : b * b - 2 - 2 * b = 0 := by grind

theorem balance_one (b : Rat) (h : b * b = 2 * b + 1) : b * b - 1 - 2 * b = 0 := by grind

theorem hot_first (r R : Nat) (h0 : 0 < r) (h : r < R) : r ^ 3 * R ^ 2 < r ^ 2 * R ^ 3 := by
  have e1 : r ^ 3 * R ^ 2 = r ^ 2 * R ^ 2 * r := by grind
  have e2 : r ^ 2 * R ^ 3 = r ^ 2 * R ^ 2 * R := by grind
  have p : 0 < r ^ 2 * R ^ 2 := Nat.mul_pos (Nat.pow_pos h0) (Nat.pow_pos (by omega))
  rw [e1, e2]
  exact Nat.mul_lt_mul_of_pos_left h p

theorem grown (came room glow : Nat) (h : room = came) : min room (came + glow) = room := by omega

theorem fixed (came room glow : Nat) : min room (came + glow) = room ↔ room ≤ came + glow := by omega

theorem alone (came room glow s : Int) (h : room = came) (g : 0 < glow) (hs : 2 * s = room + came - glow) :
    s < room := by omega

theorem lines (r R w n W L : Rat) (hw : w * R ^ 2 = W * r ^ 2) (hn : n * R ^ 2 = L * r ^ 2) (hR : R ≠ 0) :
    w * L = W * n := by grind
-- broken: «(h : b * b = 2 * b + 2) : b * b - 2 - 2 * b = 0» → «(h : b * b = 2 * b + 3) : b * b - 2 - 2 * b = 0»
-- broken: «(h : b * b = 2 * b + 1) : b * b - 1 - 2 * b = 0» → «(h : b * b = 2 * b + 1) : b * b - 2 - 2 * b = 0»
-- broken: «(h : r < R) : r ^ 3» → «(h : R < r) : r ^ 3»
-- broken: «(h : room = came) : min room» → «(h : came < room) : min room»
-- broken: «room ≤ came + glow := by omega» → «room ≤ came := by omega»
-- broken: «(g : 0 < glow) (hs» → «(g : 0 ≤ glow) (hs»
-- broken: «(hn : n * R ^ 2 = L * r ^ 2)» → «(hn : n * R ^ 2 = L * r ^ 3)»
