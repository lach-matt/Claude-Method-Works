/- Stand36.lean (item 983, K).  Lean 4, core only.
   What of the 36 stands without the shape of 638, and the way through time.
   ways: 0 time, 1 2 3 our three, and four hidden ones.  All numbers whole or rational. -/
namespace Stand36

/-- The sixteen passages.  m a i: the part with one foot in our way a, one in the hidden way i.  Two half turns of our
sky
    turn the signs of two of ours; a push at 3/5 of light's pace mixes time and way 1 (4 m' = 5 m + 3 m).  What they all
    leave alone is nought: no mirror, no right angle, no flat bulk is asked. -/
theorem sixteen_nought (m : Nat → Nat → Int)
    (h12 : ∀ i, -m 1 i = m 1 i ∧ -m 2 i = m 2 i) (h23 : ∀ i, -m 2 i = m 2 i ∧ -m 3 i = m 3 i)
    (push : ∀ i, 5 * m 0 i + 3 * m 1 i = 4 * m 0 i) :
    ∀ i, m 0 i = 0 ∧ m 1 i = 0 ∧ m 2 i = 0 ∧ m 3 i = 0 := by
  intro i
  have a := h12 i
  have b := h23 i
  have c := push i
  omega

/-- Our three turns alone don't do it: time's four passages may stay on. -/
theorem turns_leave_time_open : ∃ m : Nat → Nat → Int,
    (∀ i, -m 1 i = m 1 i ∧ -m 2 i = m 2 i) ∧ (∀ i, -m 2 i = m 2 i ∧ -m 3 i = m 3 i) ∧ m 0 4 ≠ 0 :=
  ⟨fun a _ => if a = 0 then 1 else 0, by intro _; simp, by intro _; simp, by decide⟩

/-- Six of our own ten are nought in the same way, and the other four are one number. -/
theorem our_ten (t x y z tx ty tz xy xz yz : Int)
    (a : -tx = tx ∧ -ty = ty ∧ -xz = xz ∧ -yz = yz) (b : -tz = tz ∧ -xy = xy) (q : x = y ∧ y = z)
    (push : 25 * t + 30 * tx + 9 * x = 16 * t) :
    tx = 0 ∧ ty = 0 ∧ tz = 0 ∧ xy = 0 ∧ xz = 0 ∧ yz = 0 ∧ y = x ∧ z = x ∧ x = -t := by omega

/-- A sum in x, x² that is nought at every place of our sky has each part nought. -/
theorem three_spots (A B D : Int) (h : ∀ x : Int, A + B * x + D * (x * x) = 0) : A = 0 ∧ B = 0 ∧ D = 0 := by
  have h0 := h 0
  have h1 := h 1
  have h2 := h (-1)
  omega

/-- So a move that tips our sky into the hidden ways (w: its tip against the pace's slope) lives only on the bent sort
b, and
    only where f = pace - (place . slope) is not nought or both are nought: w = 2 b f, and the pull inward c is
    nought. -/
theorem tilt_needs_cone (w b f c : Int) (h : ∀ x : Int, 0 + (w - 2 * b * f) * x + c * (x * x) = 0) :
    w = 2 * b * f ∧ c = 0 := by
  have := three_spots 0 (w - 2 * b * f) c h
  omega

theorem mul_left_same {a b r : Nat} (hr : 0 < r) (h : a * r = b * r) : a = b := Nat.eq_of_mul_eq_mul_right hr h

/-- A step in size by p/q makes p²/q² rooms of one.  A room with an end, and more than nothing in it, allows only p =
q. -/
theorem room_shuts_size (p q r : Nat) (hr : 0 < r) (h : p * p * r = q * q * r) : p = q := by
  have e := mul_left_same hr h
  rcases Nat.lt_trichotomy p q with k | k | k
  · have := Nat.mul_lt_mul'' k k; omega
  · exact k
  · have := Nat.mul_lt_mul'' k k; omega

/-- The broken half: with no room, or an endless one told as nought, every step in size passes. -/
theorem no_room_no_bar : ∃ p q r : Nat, p * p * r = q * q * r ∧ p ≠ q := ⟨2, 1, 0, by decide, by decide⟩

/-- A move that leaves the pace alone leads only between places of one height. -/
theorem same_height {Y : Type} (F : Y → Int) (go : Y → Y) (keeps : ∀ y, F (go y) = F y) (n : Nat) (y : Y) :
    F (Nat.repeat go n y) = F y := by
  induction n with
  | zero => rfl
  | succ n ih => show F (go (Nat.repeat go n y)) = F y; rw [keeps, ih]

/-- Fronts of any kind: if each step of each kind goes on in one time, no chain of steps comes back, or comes earlier. -/
theorem no_way_back {A K : Type} (t : A → Int) (kind : Nat → K) (step : K → A → A → Prop)
    (on : ∀ k a b, step k a b → t a < t b) (f : Nat → A) (go : ∀ n, step (kind n) (f n) (f (n + 1))) (n k : Nat) :
    t (f n) < t (f (n + k + 1)) := by
  induction k with
  | zero => exact on _ _ _ (go n)
  | succ k ih =>
    have h := on _ _ _ (go (n + k + 1))
    have e : n + (k + 1) + 1 = n + k + 1 + 1 := by omega
    rw [e]; omega

/-- Two fronts that lean against each other do bring one back: out by the one (2 on, 1 back in time), home by the
other. -/
theorem leaning_fronts : ∃ a b : Int × Int, a.1 + b.1 < 0 ∧ a.2 + b.2 = 0 ∧
    0 < a.1 + 2 * a.2 ∧ a.2 * a.2 < (a.1 + 2 * a.2) * (a.1 + 2 * a.2) ∧
    0 < b.1 - 2 * b.2 ∧ b.2 * b.2 < (b.1 - 2 * b.2) * (b.1 - 2 * b.2) :=
  ⟨(-1, 2), (-1, -2), by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- The fall through the far end.  c, s: the round's two numbers; on our plane c - k s = 1 (k: own push inward, g: own
pace of
    time, g² = 1 + k²).  Where it meets our plane again, s not nought, our clock reads g s = -2 k / g: before it left. -/
theorem lands_before (c s k g : Rat) (r : c ^ 2 + s ^ 2 = 1) (p : c - k * s = 1) (o : g ^ 2 = 1 + k ^ 2) (far : s ≠ 0) :
    g * (g * s) = -(2 * k) := by grind

/-- and with no push it is home at the start itself. -/
theorem home_at_rest (c s : Rat) (p : c - 0 * s = 1) (r : c ^ 2 + s ^ 2 = 1) : s = 0 := by grind

/-- the gain is under two bends of the depth: 2 k / g < 2 -/
theorem gain_under_two (k g : Int) (hk : 0 < k) (hg : 0 < g) (o : g * g = 1 + k * k) : 2 * k < 2 * g := by
  rcases Int.lt_or_le k g with h | h
  · omega
  · have := Int.mul_le_mul h h (Int.le_of_lt hg) (Int.le_of_lt hk)
    omega

/-- all along it keeps to the bulk's side of each sheet: n c ≤ n for a sheet with n > 0, as c ≤ 1 (c = p/q) -/
theorem right_side (n p q : Int) (hn : 0 ≤ n) (h : p ≤ q) : n * p ≤ n * q := Int.mul_le_mul_of_nonneg_left h hn

/-- The steepest room.  q: the slope of the pace in it, n: one sheet's own slope.  Were the sheet's sign turned, the
slope
    would be q - 2 n; if that is no steeper, the fall along q leaves the sheet at least as fast as the sheet pushes. -/
theorem steepest_room (q1 q2 q3 q4 n1 n2 n3 n4 : Int)
    (h : (q1 - 2 * n1) ^ 2 + (q2 - 2 * n2) ^ 2 + (q3 - 2 * n3) ^ 2 + (q4 - 2 * n4)
        ^ 2 ≤ q1 ^ 2 + q2 ^ 2 + q3 ^ 2 + q4 ^ 2) :
    n1 ^ 2 + n2 ^ 2 + n3 ^ 2 + n4 ^ 2 ≤ n1 * q1 + n2 * q2 + n3 * q3 + n4 * q4 := by grind

/-- Ring or line: a law that speaks of each turn and the next can't tell them.  If the unrolled bulk obeys it and each
turn
    is alike, the rolled-up one obeys it too; and there the next turn is this one. -/
theorem rolled_up_obeys_too {S : Type} (law : S → S → Prop) (turn : Int → S) (alike : ∀ n, turn (n + 1) = turn n)
    (h : ∀ n, law (turn n) (turn (n + 1))) : law (turn 0) (turn 0) := by
  have := h 0; rwa [alike] at this

/-- On the line the next turn is never this one. -/
theorem line_is_elsewhere (n k : Int) (hk : 0 < k) : n + k ≠ n := by omega

/-- the counts -/
theorem counts : 8 * 9 / 2 = 36 ∧ 4 * 9 = 36 ∧ 36 - 10 = 26 ∧ 6 + 16 + 6 = 28 ∧ 10 + 10 + 16 = 36 ∧ 9 + 9 + 7 = 25 ∧
    7 * 8 / 2 = 28 := by decide

end Stand36
