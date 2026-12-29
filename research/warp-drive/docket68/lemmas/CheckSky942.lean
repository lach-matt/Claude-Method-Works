/-
CheckSky942.lean: what the second reader of SKY-942 and LENGTH-942 proves (item 942).  Lean 4, core only.
Whole numbers stand for amounts told in a fine enough unit.
-/
namespace CheckSky942

/-- (1) HIS LAW IN EIGHT, the hidden block, by hand and here: u = H²|y|²/4, m = Σ k y, f = 1 - u, O = 1 + m + u.
What is left over of the bend, over H²/4, once Σ k² = κ² + H² is put in, is nought at every spot. -/
theorem hidden_block (u m : Int) :
    8 * ((1 + m + u) * (1 + m + u)) + 20 * ((1 + m + u) * (1 - u)) - 8 * ((1 + m + u) * (m + 2 * u))
      - 28 * ((1 - u) * (m + u)) = 28 * (1 - u) := by grind

/-- (2) the same for the sky's own block.  Only "the sky's bend is 3 H² its shape" is used, so holes and ripples too -/
theorem sky_block (u m : Int) :
    20 * ((1 + m + u) * (1 + m + u)) - 20 * ((m + 2 * u) * (1 + m + u)) + 8 * ((1 - u) * (1 + m + u))
      - 28 * ((1 - u) * (m + u)) = 28 * (1 - u) := by grind

/-- (3) A LAW OF THE BULK ALONE CAN TELL ℓ: pull K and a wall's push squared w, both told in grains, give our own push
squared o, for K = o + 3 w.  Two universes under such a law have one and the same. -/
theorem pull_and_walls_tell (K w o o' : Int) (one : K = o + 3 * w) (two : K = o' + 3 * w) : o = o' := by omega

/-- (4) and the stretch (walls and grain s times, ℓ s³ times) does move a plain number of the bulk by itself, its pull
in grains, K g² = (1/ℓ² + 3/a²) g².  Told without fractions: it stays only if s⁴ a² = a². -/
theorem stretch_moves_the_pull (a l t : Int) (ha : 0 < a) (ht : 1 < t) :
    a * a + 3 * (t * (l * l)) ≠ t * (a * a + 3 * (l * l)) := by
  intro h
  have p : 0 < a * a := Int.mul_pos ha ha
  have e : t * (a * a + 3 * (l * l)) = t * (a * a) + 3 * (t * (l * l)) := by grind
  have q : 1 * (a * a) < t * (a * a) := Int.mul_lt_mul_of_pos_right ht p
  omega

/-- how exactly the two have to be told: an error d in the pull is an error d in our push squared, so it has to be
smaller than what is left -/
theorem error_goes_whole (K w o d : Int) (one : K = o + 3 * w) : (K + d) - 3 * w = o + d := by omega

/-- (5) REST, with a hole's edge down the depth (E, never under nought): an edge only asks for a rounder sky -/
theorem edge_asks_more (W E R b : Int) (rest : W + E = 2 * (b * R)) (weighs : 0 < W) (edge : 0 ≤ E) (hR : 0 < R) :
    0 < b := by
  rcases Int.lt_or_le 0 b with h | h
  · exact h
  · have := Int.mul_nonpos_of_nonpos_of_nonneg h (by omega : 0 ≤ R)
    omega

/-- (6) A SKY THAT ISN'T ROUND: "flat, even" can go for "isn't round", with no measurement in it -/
theorem not_round_no_rest (W E R b : Int) (notround : b ≤ 0) (weighs : 0 < W) (edge : 0 ≤ E) (hR : 0 ≤ R) :
    W + E ≠ 2 * (b * R) := by
  have := Int.mul_nonpos_of_nonpos_of_nonneg notround hR
  omega

/-- (7) for ever is no milder than for a moment: what no moment allows, no rest for ever has -/
theorem for_ever_asks_a_moment (Rest : Int → Prop) (never : ∀ t, ¬ Rest t) : ¬ (∀ t, Rest t) :=
  fun h => never 0 (h 0)

/-- (8) THE FACE OF A HOLE, spot by spot in the depth: its two ways bring f²/O², the hidden four 1/O⁴: together the
room's own share f²/O⁶.  So face over the bulk's gravity is the sky's own face over G₈/room. -/
theorem face_is_room (f o A : Int) : (A * (f * f) * (o * o)) * (o * o * (o * o)) =
    A * ((f * f) * (o * o * (o * o * (o * o)))) := by
  grind

/-- the tie of 638's shape, l_P² ℓ a³ x 2 = 15 g⁶ -/
def Tie (p l a g : Int) : Prop := 2 * (p * p) * (l * (a * a * a)) = 15 * (g * g * g * (g * g * g))

/-- (9) ANOTHER UNIVERSE IS AS BLIND, told in ratios: planes with reaches l, l2 (own Planck lengths p, p2) over the same
walls, d apart, d = (m/n) l.  Stretch walls and grain by s, l, l2, d by s³: both gravities and d in l's stay. -/
theorem second_plane_blind (s p p2 l l2 a g d m n : Int) (h : Tie p l a g) (h2 : Tie p2 l2 a g) (e : n * d = m * l) :
    Tie p (s * s * s * l) (s * a) (s * g) ∧ Tie p2 (s * s * s * l2) (s * a) (s * g) ∧
      n * (s * s * s * d) = m * (s * s * s * l) := by
  have go : ∀ q r : Int, Tie q r a g → Tie q (s * s * s * r) (s * a) (s * g) := by
    intro q r t
    unfold Tie at *
    have x : 2 * (q * q) * (s * s * s * r * (s * a * (s * a) * (s * a)))
        = (s * s * s) * (s * s * s) * (2 * (q * q) * (r * (a * a * a))) := by grind
    have y : 15 * (s * g * (s * g) * (s * g) * (s * g * (s * g) * (s * g)))
        = (s * s * s) * (s * s * s) * (15 * (g * g * g * (g * g * g))) := by grind
    rw [x, y, t]
  refine ⟨go p l h, go p2 l2 h2, ?_⟩
  have x : n * (s * s * s * d) = (s * s * s) * (n * d) := by grind
  have y : m * (s * s * s * l) = (s * s * s) * (m * l) := by grind
  rw [x, y, e]

/-- (10) but its distance told in walls' reaches as well, d = k a, tells how many of them go into l -/
theorem gap_in_walls_tells (l a d m n k : Int) (e : n * d = m * l) (w : d = k * a) : n * (k * a) = m * l := by
  rw [← w]; exact e

end CheckSky942
