/- Next36.lean -- item 947 (with 948): what gravity's 36 say of what may lie next to us.  Lean 4 core only.
   Directions 0..7: time, our three, the depth (4), the three walls' ways (5, 6, 7). -/

/-- It takes two broken mirrors: a neighbour that breaks only the mirror of direction k leaves every part with two
    different feet at least one mirror, so all 28 stay nought. -/
theorem one_mirror_is_not_enough : ∀ k i j : Fin 8, i ≠ j → i ≠ k ∨ j ≠ k := by decide

def pairs : List (Nat × Nat) := (List.range 8).flatMap fun i => ((List.range 8).filter (i < ·)).map fun j => (i, j)

/-- parts that may come on if the neighbour lies off along the first m hidden directions at once -/
def slant (m : Nat) : List (Nat × Nat) := pairs.filter fun p => 4 ≤ p.1 && p.1 < 4 + m && 4 ≤ p.2 && p.2 < 4 + m

theorem slant_counts : pairs.length = 28 ∧ (List.range 5).map (fun m => (slant m).length) = [0, 0, 1, 3, 6] := by decide

/-- never one of the sixteen passages, never one of our own ten -/
theorem at_rest_no_passage : ∀ p ∈ slant 4, 4 ≤ p.1 ∧ 4 ≤ p.2 := by decide

/-- One constant: a new room's four slopes, squared, add up to what ours do.  So it is steeper than ours along at
least one
    of our four directions (or it is one of our own rooms), and never along all four. -/
theorem one_to_three (g1 g2 g3 g4 c1 c2 c3 c4 : Nat) (h : g1 + g2 + g3 + g4 = c1 + c2 + c3 + c4) :
    ¬ (c1 < g1 ∧ c2 < g2 ∧ c3 < g3 ∧ c4 < g4) ∧
    ((c1 < g1 ∨ c2 < g2 ∨ c3 < g3 ∨ c4 < g4) ∨ (g1 = c1 ∧ g2 = c2 ∧ g3 = c3 ∧ g4 = c4)) := by omega

def ways : List (List Nat) :=
  -- 0: not steeper; 1, 2: steeper, on which side
  (List.range 81).map fun n => [n % 3, n / 3 % 3, n / 9 % 3, n / 27 % 3]

set_option maxRecDepth 4000 in
/-- 81 ways less our own and less the sixteen that reach along all four: 64 -/
theorem sixty_four : (ways.filter fun w => w.any (· ≠ 0)).length = 80 ∧
    (ways.filter fun w => w.any (· ≠ 0) && !(w.all (· ≠ 0))).length = 64 := by decide

/-- New amounts of a universe that shares 3, 2, 1, 0 of our four sheets: n(n+1)/2 products of n arrows, less our ten. -/
theorem new_amounts : [5, 6, 7, 8].map (fun n => n * (n + 1) / 2 - 10) = [5, 11, 18, 26] ∧ 10 + 16 + 10 = 36 := by decide

/-- A place off ours is weaker: the depth factor there is over one, so gravity, one over its square, is under one. -/
theorem weaker (c t : Nat) (hc : 0 < c) (ht : 0 < t) : 1 < (1 + c * t) * (1 + c * t) := by
  have h : 0 < c * t := Nat.mul_pos hc ht
  have h2 : 1 + c * t ≤ (1 + c * t) * (1 + c * t) := Nat.le_mul_of_pos_right _ (by omega)
  omega

/-- An index with one cell seated is closed: a cell that has only values already seated is that cell. -/
theorem one_seat_asks_nothing {n : Nat} {α : Fin n → Type} (us x : ∀ i, α i) (h : ∀ i, x i = us i) : x = us := funext h

/-- Two new rooms, one steeper than ours along one line only, the other along the other only (p, q: by how much; a,
b: by how
    much each is gentler along the other's line; u, v: how far off).  A place on the slant needs a b < p q ... -/
theorem slant_needs (p q a b y z : Nat) (h1 : a * z < p * y) (h2 : b * y < q * z) : a * b < p * q := by
  have h := Nat.mul_lt_mul'' h1 h2
  have e1 : a * z * (b * y) = (a * b) * (z * y) := by grind
  have e2 : p * y * (q * z) = (p * q) * (z * y) := by grind
  rw [e1, e2] at h
  exact Nat.lt_of_mul_lt_mul_right h

/-- ... and if so there is one (told in units of p q - a b). -/
theorem slant_has (p q a b u v : Int) :
    p * (q * u + a * v) - a * (b * u + p * v) = (p * q - a * b) * u ∧
    q * (b * u + p * v) - b * (q * u + a * v) = (p * q - a * b) * v := by constructor <;> grind

/-- How much must a next sheet lean, with one constant?  c is our bend that way, x y z the other three; the new room
is steeper
    by D that way and gentler by u v w along the others, and as steep in all.  Then (c D)^2 <
(x^2+y^2+z^2)(u^2+v^2+w^2): the
    lean's tangent is over c / sqrt(x^2+y^2+z^2).  For a wall among three alike that is 1/sqrt 2, 35.3 degrees. -/
theorem must_lean (c D x y z u v w : Int) (hc : 0 < c) (hD : 0 < D)
    (h : (c + D) * (c + D) + (x - u) * (x - u) + (y - v) * (y - v) + (z - w) * (z - w) = c * c + x * x + y * y + z * z) :
    (c * D) * (c * D) < (x * x + y * y + z * z) * (u * u + v * v + w * w) := by
  have sq (n : Int) : 0 ≤ n * n := by
    rcases Int.le_total 0 n with p | p
    · exact Int.mul_nonneg p p
    · exact Int.mul_nonneg_of_nonpos_of_nonpos p p
  have hcD : 0 < c * D := Int.mul_pos hc hD
  have e : 2 * (x * u + y * v + z * w) = 2 * (c * D) + D * D + (u * u + v * v + w * w) := by grind
  have hDD : 0 < D * D := Int.mul_pos hD hD
  have hP : c * D < x * u + y * v + z * w := by have := sq u; have := sq v; have := sq w; omega
  have h1 : (c * D) * (c * D) < (x * u + y * v + z * w) * (x * u + y * v + z * w) :=
    Int.mul_lt_mul hP (Int.le_of_lt hP) hcD (by omega)
  have h2 : (x * x + y * y + z * z) * (u * u + v * v + w * w) = (x * u + y * v + z * w) * (x * u + y * v + z * w)
      + (x * v - y * u) * (x * v - y * u) + (x * w - z * u) * (x * w - z * u) + (y * w - z * v) * (y * w - z * v)
    := by grind
  have := sq (x * v - y * u); have := sq (x * w - z * u); have := sq (y * w - z * v)
  omega

/-- Moves as tables on the three numbers (second time, time, depth), signs - - +.  Clock with the boost of time and depth
    is the stretch, the step down the depth, with nothing left over. -/
abbrev T3 := Fin 3 → Fin 3 → Int
def mul (a b : T3) : T3 := fun i j => a i 0 * b 0 j + a i 1 * b 1 j + a i 2 * b 2 j
def com (a b : T3) : T3 := fun i j => mul a b i j - mul b a i j
def eta : Fin 3 → Int := fun i => if i = 2 then 1 else -1
def move (a b : Fin 3 → Int) : T3 := fun i j => a i * (b j * eta j) - b i * (a j * eta j)
def e (k : Fin 3) : Fin 3 → Int := fun i => if i = k then 1 else 0
def clock : T3 := move (fun i => e 0 i + e 2 i) (e 1)
def boost : T3 := move (e 1) (e 2)
def stretch : T3 := move (e 0) (e 2)

theorem clock_with_boost_is_the_step : ∀ i j, com clock boost i j = stretch i j
    ∨ com clock boost i j = - stretch i j := by decide
theorem step_exact : (∀ i j, com clock boost i j = stretch i j) ∨ (∀ i j, com clock boost i j = - stretch i j)
    := by decide

/- broken copies, each of which must be refused (see `python3 next36_947.py --lean`)
--BAD theorem b1 : ∀ k i j : Fin 8, i ≠ k ∨ j ≠ k := by decide
--BAD theorem b2 : (List.range 5).map (fun m => (slant m).length) = [0, 1, 2, 3, 6] := by decide
--BAD theorem b3 : ∀ p ∈ pairs, 4 ≤ p.1 := by decide
--BAD theorem b4 (g1 g2 g3 g4 c1 c2 c3 c4 : Nat) (h : g1 + g2 + g3 + g4 = c1 + c2 + c3 + c4) : ¬ (c1 < g1 ∧ c2 < g2 ∧
--+ c3 < g3) := by omega
--BAD theorem b5 (g1 g2 g3 g4 c1 c2 c3 c4 : Nat) (h : g1 + g2 + g3 + g4 ≤ c1 + c2 + c3 + c4) : (c1 < g1 ∨ c2 < g2 ∨
--+ c3 < g3 ∨ c4 < g4) ∨ (g1 = c1 ∧ g2 = c2 ∧ g3 = c3 ∧ g4 = c4) := by omega
--BAD set_option maxRecDepth 4000 in theorem b6 : (ways.filter fun w => w.any (· ≠ 0)).length = 64 := by decide
--BAD theorem b7 : [5, 6, 7, 8].map (fun n => n * (n + 1) / 2 - 10) = [5, 10, 18, 26] := by decide
--BAD theorem b8 (c t : Nat) (hc : 0 < c) : 1 < (1 + c * t) * (1 + c * t) := by have h := hc; omega
--BAD theorem b9 (p q a b u v : Int) : p * (q * u + a * v) - a * (b * u + p * v) = (p * q + a * b) * u := by grind
--BAD theorem b11 (c D x y z u v w : Int) (hc : 0 < c) (hD : 0 < D) (h : (c + D) * (c + D) + (x - u) * (x - u) + (y -
--+ v) * (y - v) + (z - w) * (z - w) = c * c + x * x + y * y + z * z) : (x * x + y * y + z * z) * (u * u + v * v + w * w)
--+ < (c * D) * (c * D) := by grind
--BAD theorem b10 : ∀ i j, com clock boost i j = 0 := by decide
-/
