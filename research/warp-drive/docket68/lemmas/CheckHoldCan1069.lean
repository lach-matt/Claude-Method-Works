/-! Second reader X2 of HOLD36-1069 and CAN36-1069. Core Lean only. -/
namespace CheckHoldCan

def pairs : List (Fin 8 × Fin 8) :=
  ((List.finRange 8).flatMap fun i => (List.finRange 8).map fun j => (i, j)).filter fun p => p.1.val ≤ p.2.val

/-- time's row and in/out's row: eight each, one in common, fifteen together -/
theorem two_rows : let t := pairs.filter fun p => p.1 == 0 || p.2 == 0
    let z := pairs.filter fun p => p.1 == 4 || p.2 == 4
    t.length = 8 ∧ z.length = 8 ∧ (t.filter fun p => z.contains p) = [(0, 4)] ∧
    (pairs.filter fun p => t.contains p || z.contains p).length = 15 := by decide

/-- a slide alone (no motion off the plane) has none of the sixteen; with a fall it has one more -/
theorem slide_and_fall (t v w : Int) (ht : t ≠ 0) (hv : v ≠ 0) :
    (w = 0 → t*w = 0 ∧ v*w = 0) ∧ (w ≠ 0 → t*w ≠ 0 ∧ v*w ≠ 0) :=
  ⟨fun h => by simp [h], fun h => ⟨Int.mul_ne_zero ht h, Int.mul_ne_zero hv h⟩⟩

/-- «the sum stays within the width (2r)» doesn't keep hole and plane together: from the middle, 3 halves of r -/
theorem width_isnt_enough : ∃ r s0 s : Int, 0 < r ∧ -r ≤ s0 ∧ s0 ≤ r ∧ -(2*r) ≤ s ∧ s ≤ 2*r ∧ ¬ (-r ≤ s0 + s ∧ s0 + s ≤ r) :=
  ⟨2, 0, 3, by decide⟩
/-- what is exact: where it stood at first, and what it moved since, together within r, both ways -/
theorem together_just_if (y ring r s0 s : Int) (h : y - ring = s0 + s) :
    (ring - r ≤ y ∧ y ≤ ring + r) ↔ (-r ≤ s0 + s ∧ s0 + s ≤ r) := by omega

/-- six cases by the plane's own cut (quiet, together): they part in two -/
def six : List (Bool × Bool) := [(false, false), (false, false), (true, false), (false, true), (true, true), (true, true)]
theorem part_in_two : (six.filter fun c => c.1 != c.2).length = 2 := by decide

/-- the catch, as a floor: if the least help is there, nothing but what flies off is left of it -/
theorem floor_all_flies (before kept flown push : Int) (e : before = kept + flown) (g : before = kept + push) :
    flown = push := by omega

/-- shares: weight a, growth's square b. Growth itself scaled by the same factor (so b by its square) can turn a yes to a no -/
theorem growth_by_its_root : ∃ N a b : Nat, a ≤ N + b ∧ b ≤ N + a ∧ ¬ (2*a ≤ 4*N + b) := ⟨1, 100, 100, by decide⟩

/-- numbers: 1,620, what is read, what isn't; the 24 if the fields come home -/
theorem counts : 36*(1+8+36) = 1620 ∧ 10*(1+4+10) = 150 ∧ 10+40+80 = 130 ∧ 150-130 = 20 ∧ 1620-150 = 1470 ∧ 21+2+1 = 24 ∧ 1+1+11+1 = 14 := by decide

/-- like values of the four fields give like constants only if nothing else sets them -/
theorem something_beside : ∃ c : Int → Int → Int, c 0 0 ≠ c 0 1 := ⟨fun _ k => k, by decide⟩
#print axioms together_just_if
#print axioms width_isnt_enough
end CheckHoldCan
