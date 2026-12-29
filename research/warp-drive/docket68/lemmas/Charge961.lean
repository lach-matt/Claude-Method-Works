/- Charge961.lean -- item 961, direction B: the four crossing sheets by the laws of charge.  Lean 4 core only.
   Energies are told times 8, so that halves are whole; x i is twice (offset . charge i), y i j the product of two
   charges. -/

/-- Two crossing sheets, four rooms.  If the bulk's constant is alike in all four, the offset has nothing along either
    charge and the two charges have nothing in common. -/
theorem two_sheets (A x1 x2 y K : Int)
    (h1 : A + x1 + x2 + y = K) (h2 : A + x1 - x2 - y = K) (h3 : A - x1 + x2 - y = K) (h4 : A - x1 - x2 + y = K) :
    x1 = 0 ∧ x2 = 0 ∧ y = 0 := by omega

/-- Our four sheets, sixteen rooms, each sign s i one or minus one: no two of the four charges have anything in
    common. -/
theorem four_sheets (A K x0 x1 x2 x3 y01 y02 y03 y12 y13 y23 : Int)
    (h : ∀ s0 s1 s2 s3 : Bool,
      let f : Bool → Int → Int := fun s v => if s then v else -v
      A + f s0 x0 + f s1 x1 + f s2 x2 + f s3 x3 + f (s0 == s1) y01 + f (s0 == s2) y02 + f (s0 == s3) y03
        + f (s1 == s2) y12 + f (s1 == s3) y13 + f (s2 == s3) y23 = K) :
    (x0 = 0 ∧ x1 = 0 ∧ x2 = 0 ∧ x3 = 0) ∧
    (y01 = 0 ∧ y02 = 0 ∧ y03 = 0 ∧ y12 = 0 ∧ y13 = 0 ∧ y23 = 0) := by
  have a := h true true true true
  have b := h true true true false
  have c := h true true false true
  have d := h true true false false
  have e := h true false true true
  have f := h true false true false
  have g := h true false false true
  have i := h true false false false
  have j := h false true true true
  have k := h false true true false
  have l := h false true false true
  have m := h false true false false
  have n := h false false true true
  have o := h false false true false
  have p := h false false false true
  have q := h false false false false
  simp at a b c d e f g i j k l m n o p q
  omega

/-- With one form for both sheets their charges are plain numbers, and then one of the two has no charge. -/
theorem one_form (q1 q2 : Int) (h : q1 * q2 = 0) : q1 = 0 ∨ q2 = 0 := Int.mul_eq_zero.mp h

/-- A mirror at the sheet and one whole unit: the form stands at minus a half and plus a half (told in halves). -/
theorem halves (m m' : Int) (mirror : m' = -m) (unit : m' = m + 2) : m = -1 ∧ m' = 1 := by omega

/-- Half a unit is the least there is: from there no whole step leads to a room with less (squares of odd numbers). -/
theorem least_room (k : Int) : 1 ≤ (2 * k + 1) * (2 * k + 1) := by
  rcases Int.lt_or_le k 0 with h | h
  · have : 0 ≤ (-k - 1) * (-k) := Int.mul_nonneg (by omega) (by omega)
    have e : (2 * k + 1) * (2 * k + 1) = 4 * ((-k - 1) * (-k)) + 1 := by grind
    omega
  · have : 0 ≤ k * (k + 1) := Int.mul_nonneg h (by omega)
    have e : (2 * k + 1) * (2 * k + 1) = 4 * (k * (k + 1)) + 1 := by grind
    omega

/-- A second sheet straight behind the first (slope c between them, d past it).  If the room past it lies no deeper,
    the sheet doesn't push outward. -/
theorem no_sheet_behind (c d : Int) (hc : 0 < c) (nodeeper : d * d ≤ c * c) : ¬ (0 < d - c) := by
  intro h
  have h1 : 0 < (d - c) * (d + c) := Int.mul_pos h (by omega)
  have e : (d - c) * (d + c) = d * d - c * c := by grind
  omega

/-- The law of 729's kind (the constant goes down as the square of the number): the next room is always deeper, so there
    a like sheet can always stand behind. -/
theorem rival_always (k : Int) (hk : 0 ≤ k) : (2 * k + 1) * (2 * k + 1) < (2 * k + 3) * (2 * k + 3) := by
  have e : (2 * k + 3) * (2 * k + 3) = (2 * k + 1) * (2 * k + 1) + 8 * k + 8 := by grind
  omega

/-- Least push: a room's slope is its charge.  Then all the rooms of a crossing meet at one spot and at no second. -/
theorem one_crossing (w1 w2 w3 v1 v2 v3 H H' : Int) (c : Bool → Bool → Bool → Int)
    (at_w : ∀ a b d : Bool, (if a then w1 else -w1) + (if b then w2 else -w2) + (if d then w3 else -w3) - c a b d = H)
    (at_v : ∀ a b d : Bool, (if a then v1 else -v1) + (if b then v2 else -v2) + (if d then v3 else -v3) - c a b d = H') :
    w1 = v1 ∧ w2 = v2 ∧ w3 = v3 := by
  have a0 := at_w true true true; have b0 := at_v true true true
  have a1 := at_w false true true; have b1 := at_v false true true
  have a2 := at_w true false true; have b2 := at_v true false true
  have a3 := at_w true true false; have b3 := at_v true true false
  have a4 := at_w false false false; have b4 := at_v false false false
  simp at a0 b0 a1 b1 a2 b2 a3 b3 a4 b4
  omega

/-- Sheets 0 (our plane), 1, 2, 3 (the walls).  A light lives on some of them.  A place one step along wall i shares all
    our sheets but the i-th.  So a light is a place's own for all three steps only if it needs all three walls. -/
theorem own_along_all (L : Fin 4 → Bool) : (∀ i : Fin 4, i ≠ 0 → L i = true)
    ↔ (L 1 = true ∧ L 2 = true ∧ L 3 = true) := by
  constructor
  · intro h; exact ⟨h 1 (by decide), h 2 (by decide), h 3 (by decide)⟩
  · intro h i hi
    match i, hi with
    | ⟨0, _⟩, hi => exact absurd rfl hi
    | ⟨1, _⟩, _ => exact h.1
    | ⟨2, _⟩, _ => exact h.2.1
    | ⟨3, _⟩, _ => exact h.2.2

/-- Hands along a line: a mass's sign at rooms 0 to n (one or minus one).  Turns up less turns down is fixed by the ends
    alone; so a second turn back leaves the other hand, and all is nought if the ends are alike. -/
def hands (s : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => hands s n + (s (n + 1) - s n)

theorem hands_by_ends (s : Nat → Int) : ∀ n, hands s n = s n - s 0 := by
  intro n
  induction n with
  | zero => simp [hands]
  | succ n ih => simp only [hands]; omega

/-- Found after the seal.  Sheets of one kind along one line, one unit d each way, one push h each, the plain law (slope
    squared + b . number squared alike in all rooms, b over 0): three never rest.  No mirror and no half is used. -/
theorem never_three (s h b m d1 d2 d3 S d : Int) (hh : 0 < h * h) (hb : 0 < b)
    (u1 : d1 = d ∨ d1 = -d) (u2 : d2 = d ∨ d2 = -d) (u3 : d3 = d ∨ d3 = -d)
    (r0 : s * s + b * (m * m) = S)
    (r1 : (s + h) * (s + h) + b * ((m + d1) * (m + d1)) = S)
    (r2 : (s + 2 * h) * (s + 2 * h) + b * ((m + d1 + d2) * (m + d1 + d2)) = S)
    (r3 : (s + 3 * h) * (s + 3 * h) + b * ((m + d1 + d2 + d3) * (m + d1 + d2 + d3)) = S) : False := by
  have sq : 0 ≤ b * (d * d) := Int.mul_nonneg (Int.le_of_lt hb) (by
    rcases Int.le_total 0 d with p | p
    · exact Int.mul_nonneg p p
    · exact Int.mul_nonneg_of_nonpos_of_nonpos p p)
  rcases u1 with e1 | e1 <;> rcases u2 with e2 | e2 <;> rcases u3 with e3 | e3 <;> subst e1 <;> subst e2 <;> subst e3 <;>
    grind

/-- Two rest only if opposite, and then the strip between is level: no slope there, so gravity is alike at both. -/
theorem two_are_level (s h b m d S : Int) (hh : 0 < h)
    (r0 : s * s + b * (m * m) = S)
    (r2 : (s + 2 * h) * (s + 2 * h) + b * ((m + d + -d) * (m + d + -d)) = S) : s + h = 0 := by
  have e : 4 * (h * (s + h)) = 0 := by grind
  have e' : h * (s + h) = 0 := by omega
  rcases Int.mul_eq_zero.mp e' with k | k
  · omega
  · exact k

/- broken copies
--BAD theorem b10 (s h b m d S : Int) (hh : 0 < h) (r0 : s * s + b * (m * m) = S) (r2 : (s + 2 * h) *
--+ (s + 2 * h) + b * ((m + d + d) * (m + d + d)) = S) : s + h = 0 := by grind
--BAD theorem b11 (s h b m d1 d2 S d : Int) (hh : 0 < h * h) (hb : 0 < b) (u1 : d1 = d ∨ d1 = -d)
--+ (u2 : d2 = d ∨ d2 = -d) (r0 : s * s + b * (m * m) = S) (r1 : (s + h) * (s + h) + b * ((m + d1) * (m + d1)) = S)
--+ (r2 : (s + 2 * h) * (s + 2 * h) + b * ((m + d1 + d2) *
--+ (m + d1 + d2)) = S) : False := by
--+   rcases u1 with e1 | e1 <;> rcases u2 with e2 | e2 <;> subst e1 <;> subst e2 <;> grind
--BAD theorem b1 (A x1 x2 y K : Int) (h1 : A + x1 + x2 + y = K) (h2 : A + x1 - x2 - y = K)
--+ (h3 : A - x1 + x2 - y = K) : y = 0 := by omega
--BAD theorem b2 (m m' : Int) (mirror : m' = -m) (unit : m' = m + 4) : m = -1 ∧ m' = 1 := by omega
--BAD theorem b3 (k : Int) : 2 ≤ (2 * k + 1) * (2 * k + 1) := by have := least_room k; omega
--BAD theorem b4 (c d : Int) (hc : 0 < c) (deeper : c * c ≤ d * d) : ¬ (0 < d - c) := no_sheet_behind c d hc deeper
--BAD theorem b5 (w1 w2 v1 v2 H H' c0 c1 : Int) (a0 : w1 + w2 - c0 = H) (a1 : -w1 + w2 - c1 = H)
--+ (b0 : v1 + v2 - c0 = H') (b1 : -v1 + v2 - c1 = H') : w1 = v1 ∧ w2 = v2 := by omega
--BAD theorem b6 (L : Fin 4 → Bool) (h : L 0 = true) : L 1 = true ∧ L 2 = true ∧ L 3 = true := by simp [h]
--BAD theorem b7
--+ (s : Nat → Int) : ∀ n, hands s n = s n + s 0 := by
--+   intro n; induction n with | zero => simp [hands] | succ n ih => simp only [hands]; omega
--BAD theorem b8 (q1 q2 : Int) (h : q1 * q2 = 0) : q1 = 0 := (Int.mul_eq_zero.mp h).elim id id
--BAD theorem b9 (k : Int) : (2 * k + 1) * (2 * k + 1) < (2 * k + 3) * (2 * k + 3) := by
--+   have e : (2 * k + 3) * (2 * k + 3) = (2 * k + 1) * (2 * k + 1) + 8 * k + 8 := by grind
--+   omega
-/
