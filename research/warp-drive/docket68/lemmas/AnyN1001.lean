/- AnyN1001.lean (item 1001).  Lean 4 core only.
   Units: a hole's constants of its number of directions are put into the units of N and E.
   r its width, g the strength of gravity where it stands, N its bits, E its weight.
   In D = k+3 directions an empty hole at rest has  N * g = r^(k+1)  and  E * g = r^k.  -/

/-- gravity drops out: bits are width times weight, for any gravity, in any number of directions -/
theorem bits_are_width_times_weight (N E r g k : Nat) (hg : 0 < g)
    (hN : N * g = r ^ (k + 1)) (hE : E * g = r ^ k) : N = r * E := by
  apply Nat.eq_of_mul_eq_mul_right hg
  rw [hN, Nat.pow_succ, ← hE, Nat.mul_comm r E, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm g r]

/-- bits and width alike: then gravity is alike -/
theorem bits_and_width_fix_gravity (N r g g' k : Nat) (hN : 0 < N)
    (h : N * g = r ^ (k + 1)) (h' : N * g' = r ^ (k + 1)) : g = g' :=
  Nat.eq_of_mul_eq_mul_left hN (h.trans h'.symm)

/-- bits and weight alike: then the width is, and so gravity -/
theorem bits_and_weight_fix_gravity (N E r r' g g' k : Nat) (hg : 0 < g) (hg' : 0 < g') (hE : 0 < E)
    (a : N * g = r ^ (k + 1)) (b : E * g = r ^ k) (a' : N * g' = r' ^ (k + 1)) (b' : E * g' = r' ^ k) :
    r = r' ∧ g = g' := by
  have h1 := bits_are_width_times_weight N E r g k hg a b
  have h2 := bits_are_width_times_weight N E r' g' k hg' a' b'
  have hr : r = r' := Nat.eq_of_mul_eq_mul_right hE (h1.symm.trans h2)
  subst hr
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left hE (b.trans b'.symm)⟩

/-- width and weight alike: then gravity is, and so the bits -/
theorem width_and_weight_fix_gravity (E r g g' k : Nat) (hE : 0 < E)
    (b : E * g = r ^ k) (b' : E * g' = r ^ k) : g = g' :=
  Nat.eq_of_mul_eq_mul_left hE (b.trans b'.symm)

/-- one hole by another ruler: every length x times as long, gravity x^(D-2) times: the same bits -/
theorem same_bits_by_any_ruler (N r g x k : Nat) (h : N * g = r ^ (k + 1)) :
    N * (x ^ (k + 1) * g) = (x * r) ^ (k + 1) := by
  rw [Nat.mul_pow, ← h, Nat.mul_left_comm]

/-- ... and it weighs one over x times as much by it -/
theorem weight_by_any_ruler (E E' r g x k : Nat) (hg : 0 < g) (hx : 0 < x)
    (b : E * g = r ^ k) (b' : E' * (x ^ (k + 1) * g) = (x * r) ^ k) : x * E' = E := by
  have hp : 0 < x ^ k * g := Nat.mul_pos (Nat.pow_pos hx) hg
  apply Nat.eq_of_mul_eq_mul_right hp
  have e1 : x * E' * (x ^ k * g) = E' * (x ^ (k + 1) * g) := by
    rw [Nat.pow_succ]; simp only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
  have e2 : E * (x ^ k * g) = x ^ k * (E * g) := by
    simp only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
  rw [e1, b', e2, b, Nat.mul_pow]

/-- gravities held apart, the shape (so the width) running on: stronger gravity has room for fewer bits -/
theorem smooth_join_loses_bits (A N N' g g' : Nat) (hA : 0 < A) (h : N * g = A) (h' : N' * g' = A)
    (hs : g < g') : N' < N := by
  have hN' : 0 < N' := by
    rcases Nat.eq_zero_or_pos N' with z | p
    · subst z; simp at h'; omega
    · exact p
  rcases Nat.lt_or_ge N' N with l | l
  · exact l
  · have : N * g < N' * g' := Nat.lt_of_le_of_lt (Nat.mul_le_mul_right g l) (Nat.mul_lt_mul_of_pos_left hs hN')
    omega

/-- what a sky can hold: 2m = r(1 - r^2/L^2); u = r^2, q = L^2.  So 27 m^2 <= L^2, one only at L^2 = 3 r^2 -/
theorem sky_room (u q : Int) (hu : 0 ≤ u) (hq : u ≤ q) : 27 * u * (q - u) * (q - u) ≤ 4 * q * q * q := by
  have e : 4 * q * q * q - 27 * u * (q - u) * (q - u) = (4 * q - 3 * u) * ((q - 3 * u) * (q - 3 * u)) := by grind
  have h1 : 0 ≤ 4 * q - 3 * u := by omega
  have h2 : 0 ≤ (q - 3 * u) * (q - 3 * u) := by
    rcases Int.le_total 0 (q - 3 * u) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have h3 := Int.mul_nonneg h1 h2
  omega

/-- on one wave n's ruler goes for its sky and for the hole alike: as wide beside the hole as ours is -/
theorem sky_over_hole_is_one (L r x c : Nat) (h : c * r ≤ L) : c * (x * r) ≤ x * L := by
  rw [Nat.mul_left_comm]; exact Nat.mul_le_mul_left x h

/-- "just E" can hold at one reading of E at the most: two n's that read it unlike can't both use just that -/
theorem just_E_at_one_reading (E x x' need : Nat) (hn : 0 < need) (h : x * need = E) (h' : x' * need = E) :
    x = x' := Nat.eq_of_mul_eq_mul_right hn (h.trans h'.symm)
