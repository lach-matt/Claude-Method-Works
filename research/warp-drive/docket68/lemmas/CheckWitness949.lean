/-  CheckWitness949.lean -- item 949, second reader of WITNESS-949.md.  Lean 4 core only, no axioms added.
    One room of 638's shape: Om = 1 + g1 x1 + g2 x2 + g3 x3, x from nought up.  A sheet A|x|^2 + B.x + C = 0 is
    straight in the
    room just if 2A = g.B.  Marks: corners q of the box with sides t1, t2, t3. -/
namespace CheckWitness949

theorem cancel (a c : Rat) (ha : a ≠ 0) (h : a * c = 0) : c = 0 := by
  rcases Rat.mul_eq_zero.mp h with e | e
  · exact absurd e ha
  · exact e

/-- six times the content of four spots -/
def vol (a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : Rat) : Rat :=
  (b1-a1)*((c2-a2)*(d3-a3)-(c3-a3)*(d2-a2)) - (b2-a2)*((c1-a1)*(d3-a3)-(c3-a3)*(d1-a1))
  + (b3-a3)*((c1-a1)*(d2-a2)-(c2-a2)*(d1-a1))

/-- **Any four corners that don't lie in one plane fix a place in the room, at any steps and any outward bend:** no
    straight sheet
    holds them all.  (hN: the corner q satisfies A|m|^2 + B.m + C = 0 with m_i = q_i t_i, q_i nought or one, so q_i^2
    = q_i.) -/
theorem four_corners_fix (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : Rat)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h1 : t1 ≠ 0) (h2 : t2 ≠ 0) (h3 : t3 ≠ 0)
    (straight : 2 * A = g1 * B1 + g2 * B2 + g3 * B3)
    (ha : a1 * (t1 * (A * t1 + B1)) + a2 * (t2 * (A * t2 + B2)) + a3 * (t3 * (A * t3 + B3)) + C = 0)
    (hb : b1 * (t1 * (A * t1 + B1)) + b2 * (t2 * (A * t2 + B2)) + b3 * (t3 * (A * t3 + B3)) + C = 0)
    (hc : c1 * (t1 * (A * t1 + B1)) + c2 * (t2 * (A * t2 + B2)) + c3 * (t3 * (A * t3 + B3)) + C = 0)
    (hd : d1 * (t1 * (A * t1 + B1)) + d2 * (t2 * (A * t2 + B2)) + d3 * (t3 * (A * t3 + B3)) + C = 0)
    (hv : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 ≠ 0) : A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 ∧ C = 0 := by
  generalize e1 : t1 * (A * t1 + B1) = p1 at *
  generalize e2 : t2 * (A * t2 + B2) = p2 at *
  generalize e3 : t3 * (A * t3 + B3) = p3 at *
  have k1 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p1 = 0 := by unfold vol; grind
  have k2 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p2 = 0 := by unfold vol; grind
  have k3 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p3 = 0 := by unfold vol; grind
  have z1 := cancel _ _ hv k1
  have z2 := cancel _ _ hv k2
  have z3 := cancel _ _ hv k3
  subst z1; subst z2; subst z3
  have y1 := cancel _ _ h1 e1
  have y2 := cancel _ _ h2 e2
  have y3 := cancel _ _ h3 e3
  have s : (2 + g1 * t1 + g2 * t2 + g3 * t3) * A = 0 := by grind
  have p : 2 + g1 * t1 + g2 * t2 + g3 * t3 ≠ 0 := by grind
  have z := cancel _ _ p s
  subst z
  refine ⟨rfl, by grind, by grind, by grind, by grind⟩

/-- **Gravity's strength with us and two marks leaves which side of the third wall:** x3 and -x3 have the same strength
    (it goes by |x3|) and the same lengths to all three. -/
theorem side_left_open (g1 g2 g3 t1 t2 x1 x2 x3 n3 : Rat) (a : Rat → Rat) (even : a (-x3) = a x3) (h : n3 = -x3) :
    1 + g1 * x1 + g2 * x2 + g3 * a n3 = 1 + g1 * x1 + g2 * x2 + g3 * a x3 ∧
    x1 * x1 + x2 * x2 + n3 * n3 = x1 * x1 + x2 * x2 + x3 * x3 ∧
    (x1 - t1) * (x1 - t1) + x2 * x2 + n3 * n3 = (x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3 ∧
    x1 * x1 + (x2 - t2) * (x2 - t2) + n3 * n3 = x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3 := by
  subst h; rw [even]; grind

/-- **By the plain law a stream of m + 1 pieces goes into one and the same of k places in k out of k^(m+1) ways:** at
    most 1 in 2^m. -/
theorem whole_is_rare (k m : Nat) (h : 2 ≤ k) : k * 2 ^ m ≤ k ^ (m + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]
  exact Nat.mul_le_mul_right k (Nat.pow_le_pow_left h m)

/-- **However long the list, a k-th of it can't be used without a word back:** L bits, a k-th here, 2/k - 1 of them. -/
theorem longer_doesnt_help (k L u : Rat) (hk : 2 ≤ k) (hL : 0 ≤ L) (h : k * u = (2 - k) * L) : u ≤ 0 := by
  by_cases q : u ≤ 0
  · exact q
  · have a : 0 < k * u := Rat.mul_pos (by grind) (by grind)
    have b : 0 ≤ (k - 2) * L := Rat.mul_nonneg (by grind) hL
    grind

end CheckWitness949

/- broken copies, each of which must be refused
--BAD theorem b1 (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : Rat)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h1 : t1 ≠ 0) (h2 : t2 ≠ 0) (h3 : t3 ≠ 0)
    (ha : a1 * (t1 * (A * t1 + B1)) + a2 * (t2 * (A * t2 + B2)) + a3 * (t3 * (A * t3 + B3)) + C = 0)
    (hb : b1 * (t1 * (A * t1 + B1)) + b2 * (t2 * (A * t2 + B2)) + b3 * (t3 * (A * t3 + B3)) + C = 0)
    (hc : c1 * (t1 * (A * t1 + B1)) + c2 * (t2 * (A * t2 + B2)) + c3 * (t3 * (A * t3 + B3)) + C = 0)
    (hd : d1 * (t1 * (A * t1 + B1)) + d2 * (t2 * (A * t2 + B2)) + d3 * (t3 * (A * t3 + B3)) + C = 0)
    (hv : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 ≠ 0) : A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 ∧ C = 0 := by
  generalize e1 : t1 * (A * t1 + B1) = p1 at *
  generalize e2 : t2 * (A * t2 + B2) = p2 at *
  generalize e3 : t3 * (A * t3 + B3) = p3 at *
  have k1 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p1 = 0 := by unfold vol; grind
  have k2 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p2 = 0 := by unfold vol; grind
  have k3 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p3 = 0 := by unfold vol; grind
  have z1 := cancel _ _ hv k1
  have z2 := cancel _ _ hv k2
  have z3 := cancel _ _ hv k3
  subst z1; subst z2; subst z3
  have y1 := cancel _ _ h1 e1
  have y2 := cancel _ _ h2 e2
  have y3 := cancel _ _ h3 e3
  have s : (2 + g1 * t1 + g2 * t2 + g3 * t3) * A = 0 := by grind
  have p : 2 + g1 * t1 + g2 * t2 + g3 * t3 ≠ 0 := by grind
  have z := cancel _ _ p s
  subst z
  refine ⟨rfl, by grind, by grind, by grind, by grind⟩
--END (any round sheet)
--BAD theorem b2 (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : Rat)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h1 : t1 ≠ 0) (h2 : t2 ≠ 0) (h3 : t3 ≠ 0)
    (straight : 2 * A = g1 * B1 + g2 * B2 + g3 * B3)
    (ha : a1 * (t1 * (A * t1 + B1)) + a2 * (t2 * (A * t2 + B2)) + a3 * (t3 * (A * t3 + B3)) + C = 0)
    (hb : b1 * (t1 * (A * t1 + B1)) + b2 * (t2 * (A * t2 + B2)) + b3 * (t3 * (A * t3 + B3)) + C = 0)
    (hc : c1 * (t1 * (A * t1 + B1)) + c2 * (t2 * (A * t2 + B2)) + c3 * (t3 * (A * t3 + B3)) + C = 0)
    (hd : d1 * (t1 * (A * t1 + B1)) + d2 * (t2 * (A * t2 + B2)) + d3 * (t3 * (A * t3 + B3)) + C = 0)
    (hv : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 = 0) : A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 ∧ C = 0 := by
  generalize e1 : t1 * (A * t1 + B1) = p1 at *
  generalize e2 : t2 * (A * t2 + B2) = p2 at *
  generalize e3 : t3 * (A * t3 + B3) = p3 at *
  have k1 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p1 = 0 := by unfold vol; grind
  have k2 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p2 = 0 := by unfold vol; grind
  have k3 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p3 = 0 := by unfold vol; grind
  have z1 := cancel _ _ hv k1
  have z2 := cancel _ _ hv k2
  have z3 := cancel _ _ hv k3
  subst z1; subst z2; subst z3
  have y1 := cancel _ _ h1 e1
  have y2 := cancel _ _ h2 e2
  have y3 := cancel _ _ h3 e3
  have s : (2 + g1 * t1 + g2 * t2 + g3 * t3) * A = 0 := by grind
  have p : 2 + g1 * t1 + g2 * t2 + g3 * t3 ≠ 0 := by grind
  have z := cancel _ _ p s
  subst z
  refine ⟨rfl, by grind, by grind, by grind, by grind⟩
--END (four corners in one plane)
--BAD theorem b3 (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 : Rat)
    (h1 : t1 ≠ 0) (h2 : t2 ≠ 0) (h3 : t3 ≠ 0)
    (straight : 2 * A = g1 * B1 + g2 * B2 + g3 * B3)
    (ha : a1 * (t1 * (A * t1 + B1)) + a2 * (t2 * (A * t2 + B2)) + a3 * (t3 * (A * t3 + B3)) + C = 0)
    (hb : b1 * (t1 * (A * t1 + B1)) + b2 * (t2 * (A * t2 + B2)) + b3 * (t3 * (A * t3 + B3)) + C = 0)
    (hc : c1 * (t1 * (A * t1 + B1)) + c2 * (t2 * (A * t2 + B2)) + c3 * (t3 * (A * t3 + B3)) + C = 0)
    (hd : d1 * (t1 * (A * t1 + B1)) + d2 * (t2 * (A * t2 + B2)) + d3 * (t3 * (A * t3 + B3)) + C = 0)
    (hv : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 ≠ 0) : A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 ∧ C = 0 := by
  generalize e1 : t1 * (A * t1 + B1) = p1 at *
  generalize e2 : t2 * (A * t2 + B2) = p2 at *
  generalize e3 : t3 * (A * t3 + B3) = p3 at *
  have k1 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p1 = 0 := by unfold vol; grind
  have k2 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p2 = 0 := by unfold vol; grind
  have k3 : vol a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3 * p3 = 0 := by unfold vol; grind
  have z1 := cancel _ _ hv k1
  have z2 := cancel _ _ hv k2
  have z3 := cancel _ _ hv k3
  subst z1; subst z2; subst z3
  have y1 := cancel _ _ h1 e1
  have y2 := cancel _ _ h2 e2
  have y3 := cancel _ _ h3 e3
  have s : (2 + g1 * t1 + g2 * t2 + g3 * t3) * A = 0 := by grind
  have p : 2 + g1 * t1 + g2 * t2 + g3 * t3 ≠ 0 := by grind
  have z := cancel _ _ p s
  subst z
  refine ⟨rfl, by grind, by grind, by grind, by grind⟩
--END (walls that pull)
--BAD theorem b4 (g1 g2 g3 t1 t2 x1 x2 x3 n3 : Rat) (a : Rat → Rat) (even : a (-x3) = -(a x3)) (h : n3 = -x3) :
    1 + g1 * x1 + g2 * x2 + g3 * a n3 = 1 + g1 * x1 + g2 * x2 + g3 * a x3 ∧
    x1 * x1 + x2 * x2 + n3 * n3 = x1 * x1 + x2 * x2 + x3 * x3 ∧
    (x1 - t1) * (x1 - t1) + x2 * x2 + n3 * n3 = (x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3 ∧
    x1 * x1 + (x2 - t2) * (x2 - t2) + n3 * n3 = x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3 := by
  subst h; rw [even]; grind
--END (a strength that knows the side)
--BAD theorem b5 (k m : Nat) (h : 2 ≤ k) : k * 3 ^ m ≤ k ^ (m + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]
  exact Nat.mul_le_mul_right k (Nat.pow_le_pow_left h m)
--END (one in three)
--BAD theorem b6 (k L u : Rat) (hk : 1 ≤ k) (hL : 0 ≤ L) (h : k * u = (2 - k) * L) : u ≤ 0 := by
  by_cases q : u ≤ 0
  · exact q
  · have a : 0 < k * u := Rat.mul_pos (by grind) (by grind)
    have b : 0 ≤ (k - 2) * L := Rat.mul_nonneg (by grind) hL
    grind
--END (one place alone)
-/
