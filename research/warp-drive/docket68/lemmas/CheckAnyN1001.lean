/- CheckAnyN1001.lean (second reading of item 1001).  Lean 4 core only.
   Units as in AnyN1001.lean: a small empty hole at rest has  N * g5 = r^3  and  E * g5 = r^2,
   g5 the bulk's own five-way gravity, which is the same at every place of one bulk. -/

/-- alike cubes, alike widths -/
theorem cube_fixes_width (r r' : Nat) (h : r ^ 3 = r' ^ 3) : r = r' := by
  rcases Nat.lt_trichotomy r r' with l | e | l
  · exact absurd h (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by decide)))
  · exact e
  · exact absurd h.symm (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by decide)))

/-- one bulk, one five-way gravity: a small hole of N bits is as wide and as heavy at every n -/
theorem small_hole_same_everywhere (N g r r' E E' : Nat) (hg : 0 < g)
    (a : N * g = r ^ 3) (a' : N * g = r' ^ 3) (b : E * g = r ^ 2) (b' : E' * g = r' ^ 2) :
    r = r' ∧ E = E' := by
  have hr := cube_fixes_width r r' (a.symm.trans a')
  subst hr
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right hg (b.trans b'.symm)⟩

/-- so "x times as wide", said of a small hole of N bits at n, holds only where x is 1 -/
theorem x_times_as_wide_only_at_one (N g r x : Nat) (hr : 0 < r)
    (a : N * g = r ^ 3) (a' : N * g = (x * r) ^ 3) : x = 1 := by
  have h := cube_fixes_width r (x * r) (a.symm.trans a')
  exact Nat.eq_of_mul_eq_mul_right hr (by omega)

/-- the face as wide for both, the weight told in n's far sky (x * E' = E): the product is ours over x -/
theorem product_told_in_the_far_sky (r E E' x : Nat) (h : x * E' = E) : x * (r * E') = r * E := by
  rw [← h, Nat.mul_left_comm]

/-- light at 1.5 and an electron at 1.6 of ours: each alone keeps hydrogen, together they lose it (tenths of a keV) -/
theorem each_alone_not_together :
    let split := 12933; let share := 10000; let e := 5110
    (split * 10 > e * 16) ∧ (split * 10 - share * 5 > e * 10) ∧ ¬ (split * 10 - share * 5 > e * 16) := by decide

/-- a shape in n's own atom lengths: with a * m * q = h the drive h/(m a a) and the pull q/a are one number -/
theorem one_ruler_for_drive_and_pull (a m q h : Nat) (d : a * m * q = h) : h * a = q * (m * a * a) := by
  rw [← d]; simp only [Nat.mul_comm, Nat.mul_left_comm]

/-- both planes in one hole: a pace within w of ours means gravity within 2w + w*w (parts of a whole u) -/
theorem gravity_there_is_ours (u w x : Nat) (h : x ≤ u + w) : x * x ≤ u * u + 2 * (u * w) + w * w := by
  have := Nat.mul_le_mul h h
  have e : (u + w) * (u + w) = u * u + 2 * (u * w) + w * w := by grind
  omega
