/-! PositionLaw1047.lean -- item 1047, R2: the finite algebra of the law of gravity at a position. Lean 4 core only, no axiom of ours.
    Numbers are fractions (Rat). `w`: how strongly gravity's wave answers at a plane (what turns light); `s`: how a whole even sky's
    growth answers to its matter; both in one unit. Not in Lean: that the bulk's law gives these two, and every number of nature. -/
namespace PositionLaw1047

/-- How hard two bodies far apart draw each other, on a plane that nothing holds. -/
def body (w s : Rat) : Rat := (4 * w - s) / 3
/-- Space's bend over clocks' bend. Einstein's law has 1. -/
def space (w s : Rat) : Rat := (2 * w + s) / (4 * w - s)

/-- Three readings, one tie: bodies three times, and the sky once, make the wave four times. -/
theorem tie (w s : Rat) : 3 * body w s + s = 4 * w := by unfold body; grind

/-- Bodies and light agree just when the two strengths are one. So Einstein's law needs w = s. -/
theorem einstein_iff (w s : Rat) : body w s = w ↔ s = w := by unfold body; constructor <;> intro h <;> grind

/-- Light is turned by the wave's strength alone. -/
theorem light_reads_the_wave (w s : Rat) (h : 4 * w - s ≠ 0) : (1 + space w s) / 2 * body w s = w := by unfold space body; grind

/-- What we measure of light and of bodies foretells the sky's answer. -/
theorem sky_foretold (w s : Rat) (h : body w s ≠ 0) : s / body w s = 4 * (w / body w s) - 3 := by
  have t := tie w s; generalize body w s = b at *; grind

/-- Two planes on one way, `c` and `d` half the sum of each one's reaches (a side that leans counts below nought), x the pace at the second. -/
def wave2 (k c d x : Rat) : Rat := k * (x * x) / (c + x * x * d)
def sky2 (k d : Rat) : Rat := k / d
/-- The rooms add up: one over a plane's wave is the sum over planes of pace squared over each one's sky. -/
theorem sum_over_planes (k c d x : Rat) (hk : k ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) (hx : x ≠ 0) (h : c + x * x * d ≠ 0) :
    x * x / wave2 k c d x = 1 / sky2 k c + x * x / sky2 k d := by unfold wave2 sky2; grind

/-- On a loose plane Einstein's law holds just when no other plane has a share in the wave. -/
theorem einstein_alone (k c d x : Rat) (hk : k ≠ 0) (hd : d ≠ 0) (hx : x ≠ 0) (h : c + x * x * d ≠ 0) :
    wave2 k c d x = sky2 k d ↔ c = 0 := by unfold wave2 sky2; constructor <;> intro e <;> grind

/-- Far down and loose the wave is gone: bodies draw by a third of the sky's answer, turned round. Space's bend is minus clocks'. -/
theorem far_down (s : Rat) (h : s ≠ 0) : body 0 (-s) = s / 3 ∧ space 0 (-s) = -1 := by unfold body space; constructor <;> grind

/-- Light and bodies both answer with the wave's strength if the sheet is held: nothing of `s` is left. -/
def pull (w s e : Rat) : Rat := w + (w - s) / 3 * e
theorem held_and_loose (w s : Rat) : pull w s 0 = w ∧ pull w s 1 = body w s := by unfold pull body; constructor <;> grind

/-- Going from us to n and on to a third place reads the same as going at once: paces multiply, an energy is divided by each. -/
theorem readings_join (e x y : Rat) (hx : x ≠ 0) (hy : y ≠ 0) : e / x / y = e / (x * y) := by grind

/-- One wave, one held sky: its bend goes as 1/x², the least length squared as x². Their product is one number everywhere. -/
theorem one_sky_number (L p x : Rat) (hx : x ≠ 0) : L / (x * x) * ((x * p) * (x * p)) = L * (p * p) := by grind

/-- The told-smaller twin: gravity x² times, grains 1/x times as heavy. Gravity on a grain is ours. -/
theorem twin (g m x : Rat) (hx : x ≠ 0) : (x * x * g) * (m / x) * (m / x) = g * m * m := by grind

/-- A hole's width times its warmth has no gravity in it: nobody can read a place from it. -/
theorem no_place_in_it (g m k : Rat) (hg : g ≠ 0) (hm : m ≠ 0) : (2 * g * m) * (k / (g * m)) = 2 * k := by grind

end PositionLaw1047
