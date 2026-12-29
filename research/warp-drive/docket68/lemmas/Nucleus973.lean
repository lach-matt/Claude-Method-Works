/-! Item 973, V: counts and signs of a middle where four fields cross. Core Lean, nothing imported. -/
namespace Nucleus973

/-- `pile n`: how many monomials of degree n three letters have. `piles n`: the same for four letters. -/
def pile : Nat → Nat
  | 0 => 1
  | n + 1 => pile n + (n + 2)
def piles : Nat → Nat
  | 0 => 1
  | n + 1 => piles n + pile (n + 1)

theorem two_piles (n : Nat) : pile n + pile (n + 1) = (n + 2) * (n + 2) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    have h : pile (k + 2) = pile (k + 1) + (k + 3) := rfl
    have h1 : pile (k + 1) = pile k + (k + 2) := rfl
    have e : (k + 1 + 2) * (k + 1 + 2) = (k + 2) * (k + 2) + (k + 2) + (k + 3) := by
      simp [Nat.mul_add, Nat.add_mul]; omega
    rw [show k + 1 + 1 = k + 2 from rfl, e, ← ih, h]; omega

/-- Waves on the skin of a ball in four directions: the new ones at step n + 2 are (n + 3) squared. -/
theorem skin_sets (n : Nat) : piles (n + 2) = piles n + (n + 3) * (n + 3) := by
  have h : piles (n + 2) = piles n + pile (n + 1) + pile (n + 2) := rfl
  have t := two_piles (n + 1)
  rw [h, Nat.add_assoc, t]
theorem skin_first_four : [piles 0, piles 1, piles 2 - piles 0, piles 3 - piles 1] = [1, 4, 9, 16] := by decide

/-- Hydrogen in our three directions: 1 + 3 + 5 + ... is a square. -/
def shell3 : Nat → Nat
  | 0 => 0
  | n + 1 => shell3 n + (2 * n + 1)
theorem hydrogen_three (n : Nat) : shell3 n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih => simp [shell3, ih, Nat.mul_add, Nat.add_mul]; omega

/-- The same law of pull in four directions sums the squares: 1, 5, 14, 30, and no squares. -/
def shell4 : Nat → Nat
  | 0 => 0
  | n + 1 => shell4 n + (n + 1) * (n + 1)
theorem hydrogen_four : [shell4 1, shell4 2, shell4 3, shell4 4] = [1, 5, 14, 30] := by decide
/-- Four like springs: 1, 4, 10, 20. -/
theorem springs_four : [piles 0, piles 1, piles 2, piles 3] = [1, 4, 10, 20] := by decide

/-- What a field turns through along a way, step by step. -/
def turns : Int → List Int → Int
  | _, [] => 0
  | a, b :: l => (b - a) + turns b l
def last : Int → List Int → Int
  | a, [] => a
  | _, b :: l => last b l
theorem only_the_ends (a : Int) (l : List Int) : turns a l = last a l - a := by
  induction l generalizing a with
  | nil => simp [turns, last]
  | cons b l ih => simp only [turns, last, ih]; omega
/-- Along a way that closes on itself the turns add up to nought. -/
theorem closed_way (a : Int) (l : List Int) (h : last a l = a) : turns a l = 0 := by
  rw [only_the_ends, h]; omega
/-- Along an endless way a field with two rest sides turns once, or not at all, in sum. -/
theorem endless_way (a : Int) (l : List Int) (ha : a = 1 ∨ a = -1) (hb : last a l = 1 ∨ last a l = -1) :
    turns a l = 2 ∨ turns a l = 0 ∨ turns a l = -2 := by
  rw [only_the_ends]; omega

def sum : List Int → Int
  | [] => 0
  | a :: l => a + sum l
theorem sum_scale (c : Int) (l : List Int) : sum (l.map (fun x => c * x)) = c * sum l := by
  induction l with
  | nil => simp [sum]
  | cons a l ih => simp only [List.map, sum, ih, Int.mul_add]
theorem sum_append (l m : List Int) : sum (l ++ m) = sum l + sum m := by
  induction l with
  | nil => simp [sum]
  | cons a l ih => simp only [List.cons_append, sum, ih]; omega
/-- All crossings of two rows: each has the product of its two turns. -/
def grid : List Int → List Int → List Int
  | [], _ => []
  | a :: l, m => m.map (fun x => a * x) ++ grid l m
theorem grid_sum (l m : List Int) : sum (grid l m) = sum l * sum m := by
  induction l with
  | nil => simp [grid, sum]
  | cons a l ih => simp only [grid, sum_append, sum_scale, ih, sum, Int.add_mul]
/-- Four rows: the whole is the product of the four net turns. -/
theorem four_rows (a b c d : List Int) :
    sum (grid (grid a b) (grid c d)) = (sum a * sum b) * (sum c * sum d) := by
  rw [grid_sum, grid_sum, grid_sum]
/-- If one of the four ways closes on itself the whole is nought. -/
theorem one_closed_is_enough (a b c d : List Int) (h : sum a = 0) :
    sum (grid (grid a b) (grid c d)) = 0 := by
  rw [four_rows, h]; simp

/-- One turn run back changes the number's sign, two leave it. -/
theorem one_back (a b c d : Int) : (-a) * b * c * d = -(a * b * c * d) := by
  simp [Int.neg_mul]
theorem two_back (a b c d : Int) : (-a) * (-b) * c * d = a * b * c * d := by
  simp [Int.neg_mul, Int.mul_neg]

/-- The place where a charge's pull balances gravity's push away: farther out ever more charge is needed. -/
theorem needs_more (a x y : Nat) (ha : 0 < a) (h : x < y) : x * (a + y) < y * (a + x) := by
  have h1 : x * a < y * a := Nat.mul_lt_mul_of_pos_right h ha
  have h2 : x * y = y * x := Nat.mul_comm x y
  rw [Nat.mul_add, Nat.mul_add, h2]; omega
theorem needs_more_cubed (a x y : Nat) (ha : 0 < a) (h : x < y) :
    (x * (a + y)) ^ 3 < (y * (a + x)) ^ 3 :=
  Nat.pow_lt_pow_left (needs_more a x y ha h) (by decide)

/-- Sets of pieces, told in bits: `pick l t` adds up (each twice is nought) the borders of the pieces in t. -/
def pick : List Nat → Nat → Nat
  | [], _ => 0
  | a :: l, t => Nat.xor (if t % 2 = 1 then a else 0) (pick l (t / 2))
/-- The skin of a ball in four directions, from five points: the edges of its ten triangles, the triangles of
its five solids. -/
def tri5 : List Nat := [19, 37, 73, 134, 266, 524, 176, 336, 608, 896]
def sol5 : List Nat := [75, 149, 294, 568, 960]
/-- The skin of a ball in three directions, from four points: the edges of its four triangles. -/
def tri4 : List Nat := [11, 21, 38, 56]
/-- Every closed surface on the skin of four directions is the border of something in it: no line can leave the
middle for good. (All 1,024 sets are tried.) -/
theorem no_lines_from_four : ∀ t : Fin 1024, pick tri5 t.val = 0 → ∃ s : Fin 32, pick sol5 s.val = t.val := by
  decide +kernel
/-- On the skin of three directions one closed surface is no border: that is where a charge has its lines. -/
theorem lines_from_three : pick tri4 15 = 0 ∧ ∀ t : Fin 16, pick tri4 t.val = 0 → t.val = 0 ∨ t.val = 15 := by
  decide +kernel
/-- The skin of four directions has a closed whole of its own, of three directions: the middle's own number. -/
theorem whole_of_four : pick sol5 31 = 0 ∧ ∀ s : Fin 32, pick sol5 s.val = 0 → s.val = 0 ∨ s.val = 31 := by
  decide +kernel

/-- Each of four ways either stands (0) or is off in one of two manners (1, 2): the sets by how many are off.
The same count for places round a crossing and for waves held at it. -/
def off (k : Nat) : Nat := (List.range 81).countP (fun m =>
  (if m % 3 = 0 then 0 else 1) + (if m / 3 % 3 = 0 then 0 else 1) + (if m / 9 % 3 = 0 then 0 else 1)
    + (if m / 27 % 3 = 0 then 0 else 1) == k)
theorem round_a_crossing : [off 0, off 1, off 2, off 3, off 4] = [1, 8, 24, 32, 16] := by decide +kernel
/-- Janet's eight rows are twice the first four doubled squares; they add up to 120. -/
theorem janet : 2 * (2 * 1 + 2 * 4 + 2 * 9 + 2 * 16) = 120 := by decide
end Nucleus973
