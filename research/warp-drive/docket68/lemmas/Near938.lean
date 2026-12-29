/- Near938: four steps of NEAR-938.md, core Lean 4 only.
   window : a gap D(t) = D0 + v t + g t^2 that stays between 0 and H over a time 2m has g m^2 <= H (a = g m^2, b = v m).
            With g = 2/L this is: no start stays longer than 2 sqrt(H L / 2).
   bend   : in units of the bulk's bend a half plane at rest has 1 + a'' outside with a'' = -2, and a jump of 1; so -2
            is left on the strip's side: thrown out with 2 c^2/l.
   rim    : slope that the rim gains as it goes out by one, for l lobes, times R (lens: l - 1; wedge: l + 2).
            The lens falls round (l = 0) only; the wedge in no way. -/
theorem window (D0 a b H : Int) (h0 : D0 ≤ H) (h1 : 0 ≤ D0 + b + a) (h2 : D0 + 2 * b + 4 * a ≤ H) :
    a ≤ H := by omega

theorem window_tight (H : Int)
    : ∃ D0 a b : Int, D0 ≤ H ∧ 0 ≤ D0 + b + a ∧ D0 + 2 * b + 4 * a ≤ H ∧ 0 ≤ D0 ∧ a = H ∨ H < 0 := by
  by_cases h : 0 ≤ H
  · exact ⟨H, H, -2 * H, Or.inl (by omega)⟩
  · exact ⟨0, 0, 0, Or.inr (by omega)⟩

theorem bend (acc out strip : Int) (h1 : acc = -2) (h2 : out = 1 + acc) (h3 : out - strip = 1) : strip = -2 := by omega

theorem lens_falls_round_only (l : Int) (h : 0 ≤ l) : l - 1 < 0 ↔ l = 0 := by omega

theorem wedge_holds (l : Int) (h : 0 ≤ l) : 0 < l + 2 := by omega

/- lines : a law under which the hole's count (in less out) is kept can't turn "in only" into "in here, out there". -/
theorem lines (P in1 out1 in2 out2 : Int) (keep : in1 - out1 = in2 - out2) (h1 : in1 = P) (h2 : out1 = 0)
    (h3 : in2 = P) (h4 : out2 = P) : P = 0 := by omega
