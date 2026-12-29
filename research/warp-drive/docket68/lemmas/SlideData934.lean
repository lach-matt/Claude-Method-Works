/- Item 934: the tie between the depth l, gravity's strength G and the Planck length's square P (light's speed 1, h
the quantum).
   Whole numbers stand for amounts counted in one fixed small unit; every line holds in any such unit. Lean 4 core
   only. -/
/-- depth times the Planck length's square is one number, the bulk's own -/
theorem tie (G5 l G h P : Nat) (h1 : G * l = G5) (h2 : P = h * G) : P * l = h * G5 := by
  subst h2; rw [Nat.mul_assoc, h1]
/-- then and now under one bulk: P l is the same, so if one goes up the other comes down -/
theorem opposite (G5 l1 G1 l2 G2 h : Nat) (h1 : G1 * l1 = G5) (h2 : G2 * l2 = G5) : (h * G1) * l1 = (h * G2) * l2 := by
  rw [Nat.mul_assoc, Nat.mul_assoc, h1, h2]
/-- G then is n/d of G now: the depth then is d/n of the depth now -/
theorem depth_then (G5 l1 G1 l2 G2 n d : Nat) (h1 : G1 * l1 = G5) (h2 : G2 * l2 = G5) (hr : d * G1 = n * G2)
    (hp : 0 < G2) : n * l1 = d * l2 := by
  have e : G2 * (n * l1) = G2 * (d * l2) := by
    calc G2 * (n * l1) = (n * G2) * l1 := by rw [← Nat.mul_assoc, Nat.mul_comm G2 n]
      _ = (d * G1) * l1 := by rw [hr]
      _ = d * (G1 * l1) := Nat.mul_assoc _ _ _
      _ = d * (G2 * l2) := by rw [h1, h2]
      _ = G2 * (d * l2) := by rw [← Nat.mul_assoc, Nat.mul_comm d G2, Nat.mul_assoc]
  exact Nat.eq_of_mul_eq_mul_left hp e
/-- a stronger G then means a shorter depth then -/
theorem stronger_shorter (G5 l1 G1 l2 G2 : Nat) (h1 : G1 * l1 = G5) (h2 : G2 * l2 = G5) (hs : G2 < G1) (hl : 0 < l1)
    : l1 < l2 := by
  apply Nat.lt_of_not_le; intro hle
  have a : G2 * l2 ≤ G2 * l1 := Nat.mul_le_mul_left G2 hle
  have b : G2 * l1 < G1 * l1 := Nat.mul_lt_mul_of_pos_right hs hl
  rw [h2] at a; rw [h1] at b; exact absurd (Nat.lt_of_le_of_lt a b) (Nat.lt_irrefl _)
/-- the other road: every length of the bulk and the Planck length s times as long, atoms not: the two go together -/
theorem together (l p s : Nat) : (s * l) * p = (s * p) * l := by
  rw [Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm l p]
/-- and if atoms stretch too, the Planck length counted in atoms' lengths is what it was: nothing can be seen -/
theorem unseen (p a s q : Nat) (h : p = q * a) : s * p = q * (s * a) := by
  subst h; rw [← Nat.mul_assoc, Nat.mul_comm s q, Nat.mul_assoc]
/-- a slide that is even in time and has gone x in the sky's whole age T goes x t in a time t, times 1/T -/
theorem even_slide (x T t r : Nat) (h : r * T = x) : (r * t) * T = x * t := by
  subst h; rw [Nat.mul_assoc, Nat.mul_comm t T, ← Nat.mul_assoc]
