/-
CheckRestMotion921.lean -- item 921, second reader of motion and print.  Lean 4, core only, no gaps.
Whole numbers stand for amounts; c = 1; the coupling is one.
-/
namespace CheckRestMotion921

/-- A field at rest with `m` marks in `n` ways of room: energy e, pushes +e along its marks, -e along the rest. -/
def pushes (n m e : Int) : Int := m * e - (n - m) * e

/-- 1. Seven ways: lines of two marks or more add to a closed bulk's sum (5 weight + seven pushes), so they forbid
rest there,
as light does.  "Only there" isn't what allows it. -/
theorem lines_forbid_closed_rest (m e : Int) (two : 2 ≤ m) (pos : 0 < e) : 0 < 5 * e + pushes 7 m e := by
  have h : 5 * e + pushes 7 m e = 2 * ((m - 1) * e) := by unfold pushes; grind
  have k : 0 < (m - 1) * e := Int.mul_pos (by omega) pos
  omega

/-- 2. In our three ways a field of two marks at rest has pushes that add up to its energy, just as light has. -/
theorem in_ours_lines_look_like_light (e : Int) : pushes 3 2 e = e := by unfold pushes; omega

/-- 3. So the sum of pushes can't tell motion from a field that is only there: no rule on (energy, sum) parts the two. -/
theorem sum_cant_tell (rule : Int → Int → Bool) (e light : Int) (l : light = e) :
    rule e (pushes 3 2 e) = rule e light := by rw [in_ours_lines_look_like_light, l]

/-- 4. Light that runs outside only: nothing along us, so weight + push along us is just its weight; never over it. -/
theorem outside_light_counts_once (w along : Int) (out : along = 0) : w + along = w ∧ ¬ (w < w + along) := by omega

/-- 5. A thing of two hands shares weight² = 3 so: 7/5 of motion on one, 1/3 on the other, half and half: 13 parts in
45. -/
theorem both_hands_share : (7 * 3 + 1 * 5) * 45 = 13 * (2 * 15 * 3) := by decide

/-- 6. Einstein 1917, 1932, 1945: an even room at rest, no constant: weight 3z/a², push -z/a² (z = 1, 0, -1).  No
push: no weight. -/
theorem even_room_no_push_no_weight (z w p : Int) (h1 : w = 3 * z) (h2 : p = -z) (dust : p = 0) : w = 0 := by omega

/-- 7. And with pushes not below nought it holds no weight above nought. -/
theorem even_room_needs_a_pull (z w p : Int) (h1 : w = 3 * z) (h2 : p = -z) (pos : 0 < w) : p < 0 := by omega

/-- 8. 1917's room, size a (at rest at 1): 3a·(pace)² = a³ - 3a + 2 = (a-1)²(a+2).  Never below nought: a peak, no
wall. -/
theorem no_wall_beside_1917 (a : Int) (pos : 0 < a) : a * a * a - 3 * a + 2 = (a - 1) * (a - 1) * (a + 2) ∧
    0 ≤ (a - 1) * (a - 1) * (a + 2) := by
  constructor
  · grind
  · have h : 0 ≤ (a - 1) * (a - 1) := by
      rcases Int.le_total 0 (a - 1) with h | h
      · exact Int.mul_nonneg h h
      · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h); grind
    exact Int.mul_nonneg h (by omega)

/-- 9. What the theorem of 1995 gives: if the least pull within reach r is s with s·r² ≤ K at every r, no pull s ≥ 1
stands
everywhere. -/
theorem no_floor_under_the_pull (s K : Nat) (th : ∀ r : Nat, s * (r * r) ≤ K) : s = 0 := by
  rcases Nat.eq_zero_or_pos s with h | h
  · exact h
  · have h1 := th (K + 1)
    have h2 : 1 * ((K + 1) * (K + 1)) ≤ s * ((K + 1) * (K + 1)) := Nat.mul_le_mul_right _ h
    have h3 : (K + 1) * 1 ≤ (K + 1) * (K + 1) := Nat.mul_le_mul_left _ (by omega)
    omega

/-- 10. And where it is silent: one spot with no pull (a bare one will do) meets its bound at every reach. -/
theorem silent_at_a_bare_spot (least K : Int) (hK : 0 ≤ K) (bare : least ≤ 0) (r : Int) (hr : 0 ≤ r * r) :
    least * (r * r) ≤ K := by
  have h : 0 ≤ (-least) * (r * r) := Int.mul_nonneg (by omega) hr
  have g : (-least) * (r * r) = -(least * (r * r)) := by grind
  omega

/-- 11. A constant below nought (energy -k, pushes k) pulls alike everywhere: 2k. -/
theorem constant_below_pulls (k : Int) (pos : 0 < k) : 5 * (-k) + 7 * k = 2 * k ∧ 0 < 2 * k := by omega

/-- 12. The sum in our sky, clock N and ruler a down the depth, seven directions with a ball: the ball's bend b stands
in both
parts, so it can't pay. -/
theorem ball_cant_pay (time along b : Int) : (along + b) - (time + b) = along - time := by omega

#print axioms lines_forbid_closed_rest
#print axioms no_wall_beside_1917
#print axioms no_floor_under_the_pull
end CheckRestMotion921
