/-
Scale932.lean: ℓ counted in pixels (items 932, 933).  Lean 4, core only.
A bend is one over a reach.  p: the square of our plane's bend; q r s: the squares of the walls'.  S: the bulk's one
pull,
p + q + r + s = S (flat skies, right angles).  The pixel is the reach with bend² = S/4.  N² = S/(4p): our ℓ in pixels,
squared.
-/
namespace Scale932

/-- (1) THE PIXEL IS THE SMALLEST WIDTH.  No four sheets can all reach less far than the pixel: some bend² is S/4 or
less. -/
theorem no_narrower (p q r s S : Int) (one : p + q + r + s = S) : ¬ (4*p > S ∧ 4*q > S ∧ 4*r > S ∧ 4*s > S) := by omega

/-- (2) Only one arrangement is as narrow as that: all four alike. -/
theorem only_four_alike (p q r s S : Int) (one : p + q + r + s = S)
    (h : 4*p ≥ S ∧ 4*q ≥ S ∧ 4*r ≥ S ∧ 4*s ≥ S) : 4*p = S ∧ 4*q = S ∧ 4*r = S ∧ 4*s = S := by omega

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
    simpa [Int.neg_mul_neg] using this

theorem two (x y : Int) : 4 * (x * y) ≤ (x + y) * (x + y) := by
  have h := sq_nonneg (x - y)
  have e : (x + y) * (x + y) - 4 * (x * y) = (x - y) * (x - y) := by grind
  omega

/-- (3) AND THE STRONGEST.  Gravity² goes as the product of the four; it is never more than at the pixel, (S/4)⁴. -/
theorem strongest (p q r s : Int) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    256 * (p * q * (r * s)) ≤ ((p+q+(r+s))*(p+q+(r+s))) * ((p+q+(r+s))*(p+q+(r+s))) := by
  have h1 := two p q
  have h2 := two r s
  have h3 := two (p+q) (r+s)
  have n1 : 0 ≤ 4*(p*q) := Int.mul_nonneg (by decide) (Int.mul_nonneg hp hq)
  have a : 4*(p*q) * (4*(r*s)) ≤ (p+q)*(p+q) * ((r+s)*(r+s)) :=
    Int.mul_le_mul h1 h2 (Int.mul_nonneg (by decide) (Int.mul_nonneg hr hs)) (sq_nonneg _)
  have m : 0 ≤ 4*((p+q)*(r+s)) := Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.add_nonneg hp hq)
      (Int.add_nonneg hr hs))
  have b : 4*((p+q)*(r+s)) * (4*((p+q)*(r+s))) ≤ (p+q+(r+s))*(p+q+(r+s)) * ((p+q+(r+s))*(p+q+(r+s))) :=
    Int.mul_le_mul h3 h3 m (sq_nonneg _)
  have e1 : 256 * (p*q*(r*s)) = 16 * (4*(p*q) * (4*(r*s))) := by grind
  have e2 : 16 * ((p+q)*(p+q) * ((r+s)*(r+s))) = 4*((p+q)*(r+s)) * (4*((p+q)*(r+s))) := by grind
  omega

/-- (4) ONE PULL AND LIKE WALLS GIVE ONE ℓ: then no universe is a scale of another. -/
theorem one_ell (p p' q S : Int) (a : p + 3*q = S) (b : p' + 3*q = S) : p = p' := by omega

/-- (5) THE LEVER.  Walls alike, N² = S/(4p): the walls' part is 4N² − 1 times ours. -/
theorem lever (p q S n : Int) (one : p + 3*q = S) (hn : S = 4*(n*n)*p) : 3*q = (4*(n*n) - 1)*p := by grind

/-- (6) N IS LEFT OPEN.  For every N there is such a universe under one pull (times a common number). -/
theorem every_N (n : Int) : ∃ p q S : Int, p = 3 ∧ p + 3*q = S ∧ S = 4*(n*n)*p := ⟨3, 4*(n*n)
    - 1, 12*(n*n), rfl, by omega, by omega⟩

section powers
open Lean.Grind
variable {R : Type} [CommRing R]
/-- (7) WALLS KEPT (one G₅): G = G₅/ℓ.  With ℓ = N ℓ₁ the pixel's gravity is N times. -/
theorem gravity_power (G G₁ G₅ l l₁ j N : R) (a : G*l = G₅) (b : G₁*l₁ = G₅) (h : l = N*l₁) (o : l₁*j = 1)
    : G₁ = N*G := by
  have e : G₁ = G₁*(l₁*j) := by rw [o]; grind
  rw [e]; grind
/-- its push, push × G₅ × ℓ = one number: N times as well -/
theorem push_power (s s₁ K l l₁ j N : R) (a : s*l = K) (b : s₁*l₁ = K) (h : l = N*l₁) (o : l₁*j = 1) : s₁ = N*s :=
  gravity_power s s₁ K l l₁ j N a b h o
/-- ℓ × the own Planck area (= G, in one unit) is one number for all universes with the walls kept: 936's tie -/
theorem tie (G G₁ G₅ l l₁ : R) (a : G*l = G₅) (b : G₁*l₁ = G₅) : l*G = l₁*G₁ := by grind
/-- ℓ² over the own Planck area (= G, in one unit): c G = ℓ², so c G₅ = ℓ³ and it goes as N³ -/
theorem count_power (G G₁ G₅ l l₁ N c c₁ : R) (a : G*l = G₅) (b : G₁*l₁ = G₅) (h : l = N*l₁)
    (d : c*G = l*l) (d₁ : c₁*G₁ = l₁*l₁) : c*G₅ = N*N*N*(c₁*G₅) := by grind
/-- (8) THE PIXEL IN GRAINS HAS NO ℓ OF OURS IN IT: ℓ₁κ = 2 and κ × grain = k give ℓ₁k = 2 grains. -/
theorem pixel_in_grains (l₁ kap grain k : R) (a : l₁*kap = 2) (b : kap*grain = k) : l₁*k = 2*grain := by grind
/-- (9) A RATIO KNOWS NO UNIT: lengths u and v in any unit t. -/
theorem no_unit (u v N t : R) (h : u = N*v) : t*u = N*(t*v) := by grind
end powers

/-- (10) UNDER ONE PULL GRAVITY ISN'T ONE OVER N.  S = 16: N = 1 has 4·4³, N = 2 has 1·5³; the ratio² isn't 4. -/
theorem not_one_over_N : (4 + 3*4 = 16 ∧ 1 + 3*5 = 16) ∧ (4*4*4*4 : Int) ≠ 4 * (1*5*5*5) := by decide

/-- (11) WHOLE STEPS (four counts, walls alike, ours one step): 1 + 3n² = 4N².  A next pair from each pair. -/
theorem next_pair (x y : Int) (h : x*x - 3*(y*y) = 1) : (2*x+3*y)*(2*x+3*y) - 3*((x+2*y)*(x+2*y)) = 1 := by grind
theorem first_ones : (1 + 3*(1*1) = 4*(1*1)) ∧ (1 + 3*(15*15) = 4*(13*13)) ∧ (1 + 3*(209*209) = 4*(181*181)) := by decide
/-- and between 1 and 13 there is none -/
theorem none_between : ∀ N : Fin 13, N.val > 1 → ∀ n : Fin 16, 1 + 3*(n.val*n.val) ≠ 4*(N.val*N.val) := by decide

end Scale932
