/-  Length942.lean -- item 942 (2).  Lean 4.33, core only.
    p: our Planck length; l: our plane's reach; a: a wall's reach; g: the bulk's grain (l8).
    The tie of 638's shape: 2 * (p * p) * (l * a^3) = 15 * g^6.  Lengths are counted in any small unit, so whole
    numbers do. -/

/-- the tie -/
def Tie (p l a g : Nat) : Prop := 2 * (p * p) * (l * (a * a * a)) = 15 * (g * g * g * (g * g * g))

/-- **the stretch**: grain and walls s times longer, our reach s * s * s times: our gravity stays as it is -/
theorem stretch (s p l a g : Nat) (h : Tie p l a g) : Tie p (s * s * s * l) (s * a) (s * g) := by
  unfold Tie at *
  have e : 2 * (p * p) * (s * s * s * l * (s * a * (s * a) * (s * a)))
      = (s * s * s) * (s * s * s) * (2 * (p * p) * (l * (a * a * a))) := by grind
  have f : 15 * (s * g * (s * g) * (s * g) * (s * g * (s * g) * (s * g)))
      = (s * s * s) * (s * s * s) * (15 * (g * g * g * (g * g * g))) := by grind
  rw [e, f, h]

/-- **a law that speaks of the bulk by itself is blind to l**: if it reads walls and grain only beside one another,
    it and our gravity allow every stretched reach as well as this one -/
theorem blind (Law : Nat → Nat → Prop) (own : ∀ s a g, Law a g → Law (s * a) (s * g))
    (s p l a g : Nat) (h : Tie p l a g) (k : Law a g) :
    Tie p (s * s * s * l) (s * a) (s * g) ∧ Law (s * a) (s * g) :=
  ⟨stretch s p l a g h, own s a g k⟩

/-- so it never fixes l: two reaches that differ, one gravity, one law kept -/
theorem no_value (Law : Nat → Nat → Prop) (own : ∀ s a g, Law a g → Law (s * a) (s * g))
    (p l a g : Nat) (pos : 0 < l) (h : Tie p l a g) (k : Law a g) :
    ∃ l' a' g', l' ≠ l ∧ Tie p l' a' g' ∧ Law a' g' :=
  ⟨2 * 2 * 2 * l, 2 * a, 2 * g, by omega, blind Law own 2 p l a g h k⟩

/-- **what would fix it**: how many times a wall's reach goes into ours (n), and the wall's own length in grains (k) -/
theorem fixed_by_two (p l a g l' a' g' n k : Nat) (gp : 0 < g) (gp' : 0 < g') (h : Tie p l a g) (h' : Tie p l' a' g')
    (e : l = n * a) (e' : l' = n * a') (w : a = k * g) (w' : a' = k * g') : g = g' ∧ l = l' := by
  subst e e' w w'
  unfold Tie at h h'
  have x : (g * g * g * g) * (2 * (p * p) * (n * k * (k * k * k))) = (g * g * g * g) * (15 * (g * g)) := by grind
  have y : (g' * g' * g' * g') * (2 * (p * p) * (n * k * (k * k * k))) = (g' * g' * g' * g') * (15 * (g' * g')) := by
    grind
  have q : 0 < g * g * g * g := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos gp gp) gp) gp
  have q' : 0 < g' * g' * g' * g' := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos gp' gp') gp') gp'
  have x1 := Nat.eq_of_mul_eq_mul_left q x
  have y1 := Nat.eq_of_mul_eq_mul_left q' y
  have z : g * g = g' * g' := by omega
  have r : g = g' := by
    rcases Nat.lt_trichotomy g g' with t | t | t
    · have := Nat.mul_lt_mul_of_lt_of_lt t t; omega
    · exact t
    · have := Nat.mul_lt_mul_of_lt_of_lt t t; omega
  subst r
  exact ⟨rfl, rfl⟩

/-- the ladder of whole counts: one rung gives the next (p * p = 1 + 3 * q * q) -/
theorem rung (p q : Nat) (h : p * p = 1 + 3 * (q * q)) :
    (2 * p + 3 * q) * (2 * p + 3 * q) = 1 + 3 * ((p + 2 * q) * (p + 2 * q)) := by grind

/-- the grown way's first hole (r) and our plane's thickness (t) both go as the root of l: their ratio has no l in it -/
theorem first_hole (r t l r' t' l' c d : Nat) (h1 : r * r = c * l) (h2 : t * t = d * l) (h3 : r' * r' = c * l')
    (h4 : t' * t' = d * l') : (r * r) * (t' * t') = (r' * r') * (t * t) := by
  rw [h1, h2, h3, h4]; grind

/-- a floor over a roof leaves no l: two "ifs" that say so can't both hold -/
theorem clash (l floor roof : Nat) (h : roof < floor) (f : floor ≤ l) (r : l ≤ roof) : False := by omega
