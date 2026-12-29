/- CheckThree950.lean -- second reader of THREE-950 (items 950, 959, 961).  Lean 4 core only. -/

/-- The light field's third, 1.  Told in sixths of a turn.  If swapping two walls only turned the light field on, by
p for
    one pair and by q for another, a swap done twice would have to bring it home: 2p and 2q are whole turns.  Then
    the two
    swaps after one another, which send the three walls round by one, can't be a third of a turn. -/
theorem no_third_by_turns_alone (p q : Int) (hp : (2 * p) % 6 = 0) (hq : (2 * q) % 6 = 0) :
    (p + q) % 6 ≠ 2 ∧ (p + q) % 6 ≠ 4 := by omega

/-- The light field's third, 2.  If a swap sees it in a mirror (x to p - x), done twice it is home for every p, and two
    unlike swaps turn it on by q - p: a third for q = p + 2. -/
theorem mirrors_make_the_third (p x : Int) : p - (p - x) = x ∧ (p + 2) - (p - x) = x + 2 := by omega

/-- With mirrors for the swaps and a half for our plane's sides, what hangs on the angle still comes back after a
sixth. -/
theorem still_a_sixth (f : Int → Int) (swap : ∀ x, f (0 - x) = f x) (swap' : ∀ x, f (2 - x) = f x)
    (half : ∀ x, f (x + 3) = f x) : ∀ x, f (x + 1) = f x := by
  have third : ∀ x, f (x + 2) = f x := by
    intro x
    have a := swap' (0 - x)
    rw [swap x] at a
    have e : (2 : Int) - (0 - x) = x + 2 := by omega
    rw [e] at a; exact a
  intro x
  have a := third (x + 1)
  have e : x + 1 + 2 = x + 3 := by omega
  rw [e, half x] at a
  exact a.symm

/-- No reach is enough for a row without end: at any reach of X grains the X-th room beyond bends past the mark,
    112 ((2X + 1)^2 + 2)^2 over X^4. -/
theorem no_reach_is_enough (X : Nat) :
    X * X * (X * X) < 112 * (((2 * X + 1) * (2 * X + 1) + 2) * ((2 * X + 1) * (2 * X + 1) + 2)) := by
  have h : X * X < (2 * X + 1) * (2 * X + 1) + 2 := by
    have : X * X ≤ (2 * X + 1) * (2 * X + 1) := Nat.mul_le_mul (by omega) (by omega)
    omega
  have k := Nat.mul_lt_mul'' h h
  omega

/-- A place along each of the three walls: beyond the corner the bulk bends 3, 3, 3.  At 11 grains that is over the mark
    five times, at 16.8 still over it, at 17 under it. -/
theorem eleven_is_not_enough :
    5 * 11 ^ 4 < 112 * 27 ^ 2 ∧ 168 ^ 4 < 112 * 27 ^ 2 * 10 ^ 4 ∧ 112 * 27 ^ 2 ≤ 17 ^ 4 := by decide

/-- "Never alone" needs more than a field with weight.  A rest place's weight is c^2 - 7 h c, c six times the tilt of the
    slope there, h the height S.  Any weight w > 0 is had two ways: by a slope that comes in from above (c < 0: a
    wall ends
    here) and by one that goes on up (another wall starts here).  Here, for our wall's end: -18 and 25 give the same. -/
theorem weight_two_ways : ((-18 : Int) * -18 - 7 * 1 * -18 = 25 * 25 - 7 * 1 * 25) ∧ ((-18 :
    Int) * -18 - 7 * 1 * -18 = 450) := by
  decide

/-- The two tilts always add up to 7 h, so with any wall that ends at a rest place of height h > 0 goes one that may
start:
    its tilt is over nought. -/
theorem a_wall_may_start (c h : Int) (hc : c < 0) (hh : 0 < h) :
    0 < 7 * h - c ∧ (7 * h - c) * (7 * h - c) - 7 * h * (7 * h - c) = c * c - 7 * h * c := by
  constructor
  · omega
  · grind

/-- Law A's ways end.  Its n-th place lies 1/(1 + n^2 s) steps thick; for s = 1 (in general the like) the lengths of all
    rooms from the first on stay under 2: told with whole numbers, 1/(n+1)^2 is at most 1/n - 1/(n+1). -/
theorem rooms_add_up (n : Nat) : n * (n + 1) ≤ (n + 1) * (n + 1) := Nat.mul_le_mul (by omega) (Nat.le_refl _)

/-- The same, summed: M a common ruler, r k the k-th room in it.  If each room is no longer than the drop of a stock that
    never runs under nought, all of them together are no longer than the first stock, however many there are. -/
def total (r : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => total r n + r n

theorem the_way_ends (r stock : Nat → Nat)
    (h : ∀ n, r n + stock (n + 1) ≤ stock n) : ∀ n, total r n + stock n ≤ stock 0 := by
  intro n
  induction n with
  | zero => simp [total]
  | succ n ih => have := h n; show total r n + r n + stock (n + 1) ≤ stock 0; omega

/- broken copies, each of which must be refused
--BAD theorem b1 (p q : Int) (hp : (3 * p) % 6 = 0) (hq : (2 * q) % 6 = 0) : (p + q) % 6 ≠ 2 := by omega
--BAD theorem b2 (p x : Int) : (p + 2) - (p - x) = x + 3 := by omega
--BAD theorem b3 (f : Int → Int) (swap : ∀ x, f (0 - x) = f x)
--+ (half : ∀ x, f (x + 3) = f x) : ∀ x, f (x + 1) = f x := by intro x; have := swap x; have := half x; grind
--BAD theorem b4 : 112 * 27 ^ 2 ≤ 11 ^ 4 := by decide
--BAD theorem b5 : (-18 : Int) * -18 - 7 * 1 * -18 = 24 * 24 - 7 * 1 * 24 := by decide
--BAD theorem b6 (c h : Int) (hc : c < 0) : 0 < 7 * h - c := by omega
--BAD theorem b7 (r stock : Nat → Nat) (h : ∀ n, r n ≤ stock n) :
--+ ∀ n, total r n + stock n ≤ stock 0 := by intro n; induction n with | zero => simp [total] | succ n ih => have
--+ := h n; show total r n + r n + stock (n + 1) ≤ stock 0; omega
--BAD theorem b8 (X : Nat) : X * X * (X * X) < 1008 := by omega
-/
