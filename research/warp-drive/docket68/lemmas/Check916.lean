/-
Check916.lean -- the second reader on item 916.  Lean 4, core only, no gaps.  Whole numbers stand for amounts.
A part is what a thing in the bulk adds to the sky's sum: clock x ruler^3 x (weight + push along our sky).
-/
namespace Check916

def total : List Int → Int
  | [] => 0
  | p :: l => p + total l

theorem total_nonneg (l : List Int) (h : ∀ p ∈ l, 0 ≤ p) : 0 ≤ total l := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons p l ih =>
    have h1 := h p (by simp); have h2 := ih (fun q hq => h q (by simp [hq]))
    simp only [total]; omega

/-- 1. A bulk at rest: the parts add up to what comes out at the far end; a far end that fades gives nought, a hole's
edge less than nought.
If no part is below nought, every part is nought: nothing in it weighs but sheets and constants. -/
theorem rest_asks_nought (l : List Int) (far : Int) (sum : total l = far) (ends : far ≤ 0)
    (h : ∀ p ∈ l, 0 ≤ p) : ∀ p ∈ l, p = 0 := by
  induction l generalizing far with
  | nil => intro p hp; cases hp
  | cons q l ih =>
    have h1 := h q (by simp); have hl : ∀ p ∈ l, 0 ≤ p := fun p hp => h p (by simp [hp])
    have h2 := total_nonneg l hl
    simp only [total] at sum
    have ih' := ih (total l) rfl (by omega) hl
    intro p hp
    rcases List.mem_cons.mp hp with e | e
    · subst e; omega
    · exact ih' p e

/-- 2. So with one thing in it that weighs there is no such rest. -/
theorem weight_forbids_rest (l : List Int) (far : Int) (sum : total l = far) (ends : far ≤ 0)
    (h : ∀ p ∈ l, 0 ≤ p) (m : Int) (there : m ∈ l) (weighs : 0 < m) : False := by
  have := rest_asks_nought l far sum ends h m there; omega

/-- 3. A sheet along our sky: weight s, push -s.  Whatever its strength it can't help. -/
theorem sheet_cannot_help (s : Int) (l : List Int) : total ((s + -s) :: l) = total l := by
  simp only [total]; omega

/-- 4. The older sum (five times the weight and the seven pushes): there a sheet with six ways does pull back. -/
theorem sheet_pulls_there (s : Int) (pos : 0 < s) : 5 * s + 6 * (-s) < 0 := by omega

/-- 5. A chance that is never below nought and is nought on one side of a cut has nothing across the cut. -/
theorem nothing_across (a b : Int) (h : ∀ x y : Int, 0 ≤ a * (x * x) + 2 * (b * (x * y))) : b = 0 := by
  have h1 := h 1 (-(a + 1)); have h2 := h 1 (a + 1); have ha := h 1 0
  simp at h1 h2 ha
  apply Classical.byContradiction; intro no
  have hb : 1 ≤ b ∨ b ≤ -1 := by omega
  rcases hb with hb | hb
  · have q : a + 1 ≤ b * (a + 1) := by
      have := Int.mul_le_mul_of_nonneg_right hb (by omega : (0 : Int) ≤ a + 1); omega
    rw [Int.mul_neg] at h1; omega
  · have q : b * (a + 1) ≤ -(a + 1) := by
      have := Int.mul_le_mul_of_nonneg_right hb (by omega : (0 : Int) ≤ a + 1); omega
    omega

/-- 6. "Never surely at rest" isn't "never at rest": two runs, one of them at rest;
no sure answer, and each run is one shape. -/
theorem open_yet_one_shape : ∃ runs : List Int, (¬ ∃ a, ∀ r ∈ runs, r = a) ∧ (0 : Int) ∈ runs :=
  ⟨[0, 1], fun ⟨a, h⟩ => by have h0 := h 0 (by simp); have h1 := h 1 (by simp); omega, by simp⟩

/-- 7. The shape may lie while what is in it moves on: only the whole, shape and all, is once and always. -/
theorem shape_alone_may_pass : ∃ (step : Int × Int → Int × Int) (s : Int × Int),
    (∀ a b, step a = step b → a = b) ∧ (step s).1 = s.1 ∧ (step (step s)).1 ≠ s.1 :=
  ⟨fun s => (s.1 + s.2, s.2 + 1), (0, 0),
    fun a b h => by
      have h1 := congrArg Prod.fst h; have h2 := congrArg Prod.snd h
      simp only at h1 h2; exact Prod.ext (by omega) (by omega),
    by decide, by decide⟩

#print axioms weight_forbids_rest
#print axioms nothing_across
#print axioms shape_alone_may_pass
end Check916
