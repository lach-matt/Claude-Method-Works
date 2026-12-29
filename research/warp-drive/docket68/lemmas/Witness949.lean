/-  Witness949.lean -- item 949: marks that fix a place, and what others may know of it.  Lean 4 core only, no axioms
    added.
    A hidden place in one room of 638's shape is told by x1, x2, x3 (along the walls) and z (down the depth), all
    from nought up.
    Its stretch is W = 1 + g1 x1 + g2 x2 + g3 x3 + g0 z (gravity there: 1/W^2 of ours).  In such a room the length d
    between two
    places obeys cosh(k d) - 1 = k^2 |x - y|^2 / (2 W W'), so "as far from the mark m" for two places reads
    |x - m|^2 * W' = |y - m|^2 * W.  Marks: we at nought, one place a step t_i along each wall. -/
namespace Witness949

theorem zero_of_pos_mul (a c : Rat) (ha : 0 < a) (h : a * c = 0) : c = 0 := by
  rcases Rat.mul_eq_zero.mp h with e | e
  · rw [e] at ha; exact absurd ha (Rat.lt_irrefl)
  · exact e

/-- **Four marks fix a place along the walls**, for any steps and any bend: we, and one place along each of the three
    walls. -/
theorem four_marks_fix (g1 g2 g3 t1 t2 t3 x1 x2 x3 y1 y2 y3 W V : Rat)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h1 : 0 < t1) (h2 : 0 < t2) (h3 : 0 < t3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3) (eV : V = 1 + g1 * y1 + g2 * y2 + g3 * y3)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3) * V = (y1 * y1 + y2 * y2 + y3 * y3) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3) * V = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3) * V = (y1 * y1 + (y2 - t2) * (y2 - t2) + y3 * y3) * W)
    (d3 : (x1 * x1 + x2 * x2 + (x3 - t3) * (x3 - t3)) * V = (y1 * y1 + y2 * y2 + (y3 - t3) * (y3 - t3)) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 := by
  have a1 : t1 * (2 * (x1 * V - y1 * W) - t1 * (V - W)) = 0 := by grind
  have a2 : t2 * (2 * (x2 * V - y2 * W) - t2 * (V - W)) = 0 := by grind
  have a3 : t3 * (2 * (x3 * V - y3 * W) - t3 * (V - W)) = 0 := by grind
  have b1 := zero_of_pos_mul _ _ h1 a1
  have b2 := zero_of_pos_mul _ _ h2 a2
  have b3 := zero_of_pos_mul _ _ h3 a3
  have c : (2 + g1 * t1 + g2 * t2 + g3 * t3) * (V - W) = 0 := by grind
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 := by grind
  have e : V - W = 0 := zero_of_pos_mul _ _ p c
  have eq : V = W := by grind
  subst eq
  refine ⟨?_, ?_, ?_⟩
  · have : V * (x1 - y1) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x2 - y2) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x3 - y3) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind

/-- **They never lie on one straight sheet.**  A sheet A|x|^2 + B.x + C = 0 of the drawing is straight in the room
    just if
    2A = g.B.  One that holds all four marks is the empty one, whatever the steps. -/
theorem never_on_one_sheet (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C : Rat) (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2)
    (hg3 : 0 ≤ g3 * t3)
    (h1 : 0 < t1) (h2 : 0 < t2) (h3 : 0 < t3) (straight : 2 * A = g1 * B1 + g2 * B2 + g3 * B3) (m0 : C = 0)
    (m1 : A * (t1 * t1) + B1 * t1 + C = 0) (m2 : A * (t2 * t2) + B2 * t2 + C = 0)
    (m3 : A * (t3 * t3) + B3 * t3 + C = 0) :
    A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 := by
  have b1 := zero_of_pos_mul t1 (A * t1 + B1) h1 (by grind)
  have b2 := zero_of_pos_mul t2 (A * t2 + B2) h2 (by grind)
  have b3 := zero_of_pos_mul t3 (A * t3 + B3) h3 (by grind)
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 := by grind
  have a := zero_of_pos_mul _ A p (by grind)
  subst a
  grind

/-- **Gravity's strength is worth one mark.**  If two places have one strength (W alike) then we and two places along
    two walls
    are enough. -/
theorem strength_is_a_mark (g1 g2 g3 t1 t2 x1 x2 x3 y1 y2 y3 W : Rat) (h1 : 0 < t1) (h2 : 0 < t2) (hg : 0 < g3)
    (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3) (eV : W = 1 + g1 * y1 + g2 * y2 + g3 * y3)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3) * W = (y1 * y1 + y2 * y2 + y3 * y3) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3) * W = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3) * W = (y1 * y1 + (y2 - t2) * (y2 - t2) + y3 * y3) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 := by
  have a1 : W * (t1 * (x1 - y1)) = 0 := by grind
  have a2 : W * (t2 * (x2 - y2)) = 0 := by grind
  have c1 := zero_of_pos_mul _ _ h1 (zero_of_pos_mul _ _ hW a1)
  have c2 := zero_of_pos_mul _ _ h2 (zero_of_pos_mul _ _ hW a2)
  have a3 : g3 * (x3 - y3) = 0 := by grind
  have c3 := zero_of_pos_mul _ _ hg a3
  exact ⟨by grind, by grind, by grind⟩

/-- **With the depth in, a fifth mark** z0 down the depth fixes all four; the four on our plane, z0 left out, leave z
    and -z. -/
theorem five_marks_fix (g0 g1 g2 g3 z0 t1 t2 t3 x1 x2 x3 z y1 y2 y3 u W V : Rat) (hg0 : 0 ≤ g0 * z0)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h0 : 0 < z0) (h1 : 0 < t1)
    (h2 : 0 < t2) (h3 : 0 < t3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3 + g0 * z) (eV : V = 1 + g1 * y1 + g2 * y2 + g3 * y3 + g0 * u)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3 + z * z) * V = (y1 * y1 + y2 * y2 + y3 * y3 + u * u) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3 + z * z) * V = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3 + u *
    u) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3 + z * z) * V = (y1 * y1
    + (y2 - t2) * (y2 - t2) + y3 * y3 + u * u) * W)
    (d3 : (x1 * x1 + x2 * x2 + (x3 - t3) * (x3 - t3) + z * z) * V = (y1 * y1 + y2 * y2
    + (y3 - t3) * (y3 - t3) + u * u) * W)
    (d4 : (x1 * x1 + x2 * x2 + x3 * x3 + (z - z0) * (z - z0)) * V = (y1 * y1 + y2 * y2 + y3 * y3
    + (u - z0) * (u - z0)) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 ∧ z = u := by
  have b1 := zero_of_pos_mul t1 (2 * (x1 * V - y1 * W) - t1 * (V - W)) h1 (by grind)
  have b2 := zero_of_pos_mul t2 (2 * (x2 * V - y2 * W) - t2 * (V - W)) h2 (by grind)
  have b3 := zero_of_pos_mul t3 (2 * (x3 * V - y3 * W) - t3 * (V - W)) h3 (by grind)
  have b4 := zero_of_pos_mul z0 (2 * (z * V - u * W) - z0 * (V - W)) h0 (by grind)
  have c : (2 + g1 * t1 + g2 * t2 + g3 * t3 + g0 * z0) * (V - W) = 0 := by grind
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 + g0 * z0 := by grind
  have e := zero_of_pos_mul _ _ p c
  have eq : V = W := by grind
  subst eq
  have f1 := zero_of_pos_mul V (x1 - y1) hW (by grind)
  have f2 := zero_of_pos_mul V (x2 - y2) hW (by grind)
  have f3 := zero_of_pos_mul V (x3 - y3) hW (by grind)
  have f4 := zero_of_pos_mul V (z - u) hW (by grind)
  exact ⟨by grind, by grind, by grind, by grind⟩

/-- Two further places lie nearer to each other than to us just if gravity there is under a quarter of ours (stretch
    over 2). -/
theorem nearer_to_each_other (W : Rat) (h : 0 < W) : (2 * W < W * W) ↔ 2 < W := by
  constructor
  · intro k
    have : 0 < W * (W - 2) := by grind
    by_cases q : 2 < W
    · exact q
    · have : 0 ≤ W * (2 - W) := Rat.mul_nonneg (by grind) (by grind)
      grind
  · intro k
    have : 0 < W * (W - 2) := Rat.mul_pos h (by grind)
    grind

/-! ### the eight corners: which four fix a place; names -/
def corners : List (Int × Int × Int) := [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
def vol (a b c d : Int × Int × Int) : Int :=
  let u := (b.1 - a.1, b.2.1 - a.2.1, b.2.2 - a.2.2)
  let v := (c.1 - a.1, c.2.1 - a.2.1, c.2.2 - a.2.2)
  let w := (d.1 - a.1, d.2.1 - a.2.1, d.2.2 - a.2.2)
  u.1 * (v.2.1 * w.2.2 - v.2.2 * w.2.1) - u.2.1 * (v.1 * w.2.2 - v.2.2 * w.1) + u.2.2 * (v.1 * w.2.1 - v.2.1 * w.1)
def picks : Nat → List α → List (List α)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | n + 1, x :: xs => (picks n xs).map (x :: ·) ++ picks (n + 1) xs
def good : List (Int × Int × Int) → Bool
  | [a, b, c, d] => vol a b c d != 0
  | _ => false
def turns (p : Nat × Nat × Nat) : List (Nat × Nat × Nat) :=
  [p, (p.2.1, p.2.2, p.1), (p.2.2, p.1, p.2.1), (p.2.1, p.1, p.2.2), (p.1, p.2.2, p.2.1), (p.2.2, p.2.1, p.1)]
/-- of the 70 sets of four corners 58 fix a place, 12 don't -/
theorem fifty_eight : (picks 4 corners).length = 70 ∧ ((picks 4 corners).filter good).length = 58 := by decide

/-- marks without names leave six spots, three, or one; and a hand (only the first three turns) doesn't help on a
    wall's line -/
theorem names : (turns (1,2,3)).eraseDups.length = 6 ∧ (turns (1,1,3)).eraseDups.length = 3
    ∧ (turns (1,1,1)).eraseDups.length = 1
    ∧ ((turns (1,2,3)).take 3).eraseDups.length = 3 ∧ (turns (1,0,0)).eraseDups.length = 3
    ∧ ((turns (1,0,0)).take 3).eraseDups.length = 3 := by decide

/-! ### having: at most one -/
/-- f, h: the parts of the stream that two places get.  Without a word back a place can use 2f - 1 of the share:
    never two of them. -/
theorem at_most_one_has (f h : Rat) (s : f + h ≤ 1) : ¬ (0 < 2 * f - 1 ∧ 0 < 2 * h - 1) := by
  intro ⟨a, b⟩; grind

/-- k places that get alike, two or more: none can use anything without a word back -/
theorem alike_none (k f : Rat) (hk : 2 ≤ k) (h : k * f = 1) (hf : 0 ≤ f) : 2 * f - 1 ≤ 0 := by
  have : 0 ≤ (k - 2) * f := Rat.mul_nonneg (by grind) hf
  grind

/-- the write's glow on k places' lanes: root k of the list.  The hole alone keeps (2 - root k)/2 with n: nought from
    four on -/
theorem nought_from_four (s k : Rat) (hs : 0 ≤ s) (h : s * s = k) : (2 - s ≤ 0) ↔ 4 ≤ k := by
  constructor
  · intro a
    have : 0 ≤ (s - 2) * (s + 2) := Rat.mul_nonneg (by grind) (by grind)
    grind
  · intro a
    by_cases q : 2 ≤ s
    · grind
    · have : 0 ≤ (2 - s) * (s + 2) := Rat.mul_nonneg (by grind) (by grind)
      have z : (2 - s) * (s + 2) = 0 := by grind
      rcases Rat.mul_eq_zero.mp z with e | e <;> grind

end Witness949

/- broken copies, each of which must be refused
--BAD theorem b1 (g1 g2 g3 t1 t2 t3 x1 x2 x3 y1 y2 y3 W V : Rat)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h1 : 0 < t1) (h2 : 0 < t2) (h3 : 0 < t3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3) (eV : V = 1 + g1 * y1 + g2 * y2 + g3 * y3)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3) * V = (y1 * y1 + y2 * y2 + y3 * y3) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3) * V = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3) * V = (y1 * y1 + (y2 - t2) * (y2 - t2) + y3 * y3) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 := by
  have a1 : t1 * (2 * (x1 * V - y1 * W) - t1 * (V - W)) = 0 := by grind
  have a2 : t2 * (2 * (x2 * V - y2 * W) - t2 * (V - W)) = 0 := by grind
  have a3 : t3 * (2 * (x3 * V - y3 * W) - t3 * (V - W)) = 0 := by grind
  have b1 := zero_of_pos_mul _ _ h1 a1
  have b2 := zero_of_pos_mul _ _ h2 a2
  have b3 := zero_of_pos_mul _ _ h3 a3
  have c : (2 + g1 * t1 + g2 * t2 + g3 * t3) * (V - W) = 0 := by grind
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 := by grind
  have e : V - W = 0 := zero_of_pos_mul _ _ p c
  have eq : V = W := by grind
  subst eq
  refine ⟨?_, ?_, ?_⟩
  · have : V * (x1 - y1) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x2 - y2) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x3 - y3) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
--END (three marks only)
--BAD theorem b2 (g1 g2 g3 t1 t2 t3 x1 x2 x3 y1 y2 y3 W V : Rat)
    (h1 : 0 < t1) (h2 : 0 < t2) (h3 : 0 < t3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3) (eV : V = 1 + g1 * y1 + g2 * y2 + g3 * y3)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3) * V = (y1 * y1 + y2 * y2 + y3 * y3) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3) * V = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3) * V = (y1 * y1 + (y2 - t2) * (y2 - t2) + y3 * y3) * W)
    (d3 : (x1 * x1 + x2 * x2 + (x3 - t3) * (x3 - t3)) * V = (y1 * y1 + y2 * y2 + (y3 - t3) * (y3 - t3)) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 := by
  have a1 : t1 * (2 * (x1 * V - y1 * W) - t1 * (V - W)) = 0 := by grind
  have a2 : t2 * (2 * (x2 * V - y2 * W) - t2 * (V - W)) = 0 := by grind
  have a3 : t3 * (2 * (x3 * V - y3 * W) - t3 * (V - W)) = 0 := by grind
  have b1 := zero_of_pos_mul _ _ h1 a1
  have b2 := zero_of_pos_mul _ _ h2 a2
  have b3 := zero_of_pos_mul _ _ h3 a3
  have c : (2 + g1 * t1 + g2 * t2 + g3 * t3) * (V - W) = 0 := by grind
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 := by grind
  have e : V - W = 0 := zero_of_pos_mul _ _ p c
  have eq : V = W := by grind
  subst eq
  refine ⟨?_, ?_, ?_⟩
  · have : V * (x1 - y1) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x2 - y2) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
  · have : V * (x3 - y3) = 0 := by grind
    have := zero_of_pos_mul _ _ hW this; grind
--END (walls that pull)
--BAD theorem b3 (g1 g2 g3 t1 t2 t3 A B1 B2 B3 C : Rat) (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3)
    (h1 : 0 < t1) (h2 : 0 < t2) (h3 : 0 < t3) (m0 : C = 0)
    (m1 : A * (t1 * t1) + B1 * t1 + C = 0) (m2 : A * (t2 * t2) + B2 * t2 + C = 0)
    (m3 : A * (t3 * t3) + B3 * t3 + C = 0) :
    A = 0 ∧ B1 = 0 ∧ B2 = 0 ∧ B3 = 0 := by
  have b1 := zero_of_pos_mul t1 (A * t1 + B1) h1 (by grind)
  have b2 := zero_of_pos_mul t2 (A * t2 + B2) h2 (by grind)
  have b3 := zero_of_pos_mul t3 (A * t3 + B3) h3 (by grind)
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 := by grind
  have a := zero_of_pos_mul _ A p (by grind)
  subst a
  grind
--END (any round sheet)
--BAD theorem b4 (g1 g2 g3 t1 t2 x1 x2 x3 y1 y2 y3 W : Rat) (h1 : 0 < t1) (h2 : 0 < t2) (hg : 0 ≤ g3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3) (eV : W = 1 + g1 * y1 + g2 * y2 + g3 * y3)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3) * W = (y1 * y1 + y2 * y2 + y3 * y3) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3) * W = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3) * W = (y1 * y1 + (y2 - t2) * (y2 - t2) + y3 * y3) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 := by
  have a1 : W * (t1 * (x1 - y1)) = 0 := by grind
  have a2 : W * (t2 * (x2 - y2)) = 0 := by grind
  have c1 := zero_of_pos_mul _ _ h1 (zero_of_pos_mul _ _ hW a1)
  have c2 := zero_of_pos_mul _ _ h2 (zero_of_pos_mul _ _ hW a2)
  have a3 : g3 * (x3 - y3) = 0 := by grind
  have c3 := zero_of_pos_mul _ _ hg a3
  exact ⟨by grind, by grind, by grind⟩
--END (a third wall without bend)
--BAD theorem b5 (g0 g1 g2 g3 z0 t1 t2 t3 x1 x2 x3 z y1 y2 y3 u W V : Rat) (hg0 : 0 ≤ g0 * z0)
    (hg1 : 0 ≤ g1 * t1) (hg2 : 0 ≤ g2 * t2) (hg3 : 0 ≤ g3 * t3) (h0 : 0 < z0) (h1 : 0 < t1)
    (h2 : 0 < t2) (h3 : 0 < t3) (hW : 0 < W)
    (eW : W = 1 + g1 * x1 + g2 * x2 + g3 * x3 + g0 * z) (eV : V = 1 + g1 * y1 + g2 * y2 + g3 * y3 + g0 * u)
    (d0 : (x1 * x1 + x2 * x2 + x3 * x3 + z * z) * V = (y1 * y1 + y2 * y2 + y3 * y3 + u * u) * W)
    (d1 : ((x1 - t1) * (x1 - t1) + x2 * x2 + x3 * x3 + z * z) * V = ((y1 - t1) * (y1 - t1) + y2 * y2 + y3 * y3 + u *
    u) * W)
    (d2 : (x1 * x1 + (x2 - t2) * (x2 - t2) + x3 * x3 + z * z) * V = (y1 * y1
    + (y2 - t2) * (y2 - t2) + y3 * y3 + u * u) * W)
    (d3 : (x1 * x1 + x2 * x2 + (x3 - t3) * (x3 - t3) + z * z) * V = (y1 * y1 + y2 * y2
    + (y3 - t3) * (y3 - t3) + u * u) * W) :
    x1 = y1 ∧ x2 = y2 ∧ x3 = y3 ∧ z = u := by
  have b1 := zero_of_pos_mul t1 (2 * (x1 * V - y1 * W) - t1 * (V - W)) h1 (by grind)
  have b2 := zero_of_pos_mul t2 (2 * (x2 * V - y2 * W) - t2 * (V - W)) h2 (by grind)
  have b3 := zero_of_pos_mul t3 (2 * (x3 * V - y3 * W) - t3 * (V - W)) h3 (by grind)
  have b4 := zero_of_pos_mul z0 (2 * (z * V - u * W) - z0 * (V - W)) h0 (by grind)
  have c : (2 + g1 * t1 + g2 * t2 + g3 * t3 + g0 * z0) * (V - W) = 0 := by grind
  have p : 0 < 2 + g1 * t1 + g2 * t2 + g3 * t3 + g0 * z0 := by grind
  have e := zero_of_pos_mul _ _ p c
  have eq : V = W := by grind
  subst eq
  have f1 := zero_of_pos_mul V (x1 - y1) hW (by grind)
  have f2 := zero_of_pos_mul V (x2 - y2) hW (by grind)
  have f3 := zero_of_pos_mul V (x3 - y3) hW (by grind)
  have f4 := zero_of_pos_mul V (z - u) hW (by grind)
  exact ⟨by grind, by grind, by grind, by grind⟩
--END (the fifth left out)
--BAD theorem b6 (W : Rat) (h : 0 < W) : (2 * W < W * W) ↔ 1 < W := by
  constructor
  · intro k
    have : 0 < W * (W - 2) := by grind
    by_cases q : 2 < W
    · exact q
    · have : 0 ≤ W * (2 - W) := Rat.mul_nonneg (by grind) (by grind)
      grind
  · intro k
    have : 0 < W * (W - 2) := Rat.mul_pos h (by grind)
    grind
--END (at a half of our stretch)
--BAD theorem b7 : (picks 4 corners).length = 70 ∧ ((picks 4 corners).filter good).length = 64 := by decide
--END (all but the faces)
--BAD theorem b8 : (turns (1,2,3)).eraseDups.length = 6 ∧ (turns (1,1,3)).eraseDups.length = 3
    ∧ (turns (1,1,1)).eraseDups.length = 1
    ∧ ((turns (1,2,3)).take 3).eraseDups.length = 3 ∧ (turns (1,0,0)).eraseDups.length = 3
    ∧ ((turns (1,0,0)).take 3).eraseDups.length = 1 := by decide
--END (a hand names the walls)
--BAD theorem b9 (f h : Rat) (s : f + h ≤ 2) : ¬ (0 < 2 * f - 1 ∧ 0 < 2 * h - 1) := by
  intro ⟨a, b⟩; grind
--END (two may have it)
--BAD theorem b10 (k f : Rat) (hk : 1 ≤ k) (h : k * f = 1) (hf : 0 ≤ f) : 2 * f - 1 ≤ 0 := by
  have : 0 ≤ (k - 2) * f := Rat.mul_nonneg (by grind) hf
  grind
--END (one place alone)
--BAD theorem b11 (s k : Rat) (hs : 0 ≤ s) (h : s * s = k) : (2 - s ≤ 0) ↔ 3 ≤ k := by
  constructor
  · intro a
    have : 0 ≤ (s - 2) * (s + 2) := Rat.mul_nonneg (by grind) (by grind)
    grind
  · intro a
    by_cases q : 2 ≤ s
    · grind
    · have : 0 ≤ (2 - s) * (s + 2) := Rat.mul_nonneg (by grind) (by grind)
      have z : (2 - s) * (s + 2) = 0 := by grind
      rcases Rat.mul_eq_zero.mp z with e | e <;> grind
--END (nought from three)
-/
