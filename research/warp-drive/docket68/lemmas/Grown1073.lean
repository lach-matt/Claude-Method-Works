/- Grown1073: what is finite in GROWN-1073 (item 1073). Lean 4, core only. Bits are whole numbers. `N`: bits sent in; `g`: bits that glow out; `M`: room at the end.
   `made` is the law of lanes: with one kind in `n` fed, N bits in and g bits out have made, from nothing, room with n N² ≤ 2 M g + g² at the least (squares, any order of hot
   and cool). `fits` is the count: the hole by itself tells the README only if README and glow's other halves both fit, at each moment.
   Second reader: CHECK-GROWN-1073.md. -/
namespace Grown1073

/-- every kind fed: at the end at least four thirds of the README's room, whatever the order (as `least_room` in CheckCanShare1030.lean) -/
theorem every_kind (N g M : Nat) (fits : N + g ≤ M) (made : N * N ≤ 2 * (M * g) + g * g) : 3 * M ≥ 4 * N := by
  apply Classical.byContradiction; intro h
  have a : 3 * g + 1 ≤ N := by omega
  have b : 3 * (M * g) ≤ 4 * (N * g) := by
    have := Nat.mul_le_mul_right g (show 3 * M ≤ 4 * N by omega); rwa [Nat.mul_assoc, Nat.mul_assoc] at this
  have c : 3 * (g * g) ≤ N * g := by
    have := Nat.mul_le_mul_right g (show 3 * g ≤ N by omega); rwa [Nat.mul_assoc] at this
  have d : 3 * (N * g) + N ≤ N * N := by
    have := Nat.mul_le_mul_left N a; rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm] at this; exact this
  omega

/-- one kind in eight (electrons alone at 0.667 nm): at least seven thirds -/
theorem one_in_eight (N g M : Nat) (fits : N + g ≤ M) (made : 8 * (N * N) ≤ 2 * (M * g) + g * g) : 3 * M ≥ 7 * N := by
  apply Classical.byContradiction; intro h
  have b : 3 * (M * g) ≤ 7 * (N * g) := by
    have := Nat.mul_le_mul_right g (show 3 * M ≤ 7 * N by omega); rwa [Nat.mul_assoc, Nat.mul_assoc] at this
  have c : 3 * (g * g) ≤ 4 * (N * g) := by
    have := Nat.mul_le_mul_right g (show 3 * g ≤ 4 * N by omega); rwa [Nat.mul_assoc, Nat.mul_assoc] at this
  have d : 3 * (N * g) + N ≤ 4 * (N * N) := by
    have := Nat.mul_le_mul_left N (show 3 * g + 1 ≤ 4 * N by omega); rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm, Nat.mul_left_comm N 4 N] at this; exact this
  omega

/-- one kind in five (electrons alone at 10.607 um): at least twice -/
theorem one_in_five (N g M : Nat) (fits : N + g ≤ M) (made : 5 * (N * N) ≤ 2 * (M * g) + g * g) : M ≥ 2 * N := by
  apply Classical.byContradiction; intro h
  have b : M * g ≤ 2 * (N * g) := by
    have := Nat.mul_le_mul_right g (show M ≤ 2 * N by omega); rwa [Nat.mul_assoc] at this
  have c : g * g ≤ N * g := Nat.mul_le_mul_right g (show g ≤ N by omega)
  have d : N * g + N ≤ N * N := by
    have := Nat.mul_le_mul_left N (show g + 1 ≤ N by omega); rw [Nat.mul_add, Nat.mul_one] at this; exact this
  omega

/-- own size and no pairs shut each other out: with less than four thirds of room no order lets the hole tell it all -/
theorem own_size_or_no_pairs (N g M : Nat) (short : 3 * M < 4 * N) (made : N * N ≤ 2 * (M * g) + g * g) : ¬ N + g ≤ M := by
  intro fits; have := every_kind N g M fits made; omega

/-- to end at just the README's own size with pairs (no more than it has bits) more than a third of the hole's kinds has to be fed -/
theorem own_size_asks_a_third (N g p fed all_ : Nat) (some_ : 0 < N) (fits : N + g ≤ N + p) (borne : p ≤ N) (few : 3 * fed < all_)
    (made : all_ * (N * N) ≤ fed * (2 * (N * g) + g * g)) : False := by
  have a : N * g ≤ N * N := Nat.mul_le_mul_left N (by omega)
  have b : g * g ≤ N * N := Nat.mul_le_mul (by omega) (by omega)
  have d : fed * (2 * (N * g) + g * g) ≤ fed * (3 * (N * N)) := Nat.mul_le_mul_left fed (by omega)
  have e : fed * (3 * (N * N)) = 3 * fed * (N * N) := by rw [← Nat.mul_assoc, Nat.mul_comm fed 3]
  have f : (3 * fed + 1) * (N * N) ≤ all_ * (N * N) := Nat.mul_le_mul_right _ few
  rw [Nat.add_mul, Nat.one_mul] at f
  have z : 0 < N * N := Nat.mul_pos some_ some_
  omega

/-- three times as warm as the hole: for each bit that glows out three come in and the room grows by four (nine parts of energy in, one out, half of eight). `l`: a write, step by step -/
def filed : List Nat → Nat | [] => 0 | k :: l => 3 * k + filed l
def glowed : List Nat → Nat | [] => 0 | k :: l => k + glowed l
def room : List Nat → Nat | [] => 0 | k :: l => 4 * k + room l

/-- from nothing the hole is just full at every size, however the write is cut -/
theorem full_all_the_way (l : List Nat) : room l = filed l + glowed l := by
  induction l with
  | nil => rfl
  | cons k l ih => simp only [room, filed, glowed]; omega

/-- what was blank at the start stays to spare at every size (the second reader's `blank_stays_spare`) -/
def roomier (s : Nat) : List Nat → Nat | [] => s | k :: l => 4 * k + roomier s l
theorem blank_stays (s : Nat) (l : List Nat) : roomier s l = s + filed l + glowed l := by
  induction l with
  | nil => rfl
  | cons k l ih => simp only [roomier, filed, glowed]; omega

/-- and three is the only warmth (in whole numbers) that does so -/
theorem only_three (w : Nat) : w * w = 2 * w + 3 ↔ w = 3 := by
  constructor
  · intro h
    have small : w ≤ 3 := by
      apply Classical.byContradiction; intro k
      have := Nat.mul_le_mul_right w (show 4 ≤ w by omega); omega
    have : w = 0 ∨ w = 1 ∨ w = 2 ∨ w = 3 := by omega
    rcases this with r | r | r | r <;> subst r <;> simp at h ⊢
  · intro h; subst h; rfl

/-- each bit that our face glows after the last of the README costs the hole one and a half: it takes half a bit of room and leaves its other half inside -/
theorem late_asks_spare (N g M late left : Nat) (shrunk : 2 * left + late = 2 * M) (fits : N + g + late ≤ left) : 2 * (N + g) + 3 * late ≤ 2 * M := by omega

end Grown1073
