/-
CheckOwed908.lean: the second reader's steps for OWED-908.md (item 908).  Lean 4, core only.
Numbers are whole numbers; n is the unit, so x/n is any fraction.
-/
namespace CheckOwed908

/-- The last step of my proof that weak waves trap nothing, for any closed surface, aslant or not.  At a spot: X, Y, T
are how much of the surface's six ways lies along us, outside, and in time; H is what the swing adds to their length
(at most a tenth of all), K what slopes and swing can take off (0.1062 of all).  Six ways of unit length: X + Y - T +
H = 6 n. At least two of the six lie along us: 11 X >= 20 n.  Then the growth, 0.64 X + 0.236 Y less the 6 x 0.236
which the shape's own fall-off can take, is above K. -/
theorem weak_waves_never_trap (n X Y T H K : Int) (hn : 0 < n) (len : X + Y - T + H = 6 * n)
    (swing : 10 * H ≤ X + Y + T) (two : 20 * n ≤ 11 * X)
    (waves : 10000 * K ≤ 1062 * (X + Y + T)) : 1000 * K < 640 * X + 236 * Y - 1416 * n := by omega

/-- the arrow of that proof is slower than light out to R along us and 2.7 R outside: 0.64^2 + (0.236 x 2.7)^2 < 0.9/1.1,
and what R q = 1/16 and a swing of 1/10 can do is under 0.1062: (0.1062 - 0.064)^2 x 4 x 256 > 1 + 9/11 -/
theorem slower_than_light : 11 * (6400 * 6400 + 6372 * 6372) < 9 * (10000 * 10000) ∧
    (422 * 422) * 4 * 256 * 11 > 20 * (10000 * 10000) := by decide

/-- A surface that both ways of light close on shrinks along every arrow that is slower than light; so if it grows, or
keeps its size, along one, it isn't trapped.  a, b: the arrow's two parts along the two ways of light. -/
theorem grows_so_not_trapped (a b out inn : Int) (ha : 0 < a) (hb : 0 < b) (keeps : 0 ≤ a * out + b * inn) :
    ¬ (out < 0 ∧ inn < 0) := by
  intro ⟨h1, h2⟩
  have p := Int.mul_neg_of_pos_of_neg ha h1
  have q := Int.mul_neg_of_pos_of_neg hb h2
  omega

/-- One amount more is one number; what is free is a pattern.  If two unlike bulks have the same energies and the same
amount of gravity's own motion, no rule gets the bulk back from the two. -/
theorem an_amount_isnt_a_pattern {Bulk Energies : Type} (E : Bulk → Energies) (amount : Bulk → Nat) (a b : Bulk)
    (e : E a = E b) (s : amount a = amount b) (unlike : a ≠ b) :
    ¬ ∃ back : Energies → Nat → Bulk, ∀ x, back (E x) (amount x) = x := by
  intro ⟨back, h⟩
  exact unlike (by rw [← h a, ← h b, e, s])

/-- A plane outside a face (f above nought) never falls in as fast as light: pace^2 (f + v^2) = v^2 f^2 against f^2. -/
theorem no_plane_outruns_light (f v : Int) (hf : 0 < f) : v * v < f + v * v := by omega

end CheckOwed908
