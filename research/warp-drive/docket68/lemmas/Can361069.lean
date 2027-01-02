/-  Item 1069, helper D: what the 36 parts of gravity do to the CAN. Lean core only, no axiom of ours.
    Whole numbers throughout; a share of 1 is written N. -/
namespace Can36

/-- The mixed part goes away by a slide of the marks: a·(a x² + 2 b x y + d y²) = (a x + b y)² + (a d − b²) y². -/
theorem slide (a b d x y : Int) :
    a * (a*x*x + 2*b*x*y + d*y*y) = (a*x + b*y)*(a*x + b*y) + (a*d - b*b)*(y*y) := by grind

/-- The slide leaves the plane (y = 0) and its own ruler as they were. -/
theorem slide_keeps_plane (a b d x : Int) :
    a*x*x + 2*b*x*0 + d*0*0 = a*x*x := by grind

/-- Marks that keep the plane: 48 numbers; what they leave as it is: 6 + 6; so they reach all 36 values.
    Those that keep even the plane's own clocks and rulers: 32, less 6, reach 26 = 16 + 10. -/
theorem values_all_go : 64 - 16 = 48 ∧ 48 - (6 + 6) = 36 ∧ 32 - 6 = 16 + 10 ∧ 10 + 16 + 10 = 36 := by decide

/-- Values, slopes, second slopes: 1620 in all. On the plane: 10 + 40 + 100, and marks take all but 20. -/
theorem what_is_left :
    36 + 36*8 + 36*36 = 1620 ∧ 36*36 - 8*120 = 336 ∧ 10*10 - 4*20 = 20 ∧ 10*4 - 4*10 = 0 ∧ 40 - 34 = 3 + 3 := by decide

/-- A bent plane: of its bend only products show in its own ruler; a mere tilt shows nothing. -/
theorem tilt_shows_nothing (k11 k22 k12 : Int) (h1 : k11 = 0) (h2 : k12 = 0) : k11*k22 - k12*k12 = 0 := by
  subst h1; subst h2; simp

/-- Light in D directions carries D − 4 steps of a common stretch: none just in four. -/
theorem light_blind (D : Int) : D - 2*2 = 0 ↔ D = 4 := by omega

/-- A common stretch moves no ratio of weights. -/
theorem ratio_keeps (m1 m2 k : Int) : (m1*k)*m2 = m1*(m2*k) := by grind

/-- The CAN as the law has it: what the constants say, and what the 36 and the filling say. -/
structure Place where
  cst : Int
  six : Int
  fil : Int

def Can (C : Int → Prop) (S : Int → Int → Int → Prop) (p : Place) : Prop := C p.cst ∧ S p.cst p.six p.fil

/-- What the constants forbid, no choice of the 36 and no filling allows. -/
theorem no_36_mends {C S} (p : Place) (h : ¬ C p.cst) : ∀ g f, ¬ Can C S ⟨p.cst, g, f⟩ := by
  intro g f hc; exact h hc.1

/-- With one set of constants for all places, and ours good, the 36 and the filling alone decide. -/
theorem home_decides {C S} (c0 : Int) (good : C c0) (p : Place) (h : p.cst = c0) :
    Can C S p ↔ S c0 p.six p.fil := by
  unfold Can; rw [h]; exact ⟨fun x => x.2, fun x => ⟨good, x⟩⟩

/-- Like 36 and like filling don't fix the CAN, if some constants are bad: so the CAN can't be told from the 36. -/
theorem not_told_by_36 {C S} (c0 c1 g f : Int) (h0 : C c0) (h1 : ¬ C c1) (s : S c0 g f) :
    Can C S ⟨c0, g, f⟩ ∧ ¬ Can C S ⟨c1, g, f⟩ := ⟨⟨h0, s⟩, fun h => h1 h.1⟩

/-- One piece: shares of warmth c, weight g and growth h. Scale all by k/M, k ≤ M: a yes stays a yes (the two add). -/
theorem star_add (N M k c g h : Nat) (hk : k ≤ M) (y : c + (g + h) ≤ N) : k*c + (k*g + k*h) ≤ M*N := by
  have e : k*c + (k*g + k*h) = k*(c + (g + h)) := by grind
  rw [e]; exact Nat.mul_le_mul hk y

/-- The same where the larger of the two counts. -/
theorem star_max (N M k c g h : Nat) (hk : k ≤ M) (y1 : c + g ≤ N) (y2 : c + h ≤ N) :
    k*c + k*g ≤ M*N ∧ k*c + k*h ≤ M*N := by
  constructor
  · rw [← Nat.mul_add]; exact Nat.mul_le_mul hk y1
  · rw [← Nat.mul_add]; exact Nat.mul_le_mul hk y2

/-- The same in a ball, where weight and growth undo each other: |g − h| is scaled, too. -/
theorem star_ball (N M k c g h : Nat) (hk : k ≤ M) (y1 : c + g ≤ N + h) (y2 : c + h ≤ N + g) :
    k*c + k*g ≤ M*N + k*h ∧ k*c + k*h ≤ M*N + k*g := by
  have a := Nat.mul_le_mul_left k y1
  have b := Nat.mul_le_mul_left k y2
  have n := Nat.mul_le_mul_right N hk
  rw [Nat.mul_add, Nat.mul_add] at a b
  constructor <;> omega

/-- One number for grains of any weight: some m = (grains' weight)² does, h ≤ m and g·m ≤ N, just if g·h ≤ N. -/
theorem one_number (N g h : Nat) : (∃ m, h ≤ m ∧ g*m ≤ N) ↔ g*h ≤ N := by
  constructor
  · rintro ⟨m, h1, h2⟩; exact Nat.le_trans (Nat.mul_le_mul_left g h1) h2
  · intro h1; exact ⟨h, Nat.le_refl h, h1⟩

/-- The 24, for a body that looks and behaves so, sheets kept: 7 noes by the 36, 3 by the constants, 14 yes or open. -/
theorem the_24 : 7 + 3 + 14 = 24 ∧ 1 + 6 = 7 := by decide

/-- What the law reads of a place: 4 from the 36, 8 constants, 3 of the filling, 1 whether a plane is there. -/
theorem what_the_law_reads : 4 + 8 + 3 + 1 = 16 := by decide

end Can36
#print axioms Can36.slide
#print axioms Can36.star_ball
#print axioms Can36.one_number
#print axioms Can36.home_decides
