/- Find968G.lean (item 968, gravity in the bulk). Lean 4 core, no libraries.
   Words: al, be = the two extra terms that shape alone allows in eight directions;
   f(x,y,z,w,v) = 2 + 8 al e2 + 144 be e4 = how the push of one part of gravity answers its motion,
   when the other five ways grow at the rates x, y, z, w, v (find_968_G.py, g02 to g04). -/

def e2 (x y z w v : Rat) : Rat := x*y + x*z + x*w + x*v + y*z + y*w + y*v + z*w + z*v + w*v
def e4 (x y z w v : Rat) : Rat := x*y*z*w + x*y*z*v + x*y*w*v + x*z*w*v + y*z*w*v
def f (al be x y z w v : Rat) : Rat := 2 + 8*al*e2 x y z w v + 144*be*e4 x y z w v

/-- Any extra term, of either sign, has a motion whose push is nought: there the push doesn't say how it goes on. -/
theorem push_fails (al be : Rat) (h : al ≠ 0 ∨ be ≠ 0) : ∃ x y z w v : Rat, f al be x y z w v = 0 := by
  by_cases ha : al = 0
  · have hb : be ≠ 0 := by
      cases h with
      | inl h => exact absurd ha h
      | inr h => exact h
    refine ⟨1, 1, 1, -(2 * (144*be)⁻¹), 0, ?_⟩
    have hi : (144*be) * (144*be)⁻¹ = 1 := Rat.mul_inv_cancel _ (by grind)
    subst ha
    simp only [f, e2, e4]
    grind
  · refine ⟨1, -(2 * (8*al)⁻¹), 0, 0, 0, ?_⟩
    have hi : (8*al) * (8*al)⁻¹ = 1 := Rat.mul_inv_cancel _ (by grind)
    simp only [f, e2, e4]
    grind

/-- Without them it never happens: by Einstein's law each push fixes its motion, at every bend. -/
theorem push_holds (x y z w v : Rat) : f 0 0 x y z w v ≠ 0 := by
  simp only [f]; grind

/-- So: every push fixes its motion at every bend just when both extra terms are nought. -/
theorem only_einstein (al be : Rat) : (∀ x y z w v : Rat, f al be x y z w v ≠ 0) ↔ (al = 0 ∧ be = 0) := by
  constructor
  · intro h
    by_cases ha : al = 0
    · by_cases hb : be = 0
      · exact ⟨ha, hb⟩
      · obtain ⟨x, y, z, w, v, hx⟩ := push_fails al be (Or.inr hb)
        exact absurd hx (h x y z w v)
    · obtain ⟨x, y, z, w, v, hx⟩ := push_fails al be (Or.inl ha)
      exact absurd hx (h x y z w v)
  · intro ⟨ha, hb⟩ x y z w v
    subst ha; subst hb
    exact push_holds x y z w v

/-- Bare edges and bare corners in the crossing of 638 leave no extra term
    (edge: 320 k1 k2 (al - 18 be s), corner: 4608 be k1 k2 k3; g08). -/
theorem bare_edges (al be k1 k2 k3 s : Rat) (h1 : k1 ≠ 0) (h2 : k2 ≠ 0) (h3 : k3 ≠ 0)
    (corner : 4608*be*k1*k2*k3 = 0) (edge : 320*k1*k2*(al - 18*be*s) = 0) : al = 0 ∧ be = 0 := by
  have hb : be = 0 := by
    have := corner
    grind
  subst hb
  constructor
  · grind
  · rfl

/-- One bend in all rooms, sheets straight, both pushing: the slope's square is alike only at right angles. -/
theorem right_angles (k1 k2 c : Rat) (h1 : k1 ≠ 0) (h2 : k2 ≠ 0)
    (h : k1*k1 + 2*k1*k2*c + k2*k2 = k1*k1 - 2*k1*k2*c + k2*k2) : c = 0 := by
  grind

/-- The books of the eight ties close with something that carries flow s only if its pace is gravity's (squares). -/
theorem one_pace (cg cm s : Rat) (hs : s ≠ 0) (h : cm*s = cg*s) : cm = cg := by
  grind

/-- Two unlike marks on one law: what is alike in the ties at two paces carries no flow at all. -/
theorem no_flow (cg cm s : Rat) (hne : cm ≠ cg) (h : cm*s = cg*s) : s = 0 := by
  grind

/-- The known kinds in a skin's bend term, in units of one plain number-field: 4 + 45 - 4*12 = 1;
    with the Higgs tied to the bend by xi: 1 - 24 xi. -/
theorem kinds : (4 : Int) + 45 - 4*12 = 1 := by decide
theorem kinds_xi (xi : Rat) : 4*(1 - 6*xi) + 45 - 48 = 0 ↔ xi = 1/24 := by grind

/-- Unlike pushes with the same bend solve the law as well: 1,1,7,7 against 5,5,5,5 (squares sum to 100). -/
theorem unlike : (1*1 + 1*1 + 7*7 + 7*7 : Int) = 5*5 + 5*5 + 5*5 + 5*5 ∧ (1*1*7*7 : Int) < 5*5*5*5 := by decide
