/- Three905.lean (item 905).  Lean 4 core only.  Whole numbers stand for amounts.
   split_const   : a tie that sees only the difference, and falls apart into one amount for this and one for that, is no tie
   split_line    : on a line, with the sign of the difference kept, it can only grow evenly
   keeps_areas   : a map onto that keeps every area with the centre adds as arrows add (so it is a move of the table's kind)
   third_leg     : three counts are the sides of a triangle just when they are three legs, two by two
   flat          : the first two share all just when the third side is nought and they are alike -/

theorem split_const {P S : Type} (d : P → P → S) (s0 : S) (sym : ∀ x y, d x y = d y x) (self : ∀ x, d x x = s0)
    (f : S → Int) (a b : P → Int) (h : ∀ x y, f (d x y) = a x + b y) : ∀ x y u v, f (d x y) = f (d u v) := by
  have flip : ∀ x y, a x + b y = a y + b x := fun x y => by
    have := h x y; have := h y x; rw [sym y x] at this; omega
  have all : ∀ x, a x + b x = f s0 := fun x => by have := h x x; rw [self x] at this; omega
  intro x y u v
  have h1 := h x y; have h2 := h u v
  have := flip x y; have := flip u v; have := flip x u; have := flip y u
  have := all x; have := all y; have := all u; have := all v
  omega

theorem split_line (f : Int → Int) (a b : Int → Int) (h : ∀ x y, f (x - y) = a x + b y) :
    ∀ s t, f (s + t) + f 0 = f s + f t := by
  intro s t
  have h1 := h (s + t) 0; have h2 := h t t; have h3 := h (s + t) t; have h4 := h t 0
  have e1 : s + t - 0 = s + t := by omega
  have e2 : t - t = 0 := by omega
  have e3 : s + t - t = s := by omega
  have e4 : t - 0 = t := by omega
  rw [e1] at h1; rw [e2] at h2; rw [e3] at h3; rw [e4] at h4
  omega

theorem keeps_areas {V : Type} (add : V → V → V) (om : V → V → Int)
    (lin : ∀ u v w, om (add u v) w = om u w + om v w) (sep : ∀ p q, (∀ w, om p w = om q w) → p = q)
    (f : V → V) (onto : ∀ w, ∃ v, f v = w) (keep : ∀ u v, om (f u) (f v) = om u v) :
    ∀ u v, f (add u v) = add (f u) (f v) := by
  intro u v
  apply sep
  intro w
  obtain ⟨w', rfl⟩ := onto w
  rw [keep, lin, lin, keep, keep]

theorem third_leg (a b c : Int) : (a ≤ b + c ∧ b ≤ a + c ∧ c ≤ a + b) ↔
    ∃ p q r : Int, 0 ≤ p ∧ 0 ≤ q ∧ 0 ≤ r ∧ 2 * a = p + q ∧ 2 * b = p + r ∧ 2 * c = q + r := by
  constructor
  · intro h
    exact ⟨a + b - c, a + c - b, b + c - a, by omega, by omega, by omega, by omega, by omega, by omega⟩
  · rintro ⟨p, q, r, _, _, _, _, _, _⟩
    omega

theorem flat (a b c N : Int) (ha : a = N) (hb : b = N) (h : 0 ≤ c) : (a + b - c = 2 * N ↔ c = 0) := by
  omega

#print axioms split_const
#print axioms split_line
#print axioms keeps_areas
#print axioms third_leg
#print axioms flat
