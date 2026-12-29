/- CheckStand36.lean: second reading of STAND36-983 (R1).  Lean 4, core only.  Whole numbers, or rational. -/
namespace CheckStand36

/-- Each further way gives four parts that join it to our four, whatever the number n of further ways (all counts
doubled). -/
theorem four_a_way (n : Nat) : (4 + n) * (5 + n) = 20 + n * (n + 1) + 2 * (4 * n) := by grind

/-- A step in size by p/q makes p²/q² rooms of one for any number n of hidden ways (the room weighs pace^-(n+2), the ways
    stretch n-fold).  A room with an end, not nought, allows only p = q. -/
theorem room_any_ways (n p q r : Nat) (hr : 0 < r) (hq : 0 < q) (hp : 0 < p)
    (h : p ^ (n + 2) * q ^ n * r = q ^ (n + 2) * p ^ n * r) : p = q := by
  have e := Nat.eq_of_mul_eq_mul_right hr h
  have a : p ^ n * q ^ n * (p * p) = p ^ n * q ^ n * (q * q) := by grind
  have pos : 0 < p ^ n * q ^ n := Nat.mul_pos (Nat.pow_pos hp) (Nat.pow_pos hq)
  have s := Nat.eq_of_mul_eq_mul_left pos a
  rcases Nat.lt_trichotomy p q with k | k | k
  · have := Nat.mul_lt_mul'' k k; omega
  · exact k
  · have := Nat.mul_lt_mul'' k k; omega

/-- What rises by the same step c > 0 each turn passes every mark: so no move that keeps a room with an end can tip or
run
    off, for such a move comes back near its start again and again. -/
theorem passes_every_mark (f : Nat → Int) (c : Int) (hc : 0 < c) (up : ∀ n, f (n + 1) = f n + c) (B : Int) :
    ∃ n, B < f n := by
  have all : ∀ n : Nat, f n = f 0 + n * c := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [up, ih]; grind
  refine ⟨(B - f 0).toNat + 1, ?_⟩
  rw [all]
  have h1 : (B - f 0) ≤ ((B - f 0).toNat : Int) := Int.self_le_toNat _
  have h2 : (((B - f 0).toNat + 1 : Nat) : Int) * 1 ≤ (((B - f 0).toNat + 1 : Nat) : Int) * c :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  have h3 : (((B - f 0).toNat + 1 : Nat) : Int) = ((B - f 0).toNat : Int) + 1 := by simp
  omega

/-- One curve meets our plane at t = 0 and at t = 2 s, wherever its middle s lies: leaving, and coming up. -/
theorem one_curve_twice (s b L : Rat) (h : (0 - s) ^ 2 + b = L ^ 2) : (2 * s - s) ^ 2 + b = L ^ 2 := by grind

/-- Thrown and not caught: the n-th landing is n gains earlier, so no two landings are one: the track never closes. -/
theorem never_closes (g : Int) (hg : 0 < g) (n k : Nat) (h : -(n * g) = -(k * g)) : n = k := by
  have e : (n : Int) * g = k * g := by omega
  have := Int.eq_of_mul_eq_mul_right (by omega : g ≠ 0) e
  omega

/-- On a ring a wave that is home as itself after a round that shifts it by g has to repeat for ever: one that is
nought from
    some moment on is nought always. -/
theorem no_loose_packet (w : Int → Int) (g M : Int) (hg : 0 < g) (home : ∀ t, w (t + g) = w t)
    (ends : ∀ t, M < t → w t = 0) :
    ∀ t, w t = 0 := by
  intro t
  have all : ∀ n : Nat, w (t + n * g) = w t := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have e : t + ((n + 1 : Nat) : Int) * g = (t + n * g) + g := by grind
      rw [e, home, ih]
  obtain ⟨n, hn⟩ := passes_every_mark (fun n => t + n * g) g hg (by intro n; grind) M
  rw [← all n]; exact ends _ hn

/-- With no shift the bar is gone: in the bare bulk every wave is home. -/
theorem bare_bulk_no_bar : ∃ w : Int → Int, (∀ t, w (t + 0) = w t) ∧ (∀ t, 0 < t → w t = 0) ∧ w 0 ≠ 0 :=
  ⟨fun t => if t = 0 then 1 else 0, by intro t; simp, by intro t h; simp; omega, by decide⟩

/-- the counts -/
theorem counts : 8 * 9 / 2 = 36 ∧ 10 + 4 * 5 / 2 = 20 ∧ 36 - 20 = 4 * 4 ∧ 10 + 4 = 14 ∧ 24 + 14 + 9 + 4 = 51 := by decide

end CheckStand36
