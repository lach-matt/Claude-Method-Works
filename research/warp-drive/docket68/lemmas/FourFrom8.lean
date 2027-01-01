/- FourFrom8.lean (item 1002).  Lean 4, core only.  The short steps of fourfrom8_1002.py that are algebra. -/
namespace FourFrom8

/-- Gravity has something of its own only from four directions on.  If our sky and the hidden ways both need that, eight
is shared one way only. -/
theorem four_and_four (D k : Nat) (sky : D ≥ 4) (hidden : k ≥ 4) (all : D + k = 8) : D = 4 ∧ k = 4 := by omega

/-- Two sheets whose normals lie all in space (each has a plus square, and so has every mix of them): the crossing keeps
the bulk's one time.  p, q, r: the normals' products. -/
theorem every_mix_in_space (p q r a b : Int) (gp : p > 0) (gr : p * r - q * q > 0) (some : a ≠ 0 ∨ b ≠ 0) :
    p * (p * (a * a) + 2 * q * (a * b) + r * (b * b)) > 0 := by
  have e : p * (p * (a * a) + 2 * q * (a * b) + r * (b * b))
      = (p * a + q * b) * (p * a + q * b) + (p * r - q * q) * (b * b) := by grind
  rw [e]
  have sq : ∀ x : Int, x * x ≥ 0 := fun x => by
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have pos : ∀ x : Int, x ≠ 0 → x * x > 0 := fun x h => by
    have := sq x
    have n : x * x ≠ 0 := by
      intro c; cases Int.mul_eq_zero.mp c <;> contradiction
    omega
  by_cases hb : b = 0
  · subst hb
    have ha : a ≠ 0 := by cases some with
      | inl h => exact h
      | inr h => exact absurd rfl h
    have hpa : p * a ≠ 0 := by
      intro c; cases Int.mul_eq_zero.mp c with
      | inl h => omega
      | inr h => exact ha h
    have := pos (p * a) hpa
    simp; exact this
  · have one := sq (p * a + q * b)
    have two := Int.mul_pos gr (pos b hb)
    omega

/-- Three kinds of matter at one crossing of four fields: one field alone makes three turns on end, the others one. -/
theorem three_is_one_fields (a b c d : Int) (n : a * b * c * d = 3) :
    a.natAbs + b.natAbs + c.natAbs + d.natAbs = 6 := by
  have h : a.natAbs * b.natAbs * c.natAbs * d.natAbs = 3 := by
    have := congrArg Int.natAbs n
    simpa [Int.natAbs_mul] using this
  generalize a.natAbs = A at *
  generalize b.natAbs = B at *
  generalize c.natAbs = E at *
  generalize d.natAbs = F at *
  have hA : A ≤ 3 := Nat.le_of_dvd (by decide) ⟨B * E * F, by rw [← h]; simp [Nat.mul_assoc]⟩
  have hB : B ≤ 3 := Nat.le_of_dvd (by decide) ⟨A * E * F, by rw [← h]; grind⟩
  have hE : E ≤ 3 := Nat.le_of_dvd (by decide) ⟨A * B * F, by rw [← h]; grind⟩
  have hF : F ≤ 3 := Nat.le_of_dvd (by decide) ⟨A * B * E, by rw [← h]; grind⟩
  have all : ∀ A, A ≤ 3 → ∀ B, B ≤ 3 → ∀ E, E ≤ 3 → ∀ F, F ≤ 3 → A * B * E * F = 3 → A + B + E + F = 6 := by decide
  exact all A hA B hB E hE F hF h

/-- At rest here, moving there: for what has no weight in eight, own time squared is the hidden way squared. -/
theorem own_time_is_hidden_way (t x y : Int) (all : t * t = x * x + y * y) : t * t - x * x = y * y := by omega

/-- If no charge runs off our sheet, a proton and an electron add to nought, whatever the step is. -/
theorem atom_neutral (q l h : Int) (weak : 3 * q + l = 0) : 2 * (q + h) + (q - h) + (l - h) = 0 := by omega

/-- And the neutron has none, if the neutrino's other hand has none and the electron's two hands have one charge. -/
theorem neutron_neutral (q u d l e h : Int) (strong : 2 * q + u + d = 0) (weak : 3 * q + l = 0)
    (grav : 6 * q + 3 * u + 3 * d + 2 * l + e = 0) (hands : l - h = -e) : (q + h) + 2 * (q - h) = 0 := by omega

/-- Ten tables that turn each other's sign give 1024 that are square to each other: a room of 32 parts at least. -/
theorem room_of_32 (n : Nat) (big : n * n ≥ 1024) : n ≥ 32 := by
  by_cases h : n ≥ 32
  · exact h
  · have : n ≤ 31 := by omega
    have := Nat.mul_le_mul this this
    omega

/-- The books at position n close for whatever is built, and what is left over is the gift less the most, at least. -/
theorem books_close (stock copy gift over taken most : Int) (made : copy = stock + taken)
    (kept : stock + gift = copy + over) (cap : taken ≤ most) : over ≥ gift - most := by omega

/-- And they close if nothing is built. -/
theorem books_close_bare (stock gift over : Int) (kept : stock + gift = stock + over) : over = gift := by omega

end FourFrom8
