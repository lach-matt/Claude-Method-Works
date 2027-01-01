/- Planck996.lean (item 996, part P).  Lean 4, core only.  The steps about the Planck length and the Planck time that are
algebra.  Whole numbers stand for amounts told in a fine enough unit.
   l: a universe's own Planck length squared; h: the height squared of gravity's wave at its place, by the pace there;
   V: the whole weight of that wave; g: the bulk's own amount (its grain to the sixth power). -/
namespace Planck996

/-- Two universes on one wave: their Planck lengths squared go as the heights, whatever the weight is. -/
theorem heights_tell (l l' h h' V g : Int) (hV : V ≠ 0) (one : l * V = g * h) (two : l' * V = g * h') :
    l * h' = l' * h := by
  have e : (l * h') * V = (l' * h) * V := by
    have a : (l * h') * V = (l * V) * h' := by grind
    have b : (l' * h) * V = (l' * V) * h := by grind
    rw [a, b, one, two]; grind
  exact Int.eq_of_mul_eq_mul_right hV e

/-- And a universe that knows its length and its height knows the weight: one weight for all on the wave. -/
theorem one_weight (l h V V' g : Int) (hl : l ≠ 0) (one : l * V = g * h) (two : l * V' = g * h) : V = V' :=
  Int.eq_of_mul_eq_mul_left hl (one.trans two.symm)

/-- One hole's face, A by the shared marks, A h by a universe's own metre: how many own least areas it holds doesn't
    hang on h. -/
theorem one_face_one_count (N l h V g A : Int) (hh : h ≠ 0) (tie : l * V = g * h) (count : N * l = A * h) :
    N * g = A * V := by
  have e : (N * g) * h = (A * V) * h := by
    have a : (N * g) * h = N * (g * h) := by grind
    have b : (A * V) * h = (A * h) * V := by grind
    rw [a, b, ← tie, ← count]; grind
  exact Int.eq_of_mul_eq_mul_right hh e

/-- Of cells that share one wave, each at least as strong as s, there are at most (whole)/s: the shares add up. -/
theorem only_so_many (xs : List Nat) (s : Nat) (strong : ∀ x ∈ xs, s ≤ x) : xs.length * s ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a t ih =>
    have h1 := strong a (by simp)
    have h2 := ih (fun x hx => strong x (by simp [hx]))
    simp only [List.length_cons, List.sum_cons, Nat.add_mul, Nat.one_mul]
    omega

/-- The grain isn't shorter than our Planck length, if gravity's wave fills at least one grain each way.
    l, g: both lengths squared; V at least g², l V = g³. -/
theorem grain_not_under_ours (l g V : Int) (hg : 0 < g) (room : g * g ≤ V) (tie : l * V = g * g * g) : l ≤ g := by
  rcases Int.lt_or_le g l with h | h
  · have p : 0 < g * g := Int.mul_pos hg hg
    have a : g * V < l * V := Int.mul_lt_mul_of_pos_right h (by omega)
    have b : g * (g * g) ≤ g * V := Int.mul_le_mul_of_nonneg_left room (by omega)
    have c : g * (g * g) = g * g * g := by grind
    omega
  · exact h

/-- On an even slope, here with halves, height over the room from there inward is one number at every depth. -/
def inward : Nat → Nat
  | 0 => 1
  | k + 1 => 2 ^ (k + 1) + inward k

theorem inward_tells_nothing (k : Nat) : inward k + 1 = 2 * 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [inward, Nat.pow_succ] at *; omega

/-- Two arrangements with two weights: (a + b)² is over 4 a b but where they are alike, so no mean weight gives the mean
    of the lengths squared. -/
theorem no_mean_weight (a b : Int) (unlike : a ≠ b) : 4 * (a * b) < (a + b) * (a + b) := by
  have h : 0 < (a - b) * (a - b) := by
    rcases Int.lt_or_lt_of_ne unlike with h | h
    · have : 0 < (b - a) * (b - a) := Int.mul_pos (by omega) (by omega)
      have e : (b - a) * (b - a) = (a - b) * (a - b) := by grind
      omega
    · exact Int.mul_pos (by omega) (by omega)
  have e : (a + b) * (a + b) = 4 * (a * b) + (a - b) * (a - b) := by grind
  omega

/-- THE BEAT.  Own time and own Planck time both carry the pace w of the place; so how many Planck times one counts along
    one and the same way through the sky doesn't hang on w. -/
theorem same_way_same_count (N w τ s : Int) (hw : w ≠ 0) (count : N * (w * s) = w * τ) : N * s = τ := by
  have e : w * (N * s) = w * τ := by rw [← count]; grind
  exact Int.eq_of_mul_eq_mul_left hw e

/-- 814 and the race: clocks n, rulers a, own Planck time squared n a, N² the count of a swing, k = n/a the race. -/
theorem count_squared_is_race (N2 n a k : Int) (hn : n ≠ 0) (ha : a ≠ 0) (count : N2 * (n * a) = n * n)
    (race : k * a = n) : N2 = k := by
  have e : (N2 * a) * n = n * n := by rw [← count]; grind
  have e1 : N2 * a = n := Int.eq_of_mul_eq_mul_right hn e
  exact Int.eq_of_mul_eq_mul_right ha (e1.trans race.symm)

/-- 992 beside it: between the same two meetings the one who stays counts 10, the one who goes out and back at 3/5 of
    light's pace counts 8 (own time squared is time squared less way squared). -/
theorem no_count_for_all : 5 * 5 - 0 * 0 = 5 * 5 ∧ 5 * 5 - 3 * 3 = 4 * 4 ∧ 5 + 5 ≠ 4 + (4 : Int) := by decide

/-- Nothing below nought along light and no flux at either rim: the flux is nought all through, so the race is one. -/
theorem one_beat (c a : Nat → Int) (m : Nat) (ha : ∀ i, 0 < a i) (start : a 0 * (c 1 - c 0) = 0)
    (rim : a m * (c (m + 1) - c m) = 0)
    (weighs : ∀ i, a i * (c (i + 1) - c i) ≤ a (i + 1) * (c (i + 2) - c (i + 1))) :
    ∀ i, i ≤ m → c (i + 1) = c i := by
  let f : Nat → Int := fun i => a i * (c (i + 1) - c i)
  have up : ∀ i k, f i ≤ f (i + k) := by
    intro i k
    induction k with
    | zero => simp
    | succ k ih => exact Int.le_trans ih (weighs (i + k))
  intro i hi
  have lo : f 0 ≤ f i := by have := up 0 i; simpa using this
  have hh : f i ≤ f m := by have := up i (m - i); rwa [Nat.add_sub_cancel' hi] at this
  have z : a i * (c (i + 1) - c i) = 0 := by
    have s : f 0 = 0 := start
    have r : f m = 0 := rim
    show f i = 0
    omega
  rcases Int.mul_eq_zero.mp z with h | h
  · have := ha i; omega
  · omega

/-- 936 said for any shape: the length squared goes as one over the room, room = weight over height.  With the other ways'
    room a one number, ℓ and the length tell each other. -/
theorem room_is_the_length (l ell a g ell' l' : Int) (hg : g ≠ 0) (one : l * (ell * a) = g) (two : l' * (ell' * a) = g)
    (same : l = l') : ell * a = ell' * a := by
  subst same
  have hl : l ≠ 0 := by intro h; rw [h] at one; simp at one; exact hg one.symm
  exact Int.eq_of_mul_eq_mul_left hl (one.trans two.symm)

end Planck996
