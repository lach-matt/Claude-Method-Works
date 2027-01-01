/- Second reader of item 1023 (Lean core only).  What the page calls exact, put so that it can fail. -/

theorem sq_nonneg' (s : Int) : 0 ≤ s * s := by
  rcases Int.le_total 0 s with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
    rwa [Int.neg_mul_neg] at this

/-- A field that stands still, of any strength and any shape: an electron's step squared is its rest energy squared
    and a square beside it. So no step lies between minus and plus the rest energy, and no pair comes for nothing. -/
theorem still_field_keeps_the_gap (m s e : Int) (h : e * e = m * m + s * s) : m * m ≤ e * e := by
  have := sq_nonneg' s; omega

/-- The W: a whole turn takes the field's own off. Past the W's weight squared its step squared lies below nought. -/
theorem the_w_does_not (m2 b : Int) (h : m2 < b) : m2 - b < 0 := by omega

/-- Lines at an edge: those that come in and those that go out. -/
structure Edge where
  into : Nat
  outof : Nat
def net (e : Edge) : Int := (e.outof : Int) - e.into
def through (e : Edge) : Nat := e.into + e.outof

/-- The net count says nothing of lines that only run through (1020): these can go without any end of a line. -/
theorem net_is_silent (n k : Nat) : net ⟨k, n + k⟩ = net ⟨0, n⟩ := by simp only [net]; omega
theorem and_they_can_go : net ⟨5, 5⟩ = net ⟨0, 0⟩ ∧ through ⟨5, 5⟩ ≠ through ⟨0, 0⟩ := by decide

/-- print's lanes near the hole, a family, in sixths of a line: (sense, charge of the weak force's light x 6, members) -/
def lanes : List (String × Int × Nat × Nat) :=
  [("q", 1, 1, 6), ("u", -1, 4, 3), ("d", 1, 2, 3), ("l", -1, 3, 2), ("e", 1, 6, 1)]
def out (half : Int) : List (String × Int × Nat × Nat) := lanes.filter (fun x => x.2.1 == half)
def count (L : List (String × Int × Nat × Nat)) : Nat := (L.map (fun x => x.2.2.1 * x.2.2.2)).foldl (· + ·) 0
theorem as_many_each_way : count (out 1) = 18 ∧ count (out (-1)) = 18 := by decide
/-- but not the same kinds: the lane that neutrinos share is at one half alone -/
theorem halves_are_unlike : (out (-1)).any (fun x => x.1 == "l") = true ∧ (out 1).any (fun x => x.1 == "l") = false := by decide

/-- c(n) under «its matter is of our kinds or of our kinds turned»: one body's count less here and a turned body there
    is two bodies' count short, and not nought. So reading (A) of 1013 may not rest on such words. -/
theorem turned_kind_breaks_A (body : Int) (h : body ≠ 0) : (-body) + (-body) ≠ 0 := by omega

/-- the part of light's wave that is charge, L/(L + K N): more lines, less of it -/
theorem more_lines_less (L a b : Nat) (h : a ≤ b) : L * (L + a) ≤ L * (L + b) := Nat.mul_le_mul_left L (by omega)

/-- the edge's pair: charge and energy by the far clock come to nought, whichever of the two goes off -/
theorem edge_pair (q w : Int) : q + (-q) = 0 ∧ w + (-w) = 0 := by omega
