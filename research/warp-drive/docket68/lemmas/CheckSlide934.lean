/- CheckSlide934.lean -- item 934, second reader B.  Lean 4 core only.  Whole numbers in some small unit.
   P our push, W what weighs on our plane, p its pressure, K the bulk's pull, u one over l squared, w one over a
   squared. -/

/-- "strength times depth met is one number" holds for ANY strength whatever, once the depth is named so: it is a
name, no law. -/
theorem any_strength_has_such_a_depth (G : Nat → Nat) (T : Nat) (h : ∀ r, G r ∣ T)
    : ∃ D : Nat → Nat, ∀ r, G r * D r = T :=
  ⟨fun r => T / G r, fun r => Nat.mul_div_cancel' (h r)⟩

/-- the law behind it: what flows from layer to layer of the depth adds to nought, however many layers, if nothing
leaves at the ends. -/
def total (j : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => total j n + (j (n + 1) - j n)

theorem nothing_is_lost (j : Nat → Int) (n : Nat) : total j n = j n - j 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih]; omega

theorem lines_kept (j : Nat → Int) (n : Nat) (h0 : j 0 = 0) (hn : j n = 0) : total j n = 0 := by
  rw [nothing_is_lost, h0, hn]; rfl

/-- how our plane turns (three times it, over P): along our three ways and along time.  Ts, Tt: its stress; S their
sum. -/
theorem turn_space (P W p Ts Tt S k : Int) (hs : Ts = p - P) (ht : Tt = -(P + W)) (hS : S = Tt + 3 * Ts)
    (hk : k = 3 * Ts - S) :
    k = P + W := by omega

theorem turn_time (P W p Ts Tt S k : Int) (hs : Ts = p - P) (ht : Tt = -(P + W)) (hS : S = Tt + 3 * Ts)
    (hk : k = 3 * Tt - S) :
    k = P - 2 * W - 3 * p := by omega

/-- hot sky that weighs as much as our push: twice as sharp along our three ways, twice as sharp the other way along
time. -/
theorem first_moments (P W p : Int) (h : W = P) (hot : W = 3 * p) :
    P + W = 2 * P ∧ P - 2 * W - 3 * p = -(2 * P) := by omega

/-- pull and pushes kept: l is kept. -/
theorem all_kept (K K' u u' w w' : Int) (h : K = u + 3 * w) (h' : K' = u' + 3 * w') (hK : K' = K) (hw : w' = w)
    : u' = u := by omega

/-- a wall that slips while l stays and the sky stays flat needs a pull that changes. -/
theorem a_slip_needs_another_pull (K K' u w w' : Int) (h : K = u + 3 * w) (h' : K' = u + 3 * w')
    (hs : w' ≠ w) : K' ≠ K := by omega

/-- in one bulk: the longer the Planck length, the shorter l, wherever, whenever or however near the two are read. -/
theorem opposite (q l q' l' T : Nat) (h : q * l = T) (h' : q' * l' = T) (hq : q < q') (hl : 0 < l) : l' < l := by
  rcases Nat.lt_or_ge l' l with k | k
  · exact k
  · exfalso
    have a : q * l < q' * l := Nat.mul_lt_mul_of_pos_right hq hl
    have b : q' * l ≤ q' * l' := Nat.mul_le_mul_left q' k
    omega
