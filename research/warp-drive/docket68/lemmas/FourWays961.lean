/- FourWays961.lean -- second reader of the four pages of item 961.  Lean 4 core only. -/

/-- The plain law of charge (slope squared + b . number squared alike in every room of a line).  Each sheet of one sort
    changes the number by d, up or down; at it the slope squared climbs by A, 2 h times the mean slope there.  The mean
    slopes grow outward, whatever other sheets stand between.  Three of one sort never rest. -/
theorem three_never (b n d e1 e2 e3 A1 A2 A3 : Int) (hb : 0 < b) (hd : 0 < d * d)
    (u1 : e1 = d ∨ e1 = -d) (u2 : e2 = d ∨ e2 = -d) (u3 : e3 = d ∨ e3 = -d)
    (r1 : b * ((n + e1) * (n + e1)) - b * (n * n) = -A1)
    (r2 : b * ((n + e1 + e2) * (n + e1 + e2)) - b * ((n + e1) * (n + e1)) = -A2)
    (r3 : b * ((n + e1 + e2 + e3) * (n + e1 + e2 + e3)) - b * ((n + e1 + e2) * (n + e1 + e2)) = -A3)
    (g1 : A1 < A2) (g2 : A2 < A3) : False := by
  have k : 0 < b * (d * d) := Int.mul_pos hb hd
  rcases u1 with p | p <;> rcases u2 with q | q <;> rcases u3 with r | r <;> subst p <;> subst q <;> subst r <;> grind

/-- Two of one sort rest only if they are opposite, and then their mean slopes are alike but turned: one stands on each
    side of the top.  So no second one stands behind a first. -/
theorem one_each_side (b n d e1 e2 A1 A2 : Int) (hb : 0 < b) (hd : 0 < d * d)
    (u1 : e1 = d ∨ e1 = -d) (u2 : e2 = d ∨ e2 = -d)
    (r1 : b * ((n + e1) * (n + e1)) - b * (n * n) = -A1)
    (r2 : b * ((n + e1 + e2) * (n + e1 + e2)) - b * ((n + e1) * (n + e1)) = -A2)
    (g1 : A1 < A2) : e2 = -e1 ∧ A2 = -A1 := by
  have k : 0 < b * (d * d) := Int.mul_pos hb hd
  rcases u1 with p | p <;> rcases u2 with q | q <;> subst p <;> subst q <;> constructor <;> grind

/-- What the plain law does allow behind our wall: a sheet of a further sort.  Its field stands at N halves in all our
    rooms and at N - 2q past the sheet; s the slope before it, h its turn.  For every s, h there is such an N (q = 1),
    and then the books of the two rooms agree. -/
theorem fifth_sort (s h : Int) : ∃ N : Int, 168 * (s * s) + N * N = 168 * ((s + h) * (s + h)) + (N - 2) * (N - 2) :=
  ⟨42 * (h * (2 * s + h)) + 1, by grind⟩

/-- Four sheets, each with all four sorts of charge at the same size, still leave the sixteen rooms alike: "square to
    each other" isn't "a sort of its own for each". -/
theorem square_is_not_sorted : ∀ a b c d : Bool,
    let f : Bool → Int := fun s => if s then 1 else -1
    (f a + f b + f c + f d) * (f a + f b + f c + f d) + (f a - f b + f c - f d) * (f a - f b + f c - f d)
      + (f a + f b - f c - f d) * (f a + f b - f c - f d) + (f a - f b - f c + f d) * (f a - f b - f c + f d) = 16 := by
  decide

/-- The law of four spots, along one direction (sum it over as many as you like). -/
theorem four_spots (a b c d : Int) :
    (a - c) * (a - c) + (b - d) * (b - d) + (a - b + c - d) * (a - b + c - d)
      = (a - b) * (a - b) + (b - c) * (b - c) + (c - d) * (c - d) + (d - a) * (d - a) := by grind

/-- Four rooms round two crossing sheets, steps squared P and Q (each met twice).  If no sheet between opposite rooms is
    cheaper than the crossing (steps squared D, E at least P + Q), both are just P + Q and the rest S is nought: the four
    rooms are a box, so the two steps are square. -/
theorem a_crossing_that_holds_is_a_box (P Q D E S : Int) (four : D + E + S = 2 * (P + Q)) (hS : 0 ≤ S)
    (hD : P + Q ≤ D) (hE : P + Q ≤ E) : D = P + Q ∧ E = P + Q ∧ S = 0 := by omega

/-- One field can't push across two sheets at once: its push has no room of two ways in it.  Nor two across three. -/
theorem one_field_is_flat (u1 u2 : Int) : (u1 * u1) * (u2 * u2) - (u1 * u2) * (u2 * u1) = 0 := by grind

theorem two_fields_miss_the_third (u1 u2 u3 v1 v2 v3 : Int) :
    (u1 * u1 + v1 * v1) * ((u2 * u2 + v2 * v2) * (u3 * u3 + v3 * v3) - (u2 * u3 + v2 * v3) * (u2 * u3 + v2 * v3))
      - (u1 * u2 + v1 * v2) * ((u1 * u2 + v1 * v2) * (u3 * u3 + v3 * v3) - (u2 * u3 + v2 * v3) * (u1 * u3 + v1 * v3))
      + (u1 * u3 + v1 * v3) * ((u1 * u2 + v1 * v2) * (u2 * u3 + v2 * v3) - (u2 * u2 + v2 * v2) * (u1 * u3 + v1 * v3))
      = 0 := by grind

/-- Light that fills m hidden ways: 4 + m directions weigh -(4 + m), its two slopes give back 4.  Left: -m, one for each
    way, and a sum like that has no end. -/
theorem light_weighs (m : Int) : -(4 + m) + 4 = -m := by omega

theorem no_end (L : Nat → Nat) (h : ∀ k, L k + 1 ≤ L (k + 1)) : ∀ B, ∃ k, B < L k := by
  intro B
  induction B with
  | zero => exact ⟨0 + 1, by have := h 0; omega⟩
  | succ B ih => obtain ⟨k, hk⟩ := ih; exact ⟨k + 1, by have := h k; omega⟩

/-- Of our four sheets a place one step along wall i keeps the other three; our plane is 0.  So a light that hangs on our
    plane is shared by all six such places. -/
theorem our_plane_is_shared : ∀ i : Fin 4, i ≠ 0 → (0 : Fin 4) ≠ i := by decide

/- broken copies, each of which must be refused
--BAD theorem b1 (b n d e1 e2 A1 A2 : Int) (hb : 0 < b) (hd : 0 < d * d) (u1 : e1 = d ∨ e1 = -d) (u2 : e2 = d ∨ e2 = -d)
--+ (r1 : b * ((n + e1) * (n + e1)) - b * (n * n) = -A1) (r2 : b * ((n + e1 + e2) * (n + e1 + e2)) - b * ((n + e1) *
--+ (n + e1)) = -A2)
--+ (g1 : A1 < A2) : False := by rcases u1 with p | p <;> rcases u2 with q | q <;> subst p <;> subst q <;> grind
--BAD theorem b2 (s h : Int) : ∃ N : Int, 168 * (s * s) + N * N = 168 * ((s + h) * (s + h)) + (N - 2) * (N - 2) :=
--+ ⟨42 * (h * (s + h)) + 1, by grind⟩
--BAD theorem b3 (P Q D E S : Int) (four : D + E + S = 2 * (P + Q)) (hS : 0 ≤ S) (hD : P + Q ≤ D) : E = P + Q := by omega
--BAD theorem b4 (a b c d : Int) : (a - c) * (a - c) + (b - d) * (b - d)
--+ = (a - b) * (a - b) + (b - c) * (b - c) + (c - d) * (c - d) + (d - a) * (d - a) := by grind
--BAD theorem b5 (u1 u2 v1 v2 : Int) : (u1 * u1 + v1 * v1) * (u2 * u2 + v2 * v2) - (u1 * u2 + v1 * v2) * (u1 * u2 +
--+ v1 * v2) = 0 := by grind
--BAD theorem b6 (L : Nat → Nat) (h : ∀ k, L k ≤ L (k + 1)) : ∀ B, ∃ k, B < L k := no_end L h
--BAD theorem b7 : ∀ i : Fin 4, (0 : Fin 4) ≠ i := by decide
--BAD theorem b8 (b n d e1 e2 A1 A2 : Int) (hb : 0 < b) (hd : 0 < d * d) (u1 : e1 = d ∨ e1 = -d) (u2 : e2 = d ∨ e2 = -d)
--+ (r1 : b * ((n + e1) * (n + e1)) - b * (n * n) = A1) (r2 : b * ((n + e1 + e2) * (n + e1 + e2)) - b * ((n + e1) *
--+ (n + e1)) = A2)
--+ (g1 : A1 < A2) : e2 = -e1 := by rcases u1 with p | p <;> rcases u2 with q | q <;> subst p <;> subst q <;> grind
-/
