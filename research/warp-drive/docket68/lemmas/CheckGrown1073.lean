/- CheckGrown1073: second reader of GROWN-1073 (item 1073). Lean 4, core only. Bits are whole numbers. -/
namespace CheckGrown1073

/-- a write at three times the hole's warmth, cut into steps: k bits glow out, 3 k come in, the room grows by 4 k; s: blank room at the start -/
def file_ : List Nat → Nat | [] => 0 | k :: l => 3 * k + file_ l
def glow : List Nat → Nat | [] => 0 | k :: l => k + glow l
def room_ (s : Nat) : List Nat → Nat | [] => s | k :: l => 4 * k + room_ s l

/-- what was blank at the start stays to spare at every size: such a hole is never full -/
theorem blank_stays_spare (s : Nat) (l : List Nat) : room_ s l = s + file_ l + glow l := by
  induction l with
  | nil => rfl
  | cons k l ih => simp only [room_, file_, glow]; omega

/-- «room for both in the end» doesn't give «room for both on the way»: two halves of a write with the same end -/
theorem end_isnt_enough : ∃ in1 out1 room1 in2 out2 room2 : Nat,
    (in1 + in2) + (out1 + out2) ≤ room2 ∧ ¬ in1 + out1 ≤ room1 := ⟨3, 3, 2, 3, 0, 9, by omega, by omega⟩

/-- the tie of glow and hole alone doesn't make the hole tell: with README 1, glow 1 and a hole with room for 1 they are tied (glow + hole − README = 1, half of two)
    and the hole tells half (README + hole − glow = 1 of 2) -/
theorem tied_and_tells_half : ∃ readme glow hole : Nat, readme = 1 ∧ glow + hole - readme = 1 ∧ readme + hole - glow = 1 ∧ 2 * hole = 2 :=
  ⟨1, 1, 1, by omega⟩

/-- a hole with `spare` bits over and above README and glow bears two bits of late glow for three to spare: each takes half a bit of room and leaves its other half inside -/
theorem late_glow (spare late left : Nat) (h : 2 * left + 3 * late = 2 * spare) : 2 * left + 3 * late ≤ 2 * spare ∧ 3 * late ≤ 2 * spare := by omega

/-- pairs and room do the same work: what the one brings the other need not -/
theorem pairs_spare_room (readme out room pairs p : Nat) (h : readme + out ≤ room + pairs) (b : p ≤ room) : readme + out ≤ (room - p) + (pairs + p) := by omega

end CheckGrown1073
