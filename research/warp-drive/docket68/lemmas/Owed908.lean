/-
Owed908.lean: the algebra and order behind OWED-908.md (item 908).  Lean 4, core only.
Numbers are whole numbers, for signs and order need no more.
-/
namespace Owed908

/-! ### 1. The twenty-four -/

/-- Weight plus push along us is a sum of two squares: how fast the field changes, how steep it is along us. It is
nought only where nothing changes in time and nothing leans along us.  So no real motion has the dark energy's law. -/
theorem real_motion_isnt_dark_energy (change slope : Int) (h : change * change + slope * slope = 0) :
    change = 0 ∧ slope = 0 := by
  have sq : ∀ x : Int, 0 ≤ x * x := fun x => by
    rcases Int.le_total 0 x with p | p
    · exact Int.mul_nonneg p p
    · exact Int.mul_nonneg_of_nonpos_of_nonpos p p
  have a := sq change
  have b := sq slope
  have c : change * change = 0 := by omega
  have s : slope * slope = 0 := by omega
  exact ⟨by rcases Int.mul_eq_zero.mp c with q | q <;> exact q, by rcases Int.mul_eq_zero.mp s with q | q <;> exact q⟩

/-- the count: 27 tides; ours 5, two sizes 2; the 24's 12 + 6 + 2 = 20; in the strip 3 of 9 -/
theorem tides : 5 + 2 + (12 + 6 + 2) = 7 * 8 / 2 - 1 ∧ 12 + 6 + 2 = 20 ∧ 5 + 1 + 3 = 4 * 5 / 2 - 1 := by decide

/-! ### 2. Nothing trapped -/

/-- `H`: how a surface bends outward at one spot; `k`: how fast lengths along it change there.  The two ways of light
open as k + H and k - H.  If lengths don't shrink as fast as the surface bends, it isn't trapped there. -/
theorem not_trapped (H k : Int) (slow : -H < k) : ¬ (k + H < 0 ∧ k - H < 0) := by omega

/-- a sky that grows only helps, whatever the size -/
theorem growth_never_traps (H k : Int) (bend : 0 ≤ H) (grows : 0 ≤ k) : ¬ (k + H < 0) := by omega

/-- the bound at a swing of one tenth: with x = R q in units of 1/N and 16 x ≤ N, what is left stays above nought
(2 x 0.8624 against 26.168 R q, in ten-thousandths) -/
theorem tube_stays_open (x N : Int) (h0 : 0 < N) (h : 16 * x ≤ N) : 261680 * x < 17248 * N := by omega

/-! ### 3. The energies don't tell the bulk -/

/-- two unlike shapes with the same energies: then no rule gets the shape back from the energies -/
theorem energies_dont_tell {Shape Energies : Type} (E : Shape → Energies) (a b : Shape) (same : E a = E b)
    (unlike : a ≠ b) : ¬ ∃ back : Energies → Shape, ∀ s, back (E s) = s := by
  intro ⟨back, h⟩
  exact unlike (by rw [← h a, ← h b, same])

/-- with the free part written beside them it does, if the pair tells shapes apart -/
theorem one_amount_more {Shape Energies Free : Type} (E : Shape → Energies) (W : Shape → Free)
    (tells : ∀ a b, E a = E b → W a = W b → a = b) (a b : Shape) (h : (E a, W a) = (E b, W b)) : a = b := by
  have h1 : E a = E b := congrArg Prod.fst h
  have h2 : W a = W b := congrArg Prod.snd h
  exact tells a b h1 h2

/-- 336 numbers of the bend: 36 by the energies, 300 free; 28 heights and 28 pushes less 8 ties and 8 marks are 40 -/
theorem numbers_of_the_bend : 8 * 8 * (8 * 8 - 1) / 12 = 336 ∧ 336 - 36 = 300 ∧ 28 + 28 - 8 - 8 = 40 ∧ 40 = 2 * 20 ∧
    4 * 4 * (4 * 4 - 1) / 12 = 20 ∧ 20 - 10 = 10 ∧ 6 + 6 - 4 - 4 = 4 := by decide

/-! ### 4. One top -/

/-- a thing that never rises from one step to the next never rises at all -/
theorem falls_on (s : Nat → Int) (step : ∀ i, s (i + 1) ≤ s i) (i d : Nat) : s (i + d) ≤ s i := by
  induction d with
  | zero => exact Int.le_refl _
  | succ d ih => exact Int.le_trans (step (i + d)) ih

/-- Planes in a row, without end if one likes; s i is the slope past the i-th.  Each pushes outward, so the slope never
rises.  Then once it falls it never rises again: one top, or one flat strip. -/
theorem one_top (s : Nat → Int) (outward : ∀ i, s (i + 1) ≤ s i) (i j : Nat) (after : i ≤ j) (down : s i < 0) :
    ¬ (0 < s j) := by
  have h := falls_on s outward i (j - i)
  have e : i + (j - i) = j := by omega
  rw [e] at h
  omega

/-- The same along a light ray in a bulk in motion.  r i is how fast sizes grow along the ray past the i-th plane or
stretch; nothing that keeps null energy lets it rise.  At another top it would be growth there plus slope there. So
light that left a top (r 0 < 0) comes to another only if that sky falls in faster than its slope. -/
theorem light_between_tops (r : Nat → Int) (null : ∀ i, r (i + 1) ≤ r i) (n : Nat) (slope₁ growth₁ slope₂ growth₂ : Int)
    (leave : r 0 = growth₁ - slope₁) (come : r n = growth₂ + slope₂) : slope₁ ≤ growth₁ ∨ growth₂ < -slope₂ := by
  have h := falls_on r null 0 n
  rw [Nat.zero_add] at h
  omega

/-- a plane that moves in an empty bulk: slope² − growth² = bend − heat.  With the heat under the bend growth stays
under the slope, however fast planes meet. -/
theorem no_speed_does_it (slope growth bend heat : Int) (law : slope * slope - growth * growth = bend - heat)
    (cool : heat < bend) (hs : 0 ≤ slope) (_hg : 0 ≤ growth) : growth < slope := by
  by_cases h : growth < slope
  · exact h
  · have h' : slope ≤ growth := by omega
    have := Int.mul_le_mul h' h' hs (Int.le_trans hs h')
    omega

end Owed908
