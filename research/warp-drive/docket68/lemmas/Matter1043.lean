/- Matter1043.lean: small exact facts under MATTER-1043.md (core only, no axiom of our own)
   Energies and charges are whole numbers of some small enough unit; `s` is by how much a thing is drawn together. -/

/-- All signs turned: each product of two charges stays, so the sum of pulls and pushes is the same one. -/
theorem signs_turned (a b : Int) : (-a) * (-b) = a * b := Int.neg_mul_neg a b

/-- a(n): told in half steps, two cores of Z and Y steps push as cores of 2Z and 2Y do on ours: four times as hard, as
    each half step counts a quarter.  So the same list there is the list with doubled cores here. -/
theorem doubled (Z Y : Int) : (2 * Z) * (2 * Y) = 4 * (Z * Y) := by
  rw [Int.mul_assoc, Int.mul_left_comm Z 2 Y, ← Int.mul_assoc]; rfl

/-- a(n), core to core, and the count: whole only with two electrons to each step. -/
theorem half_count (Z n : Int) : 2 * Z + (-1) * n = 0 ↔ n = 2 * Z := by omega

/-- Hydrogen's core alone would need two electrons there, never one. -/
theorem no_single : ¬ (2 * (1 : Int) + (-1) * 1 = 0) := by decide

/-- Four ways to go: motion and pull both grow as s*s when a thing is drawn together s times, so the whole is s*s*c.
    If c is under nought there is no least: any floor is broken. -/
theorem no_floor (c floor : Int) (h : c < 0) : ∃ s : Nat, 0 < s ∧ (s : Int) * s * c < floor := by
  refine ⟨floor.natAbs + 1, Nat.succ_pos _, ?_⟩
  have h1 : (1 : Int) ≤ ((floor.natAbs + 1 : Nat) : Int) := by omega
  have h2 : ((floor.natAbs + 1 : Nat) : Int) * ((floor.natAbs + 1 : Nat) : Int) ≥ ((floor.natAbs + 1 : Nat) : Int) := by
    have := Int.mul_le_mul_of_nonneg_left h1 (Int.le_trans (by decide) h1)
    simpa using this
  have h3 : ((floor.natAbs + 1 : Nat) : Int) * ((floor.natAbs + 1 : Nat) : Int) * c
      ≤ ((floor.natAbs + 1 : Nat) : Int) * ((floor.natAbs + 1 : Nat) : Int) * (-1) :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  omega

/-- If c isn't under nought nothing is held: apart costs no more than together, at any size. -/
theorem nothing_held (c : Int) (h : 0 ≤ c) (s : Nat) : 0 ≤ (s : Int) * s * c :=
  Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg s) (Int.natCast_nonneg s)) h

/-- The rule back is no loss: what is left over after it is nought just when the two pure numbers agree. -/
theorem left_over (r home : Int) : r - home = 0 ↔ r = home := by omega

#print axioms no_floor
#print axioms signs_turned
