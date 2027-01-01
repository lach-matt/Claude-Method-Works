/- CHARGES-1005: the exact steps on counts of lines (Lean core only).  Whole numbers: lines through a skin, in = plus.
   A skin is made of tiles; what changes the lines through a tile runs round its rim (Faraday's law, no loose poles). -/

/-- Each side of a tile of a closed skin is the side of one neighbour too, run the other way. So all changes cancel. -/
theorem closed_skin_keeps {S : Type} (run : S → Int) (sides : List S) :
    (sides.map run).sum + (sides.map (fun s => - run s)).sum = 0 := by
  induction sides with
  | nil => rfl
  | cons a t ih => simp only [List.map_cons, List.sum_cons]; omega

/-- a cube's skin: the six faces' changes, by its twelve edges -/
theorem cube_keeps (a b c d e f g h i j k l : Int) :
    (a + b - c - d) + (-e - f + g + h) + (e + i - a - j) + (f + k - b - i) + (c + l - k - g) + (d + j - h - l) = 0 := by
  omega

/-- One hole, nothing else in the skin, no lines before: none now. `far` is what the far skin counts. -/
theorem lone_hole_has_none (before far hole poles : Int) (kept : far = before) (none : before = 0)
    (all : far = hole + poles) (no_poles : poles = 0) : hole = 0 := by omega

/-- With poles: as many of the other kind stay outside. -/
theorem others_stay_outside (far hole poles : Int) (kept : far = 0) (all : far = hole + poles) : poles = - hole := by omega

/-- Two holes joined by the same two planes, lines through both: each sky counts nought, and no pole is needed. -/
theorem two_holes (n ours_a ours_b theirs_a theirs_b : Int) (a : theirs_a = - ours_a) (b : theirs_b = - ours_b)
    (ha : ours_a = n) (sky : ours_a + ours_b = 0) : ours_b = - n ∧ theirs_a + theirs_b = 0 := by omega

/-- One sheet through the hole: in here is out there; the sum over both skies is nought by itself. -/
theorem in_is_out (ours theirs : Int) (one_sheet : ours + theirs = 0) : theirs = - ours := by omega

/-- Two planes with lines n1, n2, and the bulk between: the two are alike just when no line ends its run between them. -/
theorem alike_iff_none_between (n1 n2 between : Int) (b : between = n2 - n1) : n1 = n2 ↔ between = 0 := by omega

/-- what holds goes by the square of what crosses, so it is over nought as soon as a line crosses, net or not -/
theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem squares_nonneg (l : List Int) : 0 ≤ (l.map (fun x => x * x)).sum := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons a t ih => simp only [List.map_cons, List.sum_cons]; have := sq_nonneg a; omega

theorem holds_if_any_crosses (l : List Int) (x : Int) (hx : x ∈ l) (h : x ≠ 0) :
    0 < (l.map (fun y => y * y)).sum := by
  induction l with
  | nil => cases hx
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons]
    have ht := squares_nonneg t
    have ha := sq_nonneg a
    rcases List.mem_cons.mp hx with e | m
    · subst e
      have : x * x ≠ 0 := fun z => h (by rcases Int.mul_eq_zero.mp z with r | r <;> exact r)
      omega
    · have := ih m; omega

/-- and it can do so with no net count at all -/
theorem holds_with_no_net : ∃ l : List Int, l.sum = 0 ∧ 0 < (l.map (fun y => y * y)).sum := ⟨[1, -1], by decide, by decide⟩

/-- A pair torn out by the hole's own field: the opposite one falls in. The count only falls. -/
theorem own_field_only_takes (n : Int) (h : 1 ≤ n) : 0 ≤ n - 1 ∧ n - 1 < n := by omega

/-- A hole that has lines and can only lose whole poles, none of which are there, never ends. -/
theorem never_ends (n out : Int) (h : n ≠ 0) (none : out = 0) : n - out ≠ 0 := by omega
#print axioms holds_if_any_crosses
#print axioms closed_skin_keeps
