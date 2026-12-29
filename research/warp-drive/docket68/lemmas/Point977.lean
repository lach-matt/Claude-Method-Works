/- Point977.lean -- item 977: the algebra behind POINT-977.md.  Lean 4 core only, no library.
   Run: lean Point977.lean   (point_977.py --lean also runs six broken copies, which have to be refused) -/

/-- light settles the shape at a spot, up to one factor: a form that is nought on light's rays is light's own form -/
theorem cone_fixes (a00 a11 a22 a33 a01 a02 a03 a12 a13 a23 : Int)
    (h : ∀ t x y z : Int, t*t = x*x + y*y + z*z →
      a00*(t*t) + a11*(x*x) + a22*(y*y) + a33*(z*z) + 2*(a01*(t*x)) + 2*(a02*(t*y)) + 2*(a03*(t*z))
        + 2*(a12*(x*y)) + 2*(a13*(x*z)) + 2*(a23*(y*z)) = 0) :
    a11 = -a00 ∧ a22 = -a00 ∧ a33 = -a00 ∧ a01 = 0 ∧ a02 = 0 ∧ a03 = 0 ∧ a12 = 0 ∧ a13 = 0 ∧ a23 = 0 := by
  have p1 := h 1 1 0 0 (by decide)
  have p2 := h 1 (-1) 0 0 (by decide)
  have p3 := h 1 0 1 0 (by decide)
  have p4 := h 1 0 (-1) 0 (by decide)
  have p5 := h 1 0 0 1 (by decide)
  have p6 := h 1 0 0 (-1) (by decide)
  have p7 := h 5 3 4 0 (by decide)
  have p8 := h 5 3 0 4 (by decide)
  have p9 := h 5 0 3 4 (by decide)
  simp only [Int.mul_one, Int.one_mul, Int.mul_zero, Int.zero_mul, Int.add_zero] at p1 p2 p3 p4 p5 p6 p7 p8 p9
  omega

/-- one clock then settles the factor: with a00 told, all ten numbers are told -/
theorem clock_settles (a00 a11 a22 a33 b00 b11 b22 b33 : Int) (ha : a11 = -a00 ∧ a22 = -a00 ∧ a33 = -a00)
    (hb : b11 = -b00 ∧ b22 = -b00 ∧ b33 = -b00) (clock : a00 = b00) : a11 = b11 ∧ a22 = b22 ∧ a33 = b33 := by
  omega

/-- a sky flat inside, in a room of one even bend, lies bent alike every way: so its push fits the pull -/
theorem flat_fits (a b d c : Int) (hc : c ≠ 0) (h1 : a*b = c) (h2 : a*d = c) (h3 : b*d = c) : a = b ∧ b = d := by
  have ha : a ≠ 0 := by intro h; rw [h, Int.zero_mul] at h1; exact hc h1.symm
  have hd : d ≠ 0 := by intro h; rw [h, Int.mul_zero] at h2; exact hc h2.symm
  exact ⟨Int.eq_of_mul_eq_mul_right hd (h2.trans h3.symm), Int.eq_of_mul_eq_mul_left ha (h1.trans h2.symm)⟩

/-- which way it lies can't be told: bent the other way it looks the same from inside -/
theorem mirror_same (a b : Int) : (-a)*(-b) = a*b := Int.neg_mul_neg a b

/-- a sharp top of the wave is a push above nought (slopes of the pace's logarithm, right less left, turned round) -/
theorem top_is_push (left right : Int) (l : 0 < left) (r : right < 0) : 0 < left - right := by omega

/-- but a push needn't be a top: a plane on the slope -/
theorem push_no_top : ∃ left right : Int, 0 < left - right ∧ ¬ (0 < left ∧ right < 0) := ⟨3, 1, by decide, by decide⟩

/-- where no push is, the wave has no kink -/
theorem no_push_no_kink (left right : Int) (h : left - right = 0) : left = right := by omega

/-- the heaviest answer first: at strong shaking only what sits at our own place answers, so it can be told -/
theorem first_bead (m m' C : Int) (h : ∀ x : Int, 0 ≤ x → m*x - m'*x ≤ C ∧ m'*x - m*x ≤ C) : m = m' := by
  have hC : 0 ≤ C := by have := (h 0 (by decide)).1; simp at this; exact this
  have h1 := h (C+1) (by omega)
  rw [← Int.sub_mul, ← Int.sub_mul] at h1
  rcases Int.lt_trichotomy m m' with hlt | heq | hgt
  · have : 1*(C+1) ≤ (m'-m)*(C+1) := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega
  · exact heq
  · have : 1*(C+1) ≤ (m-m')*(C+1) := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega

/-- two beads and the gap between them are heard whole.  Its answer to a shake of strength x is
    m x + n x / (1 + g n x); told alike at every x (by the three coefficients it has), it is the same string -/
theorem two_beads (m n g m' n' g' : Int) (hg : g ≠ 0) (hn : n ≠ 0)
    (s1 : m + n = m' + n') (s2 : g*n = g'*n') (s3 : m*(g*n) = m'*(g'*n')) : m = m' ∧ n = n' ∧ g = g' := by
  have hgn : g*n ≠ 0 := Int.mul_ne_zero hg hn
  have hm : m = m' := by rw [← s2] at s3; exact Int.eq_of_mul_eq_mul_right hgn s3
  have hnn : n = n' := by omega
  refine ⟨hm, hnn, ?_⟩
  rw [← hnn] at s2
  exact Int.eq_of_mul_eq_mul_right hn s2

/-- unlike sides can't be parted: only the sum of the two sides' answers is heard -/
theorem sides_hidden : ∃ l r l' r' : Int × Int, l ≠ l' ∧ l ≠ r' ∧ l.1 + r.1 = l'.1 + r'.1 ∧ l.2 + r.2 = l'.2 + r'.2 :=
  ⟨(1, 1), (1, 2), (2, 1), (0, 2), by decide⟩

/-- a step in depth is a change of size, exactly, only when the pace falls off in a straight line -/
theorem size_means_even (F : Int → Int) (h : ∀ s u : Int, F (s*u) = s * F u) : ∀ u, F u = u * F 1 := by
  intro u; have := h u 1; rwa [Int.mul_one] at this

/-- the first moment of the count of rows -/
theorem rows_add_up : 6 + 19 + 7 + 3 + 3 + 31 = 69 ∧ 6 + 19 + 3 = 28 ∧ 28 + 7 = 35 := by decide
theorem parts_add_up : (6+2) + (19+19) + (3+6) + 3 + (7+4) = 69 ∧ 69 - (7+4) = 58 := by decide

/-- POINT is weaker than L088: a world that has the one and not the other -/
structure World where
  further : Bool
  onePlace : Bool
  farReach : Bool
  bendsIn : Bool
  endless : Bool
def Point (w : World) : Prop := w.further = true ∧ w.onePlace = true ∧ w.farReach = true
def Sheet (w : World) : Prop := Point w ∧ w.bendsIn = true ∧ w.endless = true
theorem sheet_gives_point (w : World) (h : Sheet w) : Point w := h.1
theorem point_not_sheet : ∃ w, Point w ∧ ¬ Sheet w :=
  ⟨⟨true, true, true, false, false⟩, by simp [Point], by simp [Sheet]⟩
