/- Second reading of BIRD-997: what is algebra, proved. Core Lean only.
   X, Z, Y: time spent here, time spent there, and the swing's coherence, each summed over all time. -/

/-- One energy, only the far side keeps (k), looks at pace g: w^2 k (X + Z) = 2 w^2 + k (k + 2 g),
    that is X + Z = 2/k + (k + 2g)/w^2. -/
theorem law {R : Type} [Lean.Grind.CommRing R] (w k g X Z Y : R)
    (here : w * Y = 1) (there : k * Z = w * Y) (swing : w * (X - Z) = (k + 2 * g) * Y) :
    w * w * k * (X + Z) = 2 * (w * w) + k * (k + 2 * g) := by grind

/-- It always ends there: what the far side keeps in all is the whole. -/
theorem sure {R : Type} [Lean.Grind.CommRing R] (w k Z Y : R)
    (here : w * Y = 1) (there : k * Z = w * Y) : k * Z = 1 := by grind

/-- With a gap D between the two (C: the other half of the coherence) a third term comes in, 4 D^2/(w^2 (k + 2g)). -/
theorem law_gap {R : Type} [Lean.Grind.CommRing R] (w k g D X Z Y C : R)
    (here : w * Y = 1) (there : k * Z = w * Y)
    (swing : w * (X - Z) = (k + 2 * g) * Y - 2 * D * C) (other : (k + 2 * g) * C + 2 * D * Y = 0) :
    (k + 2 * g) * (w * w * k * (X + Z)) = (k + 2 * g) * (2 * (w * w) + k * (k + 2 * g)) + 4 * (D * D) * k := by grind

/-- If our side keeps too (k0), the two shares add to one, so less than all ends there. -/
theorem both {R : Type} [Lean.Grind.CommRing R] (w k k0 X Z Y : R)
    (here : w * Y + k0 * X = 1) (there : k * Z = w * Y) : k * Z = 1 - k0 * X := by grind

/-- Too slow is as bad as too fast: k and 2 w^2 / k give one time. -/
theorem mirror {R : Type} [Lean.Grind.CommRing R] (w k m : R) (h : k * m = 2 * (w * w)) :
    m * (2 * (w * w) + k * k) = k * (2 * (w * w) + m * m) := by grind

/-- Nought in sum along two lines is nought along the third (Sy is the commutator), on any vector v of any space. -/
theorem third_line {V : Type} (sub : V → V → V) (zero : V) (Sx Sz Sy : V → V)
    (zz : sub zero zero = zero) (x0 : Sx zero = zero) (z0 : Sz zero = zero)
    (comm : ∀ v, Sy v = sub (Sz (Sx v)) (Sx (Sz v)))
    (v : V) (hx : Sx v = zero) (hz : Sz v = zero) : Sy v = zero := by rw [comm, hx, hz, x0, z0, zz]

/-- Two electrons, state a uu + b ud + c du + d dd. Nought along z and along x: only ud - du, the whole bit. -/
theorem two_lines (a b c d : Int) (z1 : 2 * a = 0) (z2 : 2 * d = 0) (x1 : b + c = 0) (_ : a + d = 0) :
    a = 0 ∧ d = 0 ∧ c = -b := by omega

/-- Nought along z alone: ud by itself does (a = c = d = 0), and it is a product: a d - b c = 0, nothing shared. -/
theorem one_line : ∃ a b c d : Int, 2 * a = 0 ∧ 2 * d = 0 ∧ b ≠ 0 ∧ a * d - b * c = 0 := ⟨0, 1, 0, 0, by decide⟩

/-- Two places on our side tied alike to the far one: their difference never moves and is never there. -/
theorem hidden (t x y z : Int) (hz : z = 0) (hy : y = -x) : t * z = 0 ∧ t * x + t * y = 0 := by
  subst hz; subst hy; constructor
  · simp
  · rw [Int.mul_neg]; omega
