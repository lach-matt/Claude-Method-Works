/- Axes36.lean -- item 983, A: the algebra behind AXES36-983.md.  Lean 4 core only, no library.
   Run: lean Axes36.lean   (axes36_983.py --lean also runs the broken copies named at the end, which have to be refused).
   The fifteen: 0 1 2 ours, 3 in/out, 4 time, 5 the way to the spot; the atom's side as tables on its eight letters. -/
open Lean.Grind
namespace Axes36

/-! ## 1. One table of brackets -/

/-- a table with one number a row, at most: the row's column and the number -/
abbrev T := Nat → Nat × Int

def entry (r : Nat × Int) (j : Nat) : Int := if r.1 == j then r.2 else 0
/-- row i of the table a times the table b -/
def row (a b : T) (i : Nat) : Nat × Int := ((b (a i).1).1, (a i).2 * (b (a i).1).2)
/-- a and b make s times c: a b - b a = s c, number by number -/
def make (n : Nat) (a b c : T) (s : Int) : Bool :=
  (List.range n).all (fun i => (List.range n).all (fun j =>
    entry (row a b i) j - entry (row b a i) j == s * entry (c i) j))

/-- the couples of the six directions, in order -/
def couple (k : Nat) : Nat × Nat :=
  [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5),
    (4, 5)].getD k (0, 0)

def eta (i : Nat) : Int := [1, 1, 1, 1, -1, -1].getD i 0

/-- the move that turns direction a into direction b in an even five, told on its six numbers -/
def five (k : Nat) : T := fun i =>
  if i == (couple k).1 then ((couple k).2, eta (couple k).2)
  else if i == (couple k).2 then ((couple k).1, -eta (couple k).1) else (0, 0)

/-- the same fifteen as an atom has them, 4 x (turns, long-orbit turns, r p, r.p, ...) on the eight letters: column,
number -/
def atom (k : Nat) : T := fun i => (([
  [(2,-2), (3,-2), (0,2), (1,2), (6,-2), (7,-2), (4,2), (5,2)],
  [(1,-2), (0,2), (3,2), (2,-2), (5,-2), (4,2), (7,2), (6,-2)],
  [(6,1), (7,1), (4,1), (5,1), (2,-4), (3,-4), (0,-4), (1,-4)],
  [(2,2), (3,2), (0,2), (1,2), (6,-2), (7,-2), (4,-2), (5,-2)],
  [(6,-1), (7,-1), (4,-1), (5,-1), (2,-4), (3,-4), (0,-4), (1,-4)],
  [(3,2), (2,-2), (1,2), (0,-2), (7,2), (6,-2), (5,2), (4,-2)],
  [(4,1), (5,1), (6,-1), (7,-1), (0,-4), (1,-4), (2,4), (3,4)],
  [(0,2), (1,2), (2,-2), (3,-2), (4,-2), (5,-2), (6,2), (7,2)],
  [(4,-1), (5,-1), (6,1), (7,1), (0,-4), (1,-4), (2,4), (3,4)],
  [(7,1), (6,-1), (5,-1), (4,1), (3,-4), (2,4), (1,4), (0,-4)],
  [(3,2), (2,-2), (1,-2), (0,2), (7,-2), (6,2), (5,2), (4,-2)],
  [(7,-1), (6,1), (5,1), (4,-1), (3,-4), (2,4), (1,4), (0,-4)],
  [(4,1), (5,1), (6,1), (7,1), (0,4), (1,4), (2,4), (3,4)],
  [(0,2), (1,2), (2,2), (3,2), (4,-2), (5,-2), (6,-2), (7,-2)],
  [(4,1), (5,1), (6,1), (7,1), (0,-4), (1,-4), (2,-4), (3,-4)]] : List (List (Nat × Int))).getD k []).getD i (0, 0)

/-- the table of brackets: moves p and q make s times move k (s = 0: they leave one another alone) -/
def table : List (Nat × Nat × Nat × Int) :=
   [(0,1,5,-1), (0,2,6,-1), (1,2,9,-1), (0,3,7,-1), (1,3,10,-1), (2,3,12,-1), (0,4,8,-1), (1,4,11,-1), (2,4,13,-1),
    (3,4,14,-1), (0,5,1,1), (1,5,0,-1), (2,5,0,0), (3,5,0,0), (4,5,0,0), (0,6,2,1), (1,6,0,0), (2,6,0,-1),
    (3,6,0,0), (4,6,0,0), (5,6,9,-1), (0,7,3,1), (1,7,0,0), (2,7,0,0), (3,7,0,1), (4,7,0,0), (5,7,10,-1),
    (6,7,12,-1), (0,8,4,1), (1,8,0,0), (2,8,0,0), (3,8,0,0), (4,8,0,1), (5,8,11,-1), (6,8,13,-1), (7,8,14,-1),
    (0,9,0,0), (1,9,2,1), (2,9,1,-1), (3,9,0,0), (4,9,0,0), (5,9,6,1), (6,9,5,-1), (7,9,0,0), (8,9,0,0), (0,10,0,0),
    (1,10,3,1), (2,10,0,0), (3,10,1,1), (4,10,0,0), (5,10,7,1), (6,10,0,0), (7,10,5,1), (8,10,0,0), (9,10,12,-1),
    (0,11,0,0), (1,11,4,1), (2,11,0,0), (3,11,0,0), (4,11,1,1), (5,11,8,1), (6,11,0,0), (7,11,0,0), (8,11,5,1),
    (9,11,13,-1), (10,11,14,-1), (0,12,0,0), (1,12,0,0), (2,12,3,1), (3,12,2,1), (4,12,0,0), (5,12,0,0), (6,12,7,1),
    (7,12,6,1), (8,12,0,0), (9,12,10,1), (10,12,9,1), (11,12,0,0), (0,13,0,0), (1,13,0,0), (2,13,4,1), (3,13,0,0),
    (4,13,2,1), (5,13,0,0), (6,13,8,1), (7,13,0,0), (8,13,6,1), (9,13,11,1), (10,13,0,0), (11,13,9,1),
    (12,13,14,-1), (0,14,0,0), (1,14,0,0), (2,14,0,0), (3,14,4,-1), (4,14,3,1), (5,14,0,0), (6,14,0,0), (7,14,8,-1),
    (8,14,7,1), (9,14,0,0), (10,14,11,-1), (11,14,10,1), (12,14,13,-1), (13,14,12,1)]

/-- every couple is in it -/
theorem all_there : table.map (fun e => (e.1, e.2.1)) =
    (List.range 15).flatMap (fun q => (List.range q).map (fun p => (p, q))) := by decide +kernel

/-- the bulk's fifteen have it -/
theorem table_of_the_bulk :
    table.all (fun (p, q, k, s) => make 6 (five p) (five q) (five k) s) = true := by decide +kernel

/-- the atom's fifteen have the same -/
theorem table_of_the_atom :
    table.all (fun (p, q, k, s) => make 8 (atom p) (atom q) (atom k) (4 * s)) = true := by decide +kernel

/-- a move touches in/out if one of its two directions is 3 -/
def inout (k : Nat) : Bool := (couple k).1 == 3 || (couple k).2 == 3

/-- five touch in/out -/
theorem five_touch : ((List.range 15).filter inout).length = 5 := by decide

/-- two that touch it, or two that don't, make moves that don't; one of each makes moves that do: the ten stand alone -/
theorem ten_and_five :
    table.all (fun (p, q, k, s) => s == 0 || inout k == (inout p != inout q)) = true := by decide +kernel

/-! ## 2. The fourth axis of an atom -/
section Axis
variable {R : Type} [CommRing R]

/-- on an orbit held with own push k (its pull told by r (pp + kk) = 2): fast less slow, over both, is 1 - r/a,
    a = 1/kk -/
theorem fast_is_in (r pp kk : R) (h : r * (pp + kk) = 2) : r * (pp - kk) = 2 * (1 - kk * r) := by
  grind

/-- our three, told by push, and in/out make one round skin -/
theorem round_skin (k x y z : R) :
    (2*k*x)^2 + (2*k*y)^2 + (2*k*z)^2 + (x^2 + y^2 + z^2 - k^2)^2 = (x^2 + y^2 + z^2 + k^2)^2 := by grind

/-- of a loose electron the same with one sign turned: in/out then counts as time does -/
theorem loose_skin (k x y z : R) :
    (x^2 + y^2 + z^2 + k^2)^2 - ((2*k*x)^2 + (2*k*y)^2 + (2*k*z)^2) = (x^2 + y^2 + z^2 - k^2)^2 := by grind

/-- a turn of left/right into in/out keeps the skin: nothing is made longer -/
theorem turn_keeps (c s a b : R) (h : c^2 + s^2 = 1) : (c*a - s*b)^2 + (s*a + c*b)^2 = a^2 + b^2 := by grind

/-- the bulk's step in, done to an atom: places over l, pushes and the electron's weight times l. The law pp r - 2 k m,
    which is 2 m r x energy, only grows by l as a whole: every seat stays the seat it was -/
theorem step_changes_no_seat (l pp r' k m : R) :
    (l^2 * pp) * r' - 2 * k * (l * m) = l * (pp * (l * r') - 2 * k * m) := by
  grind

/-- two hydrogen shells' law in the letters: what is evenly paired and turned by halves -/
theorem halves_square (c s : R) (h : c^2 + s^2 = 1) : (c^2 - s^2)^2 + (2*c*s)^2 = 1 := by grind
end Axis

/-! ## 3. Counts -/

/-- any set of waves round a middle in four even axes, two halves p/2 and q/2: 4 (p+1)(q+1) = (2n)^2 - (2h)^2 -/
theorem set_size (p q : Int) : (p + q + 2)^2 - (p - q)^2 = 4 * ((p + 1) * (q + 1)) := by grind

/-- shell n is all (n-1)-fold products of the four axes less those with their common size: 6 n^2 -/
theorem shell_is_products (n : Int) : n * (n + 1) * (n + 2) - (n - 2) * (n - 1) * n = 6 * n^2 := by grind

/-- in d open ways the atom's shared set (turns of d+1, two arrows of d+1, one) is as large as the moves of an
    even d+2 -/
theorem shared_any (d : Nat) : (d + 1) * d + 2 * (2 * (d + 1) + 1) = (d + 2) * (d + 3) := by grind

/-- the letters' moves are as many as the bulk's only if the bulk has as many directions as the atom has letters -/
theorem as_many_only_if (l D : Nat) (h : l * (l + 1) = D * (D + 1)) : l = D := by
  rcases Nat.lt_trichotomy l D with a | a | a
  · have := Nat.mul_lt_mul'' a (Nat.succ_lt_succ a); simp only [Nat.succ_eq_add_one] at this; omega
  · exact a
  · have := Nat.mul_lt_mul'' a (Nat.succ_lt_succ a); simp only [Nat.succ_eq_add_one] at this; omega

/-- how much a turn into in/out carries from kind l-1 to kind l in shell n -/
def carries (n l : Int) : Int := l * l * (n * n - l * l)

/-- the shut kinds are just those that no turn into in/out reaches; 3d is reached -/
theorem shut_kinds :
    carries 1 1 ≤ 0 ∧ carries 1 2 ≤ 0 ∧ carries 2 2 ≤ 0 ∧ 0 < carries 3 2 ∧ 0 < carries 2 1 := by decide

/-- 36 gaps; were in/out even in every atom, row 3 would have none and 26 were left -/
theorem gaps : 2 * (9 - 1) + 2 * (9 - 4) + 2 * (9 - 4) = 36 ∧ 2 * (9 - 1) + 2 * (9 - 4) + 2 * (9 - 9) = 26 := by decide

/-! ## 4. Letters, fields, whole number -/
section Ring
variable {S : Type} [Ring S]

/-- what turns by halves (two such turns in a row: -1) can't be carried to what doesn't turn: the way there is nought -/
theorem letters_are_no_fields (t j : S) (h : t * j = 0) (q : j * j = -1) : t = 0 := by
  have a : t * (j * j) = 0 := by rw [← Semiring.mul_assoc, h, Semiring.zero_mul]
  rw [q, Ring.mul_neg, Semiring.mul_one] at a
  have b := Ring.neg_add_cancel t
  rw [a, Semiring.add_comm, Semiring.add_zero] at b
  exact b
end Ring

/-- two and two is two times two: the only size (from 1 on) at which "two pairs" and "a couple from each pair"
    count alike -/
theorem two_and_two (n : Nat) (h : 0 < n) (e : n + n = n * n) : n = 2 := by
  rcases Nat.lt_trichotomy n 2 with a | a | a
  · have : n = 1 := by omega
    subst this; simp at e
  · exact a
  · have : n * 3 ≤ n * n := Nat.mul_le_mul_left n a
    omega

/-- a mirror turns the whole number and the unevenness together, so their product, the own turning, keeps -/
theorem mirror_both (g q : Int) : (-g) * (-q) = g * q := Int.neg_mul_neg g q

end Axes36

-- broken: (4, 5)].getD ==> (3, 4)].getD
-- broken: [1, 1, 1, 1, -1, -1] ==> [1, 1, 1, -1, -1, -1]
-- broken: length = 5 ==> length = 6
-- broken: r * (pp - kk) = 2 * (1 - kk * r) ==> r * (pp - kk) = 2 * (1 - r)
-- broken: (2*k*z)^2 + (x^2 + y^2 + z^2 - k^2)^2 ==> (2*k*z)^2 + (x^2 + y^2 + z^2 + k^2)^2
-- broken: = l * (pp * (l * r') - 2 * k * m) ==> = l * (pp * r' - 2 * k * m)
-- broken: (p + q + 2)^2 - (p - q)^2 ==> (p + q + 1)^2 - (p - q)^2
-- broken: (n - 2) * (n - 1) * n = 6 * n^2 ==> (n - 1) * n * (n + 1) = 6 * n^2
-- broken: 2 * (2 * (d + 1) + 1) = (d + 2) * (d + 3) ==> 2 * (2 * (d + 1)) = (d + 2) * (d + 3)
-- broken: 0 < carries 3 2 ==> carries 3 2 ≤ 0
-- broken: (h : t * j = 0) ==> (h : j * t = t)
-- broken: (e : n + n = n * n) : n = 2 ==> (e : n + n = n * n) : n = 1
