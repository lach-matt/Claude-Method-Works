/-  Other944.lean -- item 944: can another universe tie l?  Lean 4.33, core only.
    p: a universe's Planck length; l: its plane's reach; a: its walls' reach; g: the bulk's grain, one for all; d: how
    deep it lies.
    The tie of 638's shape: 2 * (p * p) * (l * a^3) = 15 * g^6.  Lengths are counted in any small unit, so whole
    numbers do. -/

/-- the tie -/
def Tie (p l a g : Nat) : Prop := 2 * (p * p) * (l * (a * a * a)) = 15 * (g * g * g * (g * g * g))

/-- the stretch: grain and walls s times longer, reaches s * s * s times: every gravity stays as it is -/
theorem stretch (s p l a g : Nat) (h : Tie p l a g) : Tie p (s * s * s * l) (s * a) (s * g) := by
  unfold Tie at *
  have e : 2 * (p * p) * (s * s * s * l * (s * a * (s * a) * (s * a)))
      = (s * s * s) * (s * s * s) * (2 * (p * p) * (l * (a * a * a))) := by grind
  have f : 15 * (s * g * (s * g) * (s * g) * (s * g * (s * g) * (s * g)))
      = (s * s * s) * (s * s * s) * (15 * (g * g * g * (g * g * g))) := by grind
  rw [e, f, h]

/-- **as many universes as you like, each its own gravity, reach, walls and depth, and any law that reads reaches and
depths only
    beside one another, walls and grain only beside one another: it allows every stretched bulk as well as this one** -/
theorem blind_family {U : Type} (Law : (U → Nat) → (U → Nat) → (U → Nat) → Nat → Prop)
    (ratios : ∀ s l d a g, Law l d a g → Law (fun u => s * s * s * l u) (fun u => s * s * s * d u)
        (fun u => s * a u) (s * g))
    (s : Nat) (p l d a : U → Nat) (g : Nat) (h : ∀ u, Tie (p u) (l u) (a u) g) (k : Law l d a g) :
    (∀ u, Tie (p u) (s * s * s * l u) (s * a u) (s * g)) ∧
      Law (fun u => s * s * s * l u) (fun u => s * s * s * d u) (fun u => s * a u) (s * g) :=
  ⟨fun u => stretch s (p u) (l u) (a u) g (h u), ratios s l d a g k⟩

/-- so ours keeps no value: another reach, the same gravities, the same law -/
theorem no_value {U : Type} (ours : U) (Law : (U → Nat) → (U → Nat) → (U → Nat) → Nat → Prop)
    (ratios : ∀ s l d a g, Law l d a g → Law (fun u => s * s * s * l u) (fun u => s * s * s * d u)
        (fun u => s * a u) (s * g))
    (p l d a : U → Nat) (g : Nat) (pos : 0 < l ours) (h : ∀ u, Tie (p u) (l u) (a u) g) (k : Law l d a g) :
    ∃ l' d' a' : U → Nat, ∃ g', l' ours ≠ l ours ∧ (∀ u, Tie (p u) (l' u) (a' u) g') ∧ Law l' d' a' g' :=
  ⟨_, _, _, _, by show 2 * 2 * 2 * l ours ≠ l ours; omega, blind_family Law ratios 2 p l d a g h k⟩

/-- **what isn't blind: one thing of theirs told in our metre** (depth = n of our reaches, and the depth known) -/
theorem known_depth (n l l' depth : Nat) (n0 : 0 < n) (h : n * l = depth) (h' : n * l' = depth) : l = l' :=
  Nat.eq_of_mul_eq_mul_left n0 (h.trans h'.symm)

/-- but one tie for two unknowns gives neither: how deep (n) and how long (l) trade against one another -/
theorem trade (n l depth : Nat) (pos : 0 < l) (h : (2 * n) * l = depth) :
    ∃ n' l', l' ≠ l ∧ n' * l' = depth := ⟨n, 2 * l, by omega, by rw [← h]; grind⟩

/-- **all ratios known and one reach known, any one: then all are known** -/
theorem one_gives_all {U : Type} (l l' r : U → Nat) (px px' : Nat) (e : ∀ u, l u = r u * px) (e' : ∀ u, l' u = r u * px')
    (v : U) (rv : 0 < r v) (same : l v = l' v) : ∀ u, l u = l' u := by
  have q : px = px' := Nat.eq_of_mul_eq_mul_left rv (by rw [← e v, ← e' v, same])
  intro u; rw [e u, e' u, q]

/-- what both kinds of rest place have in common drops out of the step between them: 653's match, and print's two free
numbers -/
theorem step_only (common high low : Int) : (common + high) - (common + low) = high - low := by omega

/-- **two flat universes in one bulk, the three walls alike in each (m * m + 3 * n * n one number), pushes m and j
unlike: then the
    walls' count is short, 6 n under m m** -/
theorem walls_alike (m j n k : Nat) (h : m * m + 3 * (n * n) = j * j + 3 * (k * k))
    (u : j * j < m * m) : 6 * n < m * m := by
  have nk : n < k := by
    rcases Nat.lt_or_ge n k with t | t
    · exact t
    · have := Nat.mul_le_mul t t; omega
  have : (n + 1) * (n + 1) ≤ k * k := Nat.mul_le_mul nk nk
  have e : (n + 1) * (n + 1) = n * n + 2 * n + 1 := by grind
  omega

/-- a square leaves 0, 1 or 4 over eight -/
theorem square_mod (a : Nat) : a * a % 8 = 0 ∨ a * a % 8 = 1 ∨ a * a % 8 = 4 := by
  have h : a % 8 < 8 := Nat.mod_lt _ (by decide)
  rw [Nat.mul_mod]
  generalize a % 8 = r at h
  have : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3 ∨ r = 4 ∨ r = 5 ∨ r = 6 ∨ r = 7 := by omega
  rcases this with t | t | t | t | t | t | t | t <;> subst t <;> decide

/-- **the third universe strikes out: with a one-step plane and any three walls in the bulk of a pixel of p steps, p
is odd** -/
theorem third_strikes (p a b c : Nat) (h : 4 * (p * p) = 1 + a * a + b * b + c * c) : p % 2 = 1 := by
  rcases Nat.mod_two_eq_zero_or_one p with t | t
  · obtain ⟨q, rfl⟩ : ∃ q, p = 2 * q := ⟨p / 2, by omega⟩
    have e : 4 * (2 * q * (2 * q)) = 8 * (2 * (q * q)) := by grind
    have := square_mod a; have := square_mod b; have := square_mod c
    omega
  · exact t

/-- along the ladder p is odd and even by turns (p * p = 1 + 3 * q * q; next p = 2 p + 3 q) -/
theorem by_turns (p q : Nat) (h : p * p = 1 + 3 * (q * q)) : (2 * p + 3 * q) % 2 = 1 - p % 2 := by
  have a := Nat.mul_mod p p 2
  have b := Nat.mul_mod q q 2
  rcases Nat.mod_two_eq_zero_or_one p with s | s <;> rcases Nat.mod_two_eq_zero_or_one q with t | t <;>
    rw [s] at a <;> rw [t] at b <;> simp at a b <;> omega

/-- a rule that comes round never leaves just one rung: with one, there is always a further one -/
theorem never_one (Stays : Nat → Prop) (round : Nat) (r0 : 0 < round) (comes : ∀ j, Stays j → Stays (j + round))
    (j : Nat) (h : Stays j) : ∃ i, j < i ∧ Stays i := ⟨j + round, by omega, comes j h⟩
