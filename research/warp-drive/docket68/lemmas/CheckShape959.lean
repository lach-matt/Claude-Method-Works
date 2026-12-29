/- Second reader of TOPS-953 and CLOSED-956 (items 953, 956, 958, 959). Lean 4 core only.
   Whole numbers stand for amounts told in one small common unit. -/
namespace CheckShape959

/-- 1/840 is the room for a stretch of our sky AND of its time; at one moment it is 1/360; gravity's weight 1/120. -/
theorem rooms : 7*6*5*4 = 840 ∧ 6*5*4*3 = 360 ∧ 5*4*3*2 = 120 := by decide

/-- By a straight moment the depth factor climbs by at least one step k > 0 at each step inward: it passes every
    bound. -/
theorem no_end_by_a_straight_moment (F : Nat → Int) (k : Int) (hk : 1 ≤ k) (h : ∀ n, F n + k ≤ F (n+1)) :
    ∀ n : Nat, F 0 + n ≤ F n := by
  intro n
  induction n with
  | zero => simp
  | succ m ih => have := h m; omega

/-- Clocks halved again and again never come to nought: whatever small pace 1/2^n is named, a slower one follows. -/
theorem no_last_halving (n : Nat) : 2^n < 2^(n+1) := by
  have : 0 < 2^n := Nat.pow_pos (by decide)
  omega

/-- Light's law with the summit told on both sides: light that goes out of the first closes in (a 0 < 0, and it never
    opens again), light that lands on the second is opening (0 < b N, so it was before); where the two edges touch the
    later one opens at least as fast. That can't be. -/
theorem no_light_between_full_summits (a b : Nat → Int) (n d : Nat) (ha : ∀ n, a (n+1) ≤ a n) (hb : ∀ n, b (n+1) ≤ b n)
    (closes : a 0 < 0) (opens : 0 < b (n+d)) (touch : b n ≤ a n) : False := by
  have h1 : ∀ n, a n ≤ a 0 := by
    intro n
    induction n with
    | zero => exact Int.le_refl _
    | succ m ih => exact Int.le_trans (ha m) ih
  have h2 : ∀ d, b (n+d) ≤ b n := by
    intro d
    induction d with
    | zero => exact Int.le_refl _
    | succ m ih => exact Int.le_trans (hb (n+m)) ih
  have := h1 n; have := h2 d; omega

/-- With the page's words alone (light sent OUT closes in, at both) nothing is barred: here are two edges that touch all
    the way, the first closing, light sent out from the second closing too, and light lands. So the second half is
    needed. -/
theorem one_side_is_not_enough : ∃ a b : Nat → Int, ∃ out2 : Int, (∀ n, a (n+1) ≤ a n) ∧ (∀ n, b (n+1) ≤ b n) ∧
    a 0 < 0 ∧ out2 < 0 ∧ (∀ n, b n ≤ a n) :=
  ⟨fun _ => -1, fun _ => -2, -3, fun _ => Int.le_refl _, fun _ => Int.le_refl _, by decide, by decide,
    fun _ => by show (-2:Int) ≤ -1; decide⟩

/-- Two like tops, straight slopes, n hidden ways: light from a whole sky still opens at the floor M only if 3 M is no
    more than n + 2 (tops at 1). So the pace at the floor of the shortest way is at least 3/(n+2). -/
theorem floor_by_ways (n M : Int) (h : (n+2)*(M-1) ≤ (n-1)*M) : 3*M ≤ n + 2 := by
  have e1 : (n+2)*(M-1) = n*M + 2*M - n - 2 := by
    rw [Int.mul_sub, Int.add_mul, Int.mul_one]; omega
  have e2 : (n-1)*M = n*M - M := by rw [Int.sub_mul, Int.one_mul]
  omega

/-- From one event, not a whole sky, light never closes in on straight slopes: F - k s is 1, wherever it is. -/
theorem one_event_never_closes (k s F : Int) (h : F = 1 + k*s) : 0 < F - k*s := by omega

/-- A valley between like tops with a floor at 7/20 of their pace, nothing below nought: where the slope is flattened
    (pace 3/5) and at the floor both kicks along light are just nought, and 7/20 < 1/2. Told in whole numbers:
    9/10 : 3/5 = 3/5 : 2/5 and 1/10 : 7/20 = 2/5 : 7/5. -/
theorem lower_than_half : (9*5*2*5 : Int) = 10*3*(3*5) ∧ (1*20*7*5 : Int) = 10*7*(2*5) ∧ (7*2 : Int) < 20 := by decide

/-- The mean of three metres never bends up more than the three together: 3 (x² + y² + z²) is at least (x + y + z)².
    Told by the three differences, whose squares are not below nought. -/
theorem mean_of_three (x y z : Int) (h1 : 0 ≤ (x-y)*(x-y)) (h2 : 0 ≤ (y-z)*(y-z)) (h3 : 0 ≤ (z-x)*(z-x)) :
    (x+y+z)*(x+y+z) ≤ 3*(x*x + y*y + z*z) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add] at *
  have := Int.mul_comm x y; have := Int.mul_comm y z; have := Int.mul_comm z x
  omega

/-- The step behind 'no horn': for y = 3 m x', twice y is no more than its square and one. -/
theorem horn_step (y : Int) (h : 0 ≤ (y-1)*(y-1)) : 2*y ≤ y*y + 1 := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one] at h
  omega

/-- If our three metres' mean turns up (Q > 0) and nothing weighs below nought (Q + hidden ≤ 0), the hidden ways
    close in. -/
theorem uneven_too (V Q hidden : Int) (up : 0 < V) (mean : V ≤ Q) (six : Q + hidden ≤ 0) : hidden < 0 := by omega

/-- Rows both ways along a wall: if each step's slope is at least the last one's and the first is upward (F grows
    inward), no later place is as strong as the first. -/
theorem rows_never_come_up (F : Nat → Int) (first : F 0 < F 1) (bend : ∀ n, F (n+1) - F n ≤ F (n+2) - F (n+1)) :
    ∀ n, F 0 < F (n+1) ∧ F 1 - F 0 ≤ F (n+1) - F n := by
  intro n
  induction n with
  | zero => exact ⟨first, Int.le_refl _⟩
  | succ m ih =>
    have h := bend m
    have e : F (m+1+1) = F (m+2) := rfl
    obtain ⟨a, b⟩ := ih
    constructor <;> omega

end CheckShape959
