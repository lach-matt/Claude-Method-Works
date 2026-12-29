-- Item 971, second reader of lists A and C: the algebra under three findings (Lean 4, core only)

/-- the sum of cost times share over the rings outside a hole -/
def shared : List (Nat × Nat) → Nat
  | [] => 0
  | (cost, share) :: rest => cost * share + shared rest

def shares : List (Nat × Nat) → Nat
  | [] => 0
  | (_, share) :: rest => share + shares rest

/-- Lines at rest pull back.  The stiffness is cost at the face times the whole share, less the shared cost further out.
If more field costs more, no ring outside costs more than the face does (there the field is strongest): never below
nought -/
theorem lines_pull_back (face : Nat) (rings : List (Nat × Nat)) (more : ∀ p ∈ rings, p.1 ≤ face) :
    shared rings ≤ face * shares rings := by
  induction rings with
  | nil => simp [shared]
  | cons p rest ih =>
    obtain ⟨cost, share⟩ := p
    have h1 : cost ≤ face := more (cost, share) (by simp)
    have h2 := ih (fun q hq => more q (by simp [hq]))
    simp only [shared, shares, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right share h1) h2

/-- a sheet as a stack of layers, each at y above or below the middle: the fourth powers leave 12 y² z² beside 2 z⁴ -/
theorem layers (z y : Int) : (z + y)^4 + (z - y)^4 = 2 * z^4 + 12 * y^2 * z^2 + 2 * y^4 := by grind

/-- four directions: face as weight².  What a second lot of bits adds to a hole that is there already (from x to y) is
never more than it would weigh by itself (z) -/
theorem added_four (x y z : Nat) (face : y * y = x * x + z * z) : y ≤ x + z := by
  refine Nat.le_of_not_lt fun h => ?_
  have h1 : (x + z) * (x + z) < y * y := Nat.mul_self_lt_mul_self h
  have h2 : (x + z) * (x + z) = x * x + z * z + 2 * (x * z) := by grind
  omega

/-- ... and it is less, whenever something is there and something is added -/
theorem added_four_less (x y z : Nat) (hx : 0 < x) (hz : 0 < z) (face : y * y = x * x + z * z) : y < x + z := by
  refine Nat.lt_of_not_le fun h => ?_
  have h1 : (x + z) * (x + z) ≤ y * y := Nat.mul_self_le_mul_self h
  have h2 : (x + z) * (x + z) = x * x + z * z + 2 * (x * z) := by grind
  have h3 : 0 < x * z := Nat.mul_pos hx hz
  omega

/-- five directions: weight as r², room as r³.  The same, by this identity (the bracket is over nought) -/
theorem added_five (a b : Int) :
    (a^2 + b^2)^3 - (a^3 + b^3)^2 = a^2 * b^2 * (2 * a^2 + 2 * b^2 + (a - b)^2) := by grind

/-- at the end two weights: what is shut in and what flies off.  If anything flies off, E(N) isn't enough for N bits -/
theorem just_enough_fails (E held off : Nat) (kept : E = held + off) (some : 0 < off) : held < E := by omega

/-- a rule that brings back all that falls in may still turn one weight into another: twice as heavy, none lost, no
two one -/
theorem back_but_not_alike : (∀ p q : Int, -2 * p = -2 * q → p = q) ∧ (∀ p : Int, 0 < p → -2 * p < 0) ∧
    ¬ (∀ p : Int, -2 * p = -p) := by
  refine ⟨fun p q h => by omega, fun p h => by omega, fun h => ?_⟩
  have := h 1
  omega
