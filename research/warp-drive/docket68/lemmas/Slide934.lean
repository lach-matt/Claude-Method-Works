/- Slide934.lean -- item 934, the law.  Lean 4 core only, no library beyond it.
   Numbers are whole numbers in some unit small enough; P stands for our Planck length squared, l for our plane's reach,
   a3 for the walls' reach cubed, T for the tie's fixed side (15 l8^6 or l5^3), K for the bulk's pull,
   p for one over l squared, w for one over a squared. -/

/-- l alone, longer s times: the Planck length squared is s times less, and the tie stays. -/
theorem tie_l (P l a3 s : Nat) : (s * P) * (2 * l * a3) = P * (2 * (s * l) * a3) := by
  simp [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]

/-- the walls in step with l: the Planck length squared goes as the fourth power. -/
theorem tie_step (P l a s : Nat) :
    (s * s * s * s * P) * (2 * l * (a * a * a)) = P * (2 * (s * l) * ((s * a) * (s * a) * (s * a))) := by
  simp [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]

/-- with one tie the two slide opposite ways. -/
theorem opposite (P P' l l' T : Nat) (h1 : P * l = T) (h2 : P' * l' = T) (hl : l < l') (hp : 0 < P') : P' < P := by
  rcases Nat.lt_or_ge P' P with h | h
  · exact h
  · exfalso
    have a : P * l ≤ P' * l := Nat.mul_le_mul_right l h
    have b : P' * l < P' * l' := Nat.mul_lt_mul_of_pos_left hl hp
    omega

/-- a given pull: what the walls lose, our plane gains, three for one; nothing damps it. -/
theorem remainder (K p p' w w' : Int) (h : K = p + 3 * w) (h' : K = p' + 3 * w') : p' - p = 3 * (w - w') := by
  omega

/-- flat by law: the pull follows the pushes. Then the walls may move as they like, our reach stays and our sky is
flat. -/
theorem follows (p w' K' : Int) (h : K' = p + 3 * w') : p + 3 * w' - K' = 0 := by
  omega

/-- our push alone: every bit of its slide bends our sky. -/
theorem alone (K p w d : Int) (h : K = p + 3 * w) : (p + d) + 3 * w - K = d := by
  omega

/-- read at any distance: strength times depth met is one number; the farther, the weaker, so the deeper. -/
theorem looked (G D : Nat → Nat) (T r r' : Nat) (h : ∀ x, G x * D x = T) (hw : G r' ≤ G r)
    (hg : 0 < G r') : D r ≤ D r' := by
  rcases Nat.lt_or_ge (D r') (D r) with k | k
  · exfalso
    have a : G r' * D r' < G r' * D r := Nat.mul_lt_mul_of_pos_left k hg
    have b : G r' * D r ≤ G r * D r := Nat.mul_le_mul_right (D r) hw
    have c := h r
    have d := h r'
    omega
  · exact k

/-- atoms that follow the Planck length hide the slide of gravity's strength. -/
theorem hidden (m2 P s : Nat) : (s * m2) * P = m2 * (s * P) := by
  simp [Nat.mul_comm, Nat.mul_left_comm]

/-- from spot to spot along a cell, no charge between: the number stays as it is. -/
inductive Even : Int → List Int → Prop
  | nil (q : Int) : Even q []
  | cons (q b : Int) (t : List Int) : b = q → Even b t → Even q (b :: t)

/-- 729: such a number is one number in all of the cell, at every place and time. -/
theorem kept (cell : List Int) : ∀ q0, Even q0 cell → ∀ q ∈ cell, q = q0 := by
  induction cell with
  | nil => intro _ _ q hq; cases hq
  | cons b t ih =>
    intro q0 h q hq
    cases h with
    | cons _ _ _ hb ht =>
      cases hq with
      | head => exact hb
      | tail _ hq => rw [ih b ht q hq, hb]
