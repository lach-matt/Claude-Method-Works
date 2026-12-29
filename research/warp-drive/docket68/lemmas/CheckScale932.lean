/-
CheckScale932.lean: a second reader's proofs on SCALE-932 and ONELENGTH-935.  Lean 4, core only.
A bend is one over a reach.  p q r s: the squares of the four sheets' bends; S: the bulk's one pull, p + q + r + s = S.
p is the least of them, so its reach is the longest of the four: the reading of ℓ proposed on the page.  Pixel: bend²
= S/4.
-/
namespace CheckScale932

/-- (1) The longest of the four reaches is never under the pixel. No "in all four ways" is needed any more. -/
theorem longest_at_least_a_pixel (p q r s S : Int) (one : p + q + r + s = S) (a : p ≤ q) (b : p ≤ r) (c : p ≤ s) :
    4*p ≤ S := by omega

/-- and it is just a pixel only where all four are alike -/
theorem just_a_pixel (p q r s S : Int) (one : p + q + r + s = S) (a : p ≤ q) (b : p ≤ r) (c : p ≤ s)
    (h : 4*p = S) : q = p ∧ r = p ∧ s = p := by omega

/-- (2) A sky that grows (H2: its growth squared) but is at least as wide as its longest reach: 3 p ≤ S, 0.87 pixels. -/
theorem growing_sky (p q r s S H2 : Int) (one : p + q + r + s = S + H2) (a : p ≤ q) (b : p ≤ r) (c : p ≤ s)
    (wide : H2 ≤ p) : 3*p ≤ S := by omega

/-- (3) RIGHT ANGLES ARE NO PREMISE.  Four straight sheets, d's the leanings between them: if the pull is one on all
sixteen
sides, every leaning is nought.  (Turning all signs gives the same, so eight sides do.) -/
theorem one_pull_right_angles (S P d12 d13 d14 d23 d24 d34 : Int)
    (h1 : P + 2*(d12 + d13 + d14 + d23 + d24 + d34) = S) (h2 : P + 2*(-d12 - d13 - d14 + d23 + d24 + d34) = S)
    (h3 : P + 2*(-d12 + d13 + d14 - d23 - d24 + d34) = S) (h4 : P + 2*(d12 - d13 + d14 - d23 + d24 - d34) = S)
    (h5 : P + 2*(d12 + d13 - d14 + d23 - d24 - d34) = S) (h6 : P + 2*(d12 - d13 - d14 - d23 - d24 + d34) = S)
    (h7 : P + 2*(-d12 + d13 - d14 - d23 + d24 - d34) = S) (_h8 : P + 2*(-d12 - d13 + d14 + d23 - d24 - d34) = S) :
    d12 = 0 ∧ d13 = 0 ∧ d14 = 0 ∧ d23 = 0 ∧ d24 = 0 ∧ d34 = 0 ∧ P = S := by omega

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem two (x y : Int) : 4 * (x * y) ≤ (x + y) * (x + y) := by
  have h := sq_nonneg (x - y)
  have e : (x + y) * (x + y) = 4 * (x * y) + (x - y) * (x - y) := by grind
  omega

/-- gravity² is the product of the four: never over the pixel's -/
theorem strongest (p q r s : Int) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    256 * (p * q * (r * s)) ≤ (p+q+r+s)*(p+q+r+s) * ((p+q+r+s)*(p+q+r+s)) := by
  have x := two p q
  have y := two r s
  have xy : 4*(p*q) * (4*(r*s)) ≤ (p+q)*(p+q) * ((r+s)*(r+s)) :=
    Int.mul_le_mul x y (Int.mul_nonneg (by decide) (Int.mul_nonneg hr hs)) (sq_nonneg _)
  have z := two (p+q) (r+s)
  have n : 0 ≤ 4*((p+q)*(r+s)) := Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.add_nonneg hp hq)
      (Int.add_nonneg hr hs))
  have w := Int.mul_le_mul z z n (sq_nonneg _)
  have e1 : 256 * (p*q*(r*s)) = 16 * (4*(p*q) * (4*(r*s))) := by grind
  have e2 : 4*((p+q)*(r+s)) * (4*((p+q)*(r+s))) = 16 * ((p+q)*(p+q) * ((r+s)*(r+s))) := by grind
  have e3 : p + q + (r + s) = p+q+r+s := by omega
  rw [e3] at w
  omega

/-- (4) COUNTED IN ITS OWN PLANCK LENGTHS THE LONGEST REACH IS LEAST AT THE PIXEL TOO.  (own Planck length / longest
reach)⁴
goes as p² × pqrs; it is never over (S/4)⁶.  So no second answer at 0.71 pixels. -/
theorem least_count_at_pixel (p q r s S : Int) (one : p + q + r + s = S) (hp : 0 ≤ p) (a : p ≤ q) (b : p ≤ r)
    (c : p ≤ s) :
    4096 * (p*p * (p*q*(r*s))) ≤ S*S * ((S*S) * (S*S)) := by
  have hq : 0 ≤ q := by omega
  have hr : 0 ≤ r := by omega
  have hs : 0 ≤ s := by omega
  have g := strongest p q r s hp hq hr hs
  rw [one] at g
  have f : 4*p ≤ S := by omega
  have f2 : (4*p)*(4*p) ≤ S*S := Int.mul_le_mul f f (by omega) (by omega)
  have n : 0 ≤ 256 * (p*q*(r*s)) :=
    Int.mul_nonneg (by decide) (Int.mul_nonneg (Int.mul_nonneg hp hq) (Int.mul_nonneg hr hs))
  have m := Int.mul_le_mul f2 g n (sq_nonneg S)
  have e : 4096 * (p*p * (p*q*(r*s))) = (4*p)*(4*p) * (256 * (p*q*(r*s))) := by grind
  omega

/-- (5) WITH UNLIKE WALLS A REACH GIVES A BAND.  p the least of the four: q r s is at least p² (q + r + s − 2p), so
gravity is
at least that of three long ways, 2/N³ of the pixel's, and at most 1.54/N. -/
theorem band (p x y z : Int) (hp : 0 ≤ p) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    p*p*(p + x + y + z) ≤ (p+x)*(p+y)*(p+z) := by
  have h1 := Int.mul_nonneg hp (Int.mul_nonneg hx hy)
  have h2 := Int.mul_nonneg hp (Int.mul_nonneg hy hz)
  have h3 := Int.mul_nonneg hp (Int.mul_nonneg hz hx)
  have h4 := Int.mul_nonneg (Int.mul_nonneg hx hy) hz
  have e : (p+x)*(p+y)*(p+z) = p*p*(p + x + y + z) + p*(x*y) + p*(y*z) + p*(z*x) + x*y*z := by grind
  omega

/-- (6) TWO UNLIKE UNIVERSES OF ONE PULL CAN EACH HAVE ONE LENGTH.  u, w: our plane's and a wall's bend squared, walls
alike.
"ℓ is its own Planck length" reads u w = one number.  (3, 6) and (18, 1): pull 21, u w = 18 both; gravity² 648 and 18. -/
theorem one_length_twice :
    (3 + 3*6 = 21 ∧ 18 + 3*1 = 21) ∧ (3*6 = 18 ∧ 18*1 = 18) ∧ 3*(6*6*6) ≠ 18*(1*1*1) := by decide

/-- (7) ONE LENGTH CAN SLIDE, IF THE WALLS' REACH a SLIDES THE OTHER WAY.  Tie: p² × (p a³) = one number, p the one
length. -/
theorem one_length_slides (p a q b : Nat) (h : p*a = q*b) : p*p*(p*(a*a*a)) = q*q*(q*(b*b*b)) := by
  have e1 : p*p*(p*(a*a*a)) = (p*a)*((p*a)*(p*a)) := by grind
  have e2 : q*q*(q*(b*b*b)) = (q*b)*((q*b)*(q*b)) := by grind
  rw [e1, e2, h]
theorem and_does : 2*3 = 3*2 ∧ 2*2*(2*(3*3*3)) = 3*3*(3*(2*2*2)) := by decide

/-- (8) THE TIE WITH NO PREMISE ON THE WALLS: own Planck area A × the four reaches multiplied is one number T for every
universe of the bulk; so ℓ × A is one number for two of them exactly when their walls' room W is. -/
theorem room_tie (A l W B m V T : Nat) (posB : 0 < B*m) (h1 : A*l*W = T) (h2 : B*m*V = T) (same : A*l = B*m)
    : W = V := by
  rw [← h2, same] at h1
  exact Nat.eq_of_mul_eq_mul_left posB h1

end CheckScale932
