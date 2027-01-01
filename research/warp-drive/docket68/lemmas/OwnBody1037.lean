/-! OwnBody1037.lean -- item 1037: a body like ours whose grains are x times as heavy. Lean 4 core only, no axiom of ours.
    Numbers are fractions (Rat), in any one ruler. Not in Lean: every number of nature, and that the law of quanta is right. -/
namespace OwnBody1037

/-- Energy of slow charges: motion (push squared over twice the weight) less the electric pull `a` over the distance. -/
def energy (m p r a : Rat) : Rat := p * p / (2 * m) - a / r

/-- The law keeps its form: weights and pushes x times, distances an x-th, the same `a`: each energy is x times as large. -/
theorem same_law (m p r a x : Rat) (hm : m ≠ 0) (hr : r ≠ 0) (hx : x ≠ 0) :
    energy (x * m) (x * p) (r / x) a = x * energy m p r a := by unfold energy; grind

/-- The step that quanta allow, push times distance, is the same number: so the same states stand, one for one. -/
theorem same_step (p r x : Rat) (hx : x ≠ 0) : (x * p) * (r / x) = p * r := by grind

/-- Odds hang on energy over warmth: warmth x times as well, and they are the same. -/
theorem same_odds (e w x : Rat) (hw : w ≠ 0) (hx : x ≠ 0) : (x * e) / (x * w) = e / w := by grind

/-- A pace (distance over time) is the same number: both are an x-th. -/
theorem same_speed (d t x : Rat) (ht : t ≠ 0) (hx : x ≠ 0) : (d / x) / (t / x) = d / t := by grind

/-- Own weight against own firmness: stuff x^4 as dense, an x-th as wide, x^4 as firm. Gravity is felt x*x times. -/
theorem weight_felt (g d w f x : Rat) (hf : f ≠ 0) (hx : x ≠ 0) :
    g * (d * x ^ 4) ^ 2 * (w / x) ^ 2 / (f * x ^ 4) = (g * (x * x)) * (d ^ 2 * w ^ 2 / f) := by grind

theorem sq_le {a b : Rat} (ha : 0 ≤ a) (h : a ≤ b) : a * a ≤ b * b := by
  have hb : 0 ≤ b := Rat.le_trans ha h
  exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_left h ha) (Rat.mul_le_mul_of_nonneg_right h hb)

/-- THE WINDOW. Some x bears the sky's growth (h ≤ x v) and its own weight (g x x ≤ W) just when h h g ≤ v v W.
    There is no x in that: it speaks of n alone, growth squared times gravity, n's sky told in n's own Planck lengths. -/
theorem window (h v g W : Rat) (hh : 0 < h) (hv : 0 < v) (hg : 0 ≤ g) :
    (∃ x : Rat, 0 < x ∧ h ≤ x * v ∧ g * (x * x) ≤ W) ↔ h * h * g ≤ v * v * W := by
  have hvv : 0 < v * v := Rat.mul_pos hv hv
  constructor
  · intro ⟨x, _, h1, h2⟩
    have a : h * h ≤ (x * v) * (x * v) := sq_le (Rat.le_of_lt hh) h1
    have b : h * h * g ≤ (x * v) * (x * v) * g := Rat.mul_le_mul_of_nonneg_right a hg
    have c : v * v * (g * (x * x)) ≤ v * v * W := Rat.mul_le_mul_of_nonneg_left h2 (Rat.le_of_lt hvv)
    have e : (x * v) * (x * v) * g = v * v * (g * (x * x)) := by grind
    exact Rat.le_trans (e ▸ b) c
  · intro k
    have hv0 : v ≠ 0 := fun z => by rw [z] at hv; exact absurd hv (by decide)
    refine ⟨h / v, by rw [Rat.div_def]; exact Rat.mul_pos hh (Rat.inv_pos.2 hv), ?_, ?_⟩
    · have t : h / v * v = h := by grind
      rw [t]; exact Rat.le_refl
    · have e : g * (h / v * (h / v)) * (v * v) = h * h * g := by grind
      have e' : W * (v * v) = v * v * W := by grind
      exact Rat.le_of_mul_le_mul_right (by rw [e, e']; exact k) hvv

/-- Torn first, whatever x: if at x = 1 warmth, or a sky too narrow, comes only after tearing, so it does at every x. -/
theorem torn_first (v w h x : Rat) (hx : 0 < x) (hvw : v ≤ w) (ok : h ≤ x * v) : h ≤ x * w :=
  Rat.le_trans ok (Rat.mul_le_mul_of_nonneg_left hvw (Rat.le_of_lt hx))

/-- A sheet held stiffly where clocks go an x-th as fast, with grains x times as heavy, is our own sky told smaller: gravity felt
    and growth felt are ours. -/
theorem our_sky_smaller (h x : Rat) (hx : x ≠ 0) : (1 / (x * x)) * (x * x) = 1 ∧ (h * x) / x = h := by constructor <;> grind

/-- The list names no amount, so no x is in it: two bodies that stand by it have one list, whatever their grains weigh. -/
theorem list_has_no_x {Body : Type} (list : Body → Nat) (b : Rat → Body) (same : ∀ x, list (b x) = list (b 1)) (x y : Rat) :
    list (b x) = list (b y) := by rw [same x, same y]

end OwnBody1037
