/- Item 1038, helper A. Core only. Whole numbers stand for the amounts (scaled).
   1. Light that runs along resting lines: both numbers that any law of light can use stay as they were.
   2. Across them they don't.  3. Closed lines: a shut skin has as many in as out, so a room walled by like poles
   can't take lines in through its walls alone.  4. Breaking a magnet across: each part has the whole count, and the
   count does not add up like stuff.  5. A turn that hangs on the line adds on the way back; one that hangs on the
   walker is undone. -/
namespace Faraday1038

/-- light's wave (ex,ey) with its magnetic part (-ey,ex), units c = 1, on lines (bx,by,bz): twice the first number -/
def twoF (ex ey bx by_ bz : Int) : Int :=
  (bx - ey)*(bx - ey) + (by_ + ex)*(by_ + ex) + bz*bz - (ex*ex + ey*ey)
/-- the second number, E·B -/
def G (ex ey bx by_ : Int) : Int := ex*(bx - ey) + ey*(by_ + ex)

theorem along_first (ex ey bz : Int) : twoF ex ey 0 0 bz = bz*bz := by
  unfold twoF
  have h1 : (0 - ey)*(0 - ey) = ey*ey := by rw [Int.zero_sub, Int.neg_mul_neg]
  have h2 : (0 + ex)*(0 + ex) = ex*ex := by rw [Int.zero_add]
  rw [h1, h2]; omega

theorem along_second (ex ey : Int) : G ex ey 0 0 = 0 := by
  unfold G
  have h1 : ex*(0 - ey) = -(ex*ey) := by rw [Int.zero_sub, Int.mul_neg]
  have h2 : ey*(0 + ex) = ex*ey := by rw [Int.zero_add, Int.mul_comm]
  rw [h1, h2]; omega

theorem across_second_changes : G 1 0 1 0 ≠ 0 := by decide
theorem across_first_changes : twoF 0 1 1 0 0 ≠ 1 := by decide

/-- lines in through the six walls, out through the slits at the edges: nought in all, so like walls need slits -/
theorem room_needs_slits (walls slits : Int) (shut : walls + slits = 0) (h : 0 < walls) : slits < 0 := by omega
theorem shut_room_takes_none (walls : Int) (shut : walls + 0 = 0) : walls = 0 := by omega

/-- parts of a bar cut across: every part carries the whole count -/
def cutAcross (n : Nat) (parts : Nat) : List Nat := List.replicate parts n
theorem each_has_all (n k : Nat) : ∀ x ∈ cutAcross n k, x = n := by
  intro x hx; exact List.eq_of_mem_replicate hx
theorem not_shared_out : (cutAcross 7 2).foldl (· + ·) 0 ≠ 7 := by decide

/-- out and back -/
theorem line_bound_adds (t : Int) (h : t ≠ 0) : t + t ≠ 0 := by omega
theorem walker_bound_undone (t : Int) : t + (-t) = 0 := by omega

end Faraday1038
