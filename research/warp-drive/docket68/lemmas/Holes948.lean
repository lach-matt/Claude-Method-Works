/-  Holes948: what a dying small hole tells of the skies in it (item 948).  Lean 4 core only, no axioms added.
    Premises, whose: a hole narrower than the bulk's bend has warmth × width = one number and weight as width² (print);
    it gives every light kind on every plane inside it the same share (print's law of glow, one sheet each).
    Numbers are rational; kinds are told by their rest energies, planes by how far they lie from the hole's middle. -/
namespace Holes948

/-! ### 1. three numbers give the count, and ℓ isn't in it -/

/-- pace: how fast the warmth grows, as a part of itself; r: width; M: weight; T: warmth; p: the count of all kinds
    (each weighed by its share); h, B: nature's numbers.  First law: the glow p h / r² eats M ∝ r². -/
theorem count_from_three (p h pace r M T B : Rat) (h1 : pace * (2 * r * r * M) = p * h) (h2 : T * r = B) :
    p * h * (T * T) = 2 * M * pace * (B * B) := by grind

/-- **the flash alone can't tell more skies from a longer ℓ:** width⁴ = K × ℓ × count × time left -/
theorem flash_blind (K l n l' n' t : Rat) (h : l * n = l' * n') : K * l * n * t = K * l' * n' * t := by grind

/-- so with ℓ known by other means the count follows -/
theorem with_ell (K l n n' t : Rat) (hK : K ≠ 0) (hl : l ≠ 0) (ht : t ≠ 0) (h : K * l * n * t = K * l * n' * t) :
    n = n' := by
  have : (K * l * t) * n = (K * l * t) * n' := by grind
  have hz : K * l * t ≠ 0 := by
    intro e
    rcases Rat.mul_eq_zero.mp e with e | e
    · rcases Rat.mul_eq_zero.mp e with e | e <;> contradiction
    · contradiction
  have h2 : (K * l * t) * (n - n') = 0 := by grind
  rcases Rat.mul_eq_zero.mp h2 with e | e
  · exact absurd e hz
  · grind

/-! ### 2. the mark that no kind of our own can make -/

/-- how many of a list lie under a mark: kinds light enough for the warmth, or planes nearer than the width -/
def under (ms : List Rat) (T : Rat) : Nat := (ms.filter (fun m => decide (m ≤ T))).length

theorem under_grows (ms : List Rat) (T T' : Rat) (h : T ≤ T') : under ms T ≤ under ms T' := by
  induction ms with
  | nil => simp [under]
  | cons m ms ih =>
    unfold under at *
    by_cases h1 : m ≤ T
    · have h2 : m ≤ T' := Rat.le_trans h1 h
      simp [h1, h2]; exact ih
    · by_cases h2 : m ≤ T'
      · simp [h1, h2]; omega
      · simp [h1, h2]; exact ih

/-- **kinds of our own only open as the hole gets hotter; planes only leave as it gets narrower** -/
theorem open_and_leave (kinds planes : List Rat) (T T' r r' : Rat) (hot : T ≤ T') (thin : r' ≤ r) :
    under kinds T ≤ under kinds T' ∧ under planes r' ≤ under planes r :=
  ⟨under_grows kinds T T' hot, under_grows planes r' r thin⟩

/-- **so a count that falls while the warmth grows has lost a plane** -/
theorem a_drop_is_a_plane (kinds planes : List Rat) (T T' r r' : Rat) (hot : T ≤ T')
    (drop : under kinds T' + under planes r' < under kinds T + under planes r) : under planes r' < under planes r := by
  have := under_grows kinds T T' hot; omega

/-! ### 3. a hole wider than the bend: one hole in every sky it touches.  s: the root of their gravity over ours -/

/-- its width there, by their gravity and their reading of its weight, is s times ours, as their metre asks -/
theorem one_width (s G M Gₙ Mₙ : Rat) (hG : Gₙ = s * s * G) (hM : Mₙ * s = M) : 2 * Gₙ * Mₙ = s * (2 * G * M) := by grind

/-- dead stars: by its own law a sky's heaviest weighs m₀/s³ there; here it is felt s times that: m₀ over R -/
theorem dead_stars (s m₀ own felt R : Rat) (h : own * (s * s * s) = m₀) (f : felt = s * own) (hR : R = s * s) :
    felt * R = m₀ := by grind

/-! ### 4. a limit on the crowd is one on each of its members; not the other way about -/

theorem sum_nonneg (ws : List Rat) (h : ∀ w ∈ ws, 0 ≤ w) : 0 ≤ ws.sum := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    have h1 : 0 ≤ w := h w (by simp)
    have h2 := ih (fun x hx => h x (by simp [hx]))
    simp only [List.sum_cons]; grind

theorem crowd_then_each (ws : List Rat) (L : Rat) (h : ∀ w ∈ ws, 0 ≤ w) (hs : ws.sum ≤ L) : ∀ w ∈ ws, w ≤ L := by
  induction ws with
  | nil => simp
  | cons a ws ih =>
    have h1 : 0 ≤ a := h a (by simp)
    have h2 := sum_nonneg ws (fun x hx => h x (by simp [hx]))
    simp only [List.sum_cons] at hs
    intro w hw
    rcases List.mem_cons.mp hw with e | e
    · subst e; grind
    · exact ih (fun x hx => h x (by simp [hx])) (by grind) w e

/-- two that each pass and don't pass together -/
theorem each_isnt_crowd : ∃ ws : List Rat, (∀ w ∈ ws, w ≤ 1) ∧ ¬ ws.sum ≤ 1 :=
  ⟨[1, 1], by simp, by simp only [List.sum_cons, List.sum_nil]; grind⟩

end Holes948
