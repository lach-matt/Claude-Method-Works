/- Check968FK.lean: item 968, second reader FK. Lean 4 core, nothing left open. -/

/-- F, L003 and MB. e b: what our plane and the lines weigh together at b times the field. If the pull across is never
    a push, e grows no faster than b. If the lines can't be squeezed under some width, e grows at least as b². Both can't
    be: so every filling that keeps light a least reach has a most, whatever else it does. -/
theorem most_exists (e : Nat → Nat) (squeeze : ∀ b, b * b ≤ e b) (never_a_push : ∀ b, 1 ≤ b → e b ≤ b * e 1) :
    False := by
  have h1 := squeeze (e 1 + 1)
  have h2 := never_a_push (e 1 + 1) (by omega)
  have h3 : (e 1 + 1) * (e 1 + 1) ≤ (e 1 + 1) * e 1 := Nat.le_trans h1 h2
  have h4 := Nat.le_of_mul_le_mul_left h3 (Nat.succ_pos _)
  omega

/-- F, one place of rest. A lone copy can't be nought on one side and one on the other (theirs). A pair whose partners
    change places in the turn can: here is one, and the two together come home as they were. -/
theorem pair_may (turn : Int) (ht : turn = 1) : ∃ D E : Int → Int, (∀ u, D (u + turn) = E u) ∧ (∀ u, E (u + turn) = D u)
    ∧ D 0 = 0 ∧ D (0 + turn) = 1 := by
  subst ht
  refine ⟨fun u => u % 2, fun u => (u + 1) % 2, ?_, ?_, ?_, ?_⟩
  · intro u; rfl
  · intro u; show (u + 1 + 1) % 2 = u % 2; omega
  · decide
  · decide

/-- K, L042. Two new uncharged kinds never close the sums, in steps as fine as you like (one step is 1/n) -/
theorem two_never (x y n : Int) (hn : 0 < n) (s : x + y = 3 * n)
    (c : x * x * x + y * y * y = 3 * (n * n * n)) : False := by
  have e : y = 3 * n - x := by omega
  subst e
  have i : x * x * x + (3 * n - x) * (3 * n - x) * (3 * n - x) - 3 * (n * n * n)
      = n * (3 * ((3 * x) * (x - 3 * n)) + 24 * (n * n)) := by grind
  have z : n * (3 * ((3 * x) * (x - 3 * n)) + 24 * (n * n)) = 0 := by rw [← i, c]; omega
  have w : 3 * ((3 * x) * (x - 3 * n)) + 24 * (n * n) = 0 := by
    rcases Int.mul_eq_zero.mp z with a | a
    · omega
    · exact a
  have k : 4 * (3 * ((3 * x) * (x - 3 * n)) + 24 * (n * n)) = 9 * ((2 * x - 3 * n) * (2 * x - 3 * n)) +
    15 * (n * n) := by grind
  have p : 0 < n * n := Int.mul_pos hn hn
  have q : 0 ≤ (2 * x - 3 * n) * (2 * x - 3 * n) := by
    rcases Int.le_total 0 (2 * x - 3 * n) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

/-- K, L042. Like sides pay evenly by a plain mirror (levels k and −k) and by one that turns the light's sign as well -/
theorem like_sides_even (k : Int) : k - (-k) ≠ 3 ∧ k * 1 - k * (-1) ≠ 3 := by omega

/-- K, statement 3. The mark of charge (in quarters), half turns and heavies -/
def mark (q f b : Int) : Int := q + 2 * f + 2 * b

/-- A single piece of −½ without spin is marked: "a single piece they never keep" needs a piece with half a turn -/
theorem spinless_half_marked : mark (-2) 0 0 % 4 ≠ 0 := by decide

/-- Two of −¼ have just the charge, half turns and heavies of an electron there and one kind without a charge. So where
    the muon's neutrino has none and is light (the page's own one way with a hand missing), they aren't kept -/
theorem two_quarters_can_end : ((-1) + (-1), 1 + 1, 0 + 0) = ((-2) + 0, 1 + 1, (0 : Int) + 0) ∧
    ((-2 : Int) + 0, (1 : Int) + 1, (0 : Int) + 0) = (-2, 2, 0) := by
  decide

#print axioms most_exists
#print axioms pair_may
#print axioms two_never
