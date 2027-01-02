/-! HOLD36-1069. Core Lean only. Gravity's 36 parts and the hold of position n's plane. -/
namespace Hold1069

/-- "own" = one of the plane's four directions, else square to it -/
def own (i : Fin 8) : Bool := i.val < 4
def pairs : List (Fin 8 × Fin 8) := ((List.finRange 8).flatMap fun i => (List.finRange 8).map fun j => (i, j)).filter fun p => p.1.val ≤ p.2.val
def mixed (p : Fin 8 × Fin 8) : Bool := own p.1 != own p.2
def both (p : Fin 8 × Fin 8) : Bool := own p.1 && own p.2

theorem ten_sixteen_ten : pairs.length = 36 ∧ (pairs.filter both).length = 10 ∧ (pairs.filter mixed).length = 16 := by decide
/-- the eight that bind a moment (time's row): four of the plane's own, four mixed -/
theorem eight_that_bind : let r := pairs.filter fun p => p.1 == 0 || p.2 == 0
    r.length = 8 ∧ (r.filter both).length = 4 ∧ (r.filter mixed).length = 4 := by decide
/-- the eight that bind across a plane (in/out's row): four mixed, four of the hidden ones -/
theorem eight_across : let r := pairs.filter fun p => p.1 == 4 || p.2 == 4
    r.length = 8 ∧ (r.filter mixed).length = 4 ∧ (r.filter both).length = 0 := by decide

theorem sq_nonneg (x : Int) : 0 ≤ x*x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
/-- what moves has an "along": its square is below nought, and the square part's isn't -/
theorem along_never_nought (t x y z n m : Int) (hm : 0 < m) (hn : 0 ≤ n)
    (h : -(t*t) + x*x + y*y + z*z + n = -m) : t ≠ 0 := by
  intro ht; subst ht
  have h1 := sq_nonneg x; have h2 := sq_nonneg y; have h3 := sq_nonneg z
  simp at h; omega

/-- a lump's sixteen are all nought just if its push square to the plane is -/
theorem sixteen_nought_iff (a b : Fin 4 → Int) (ha : a 0 ≠ 0) :
    (∀ i j, a i * b j = 0) ↔ ∀ j, b j = 0 := by
  constructor
  · intro h j; rcases Int.mul_eq_zero.mp (h 0 j) with h' | h'
    · exact absurd h' ha
    · exact h'
  · intro h i j; rw [h j, Int.mul_zero]

/-- a part that a mirror turns over and leaves alike is nought -/
theorem mirror_nought (p : Int) (h : p = -p) : p = 0 := by omega

/-- where the hole is, counted from the ring on which n's plane ends at it -/
def sum (v : Nat → Int) : Nat → Int | 0 => 0 | k+1 => sum v k + v k
/-- as long as the ring is on the hole, what its push off the plane adds up to stays within the hole's width -/
theorem on_it_then_bounded (d : Nat → Int) (r : Int) (h : ∀ k, -r ≤ d k ∧ d k ≤ r) (k : Nat) :
    -(2*r) ≤ sum (fun i => d (i+1) - d i) k ∧ sum (fun i => d (i+1) - d i) k ≤ 2*r := by
  have e : ∀ k, sum (fun i => d (i+1) - d i) k = d k - d 0 := by
    intro k; induction k with
    | zero => simp [sum]
    | succ n ih => simp only [sum, ih]; omega
  rw [e k]; have := h k; have := h 0; omega
/-- X2: what is exact, both ways: where it stood at first and what it moved since, together within r -/
theorem together_just_if (y ring r s0 s : Int) (h : y - ring = s0 + s) :
    (ring - r ≤ y ∧ y ≤ ring + r) ↔ (-r ≤ s0 + s ∧ s0 + s ≤ r) := by omega
/-- and a push of one sign, however small, doesn't keep it -/
theorem steady_push_leaves (v : Nat → Int) (h : ∀ k, 1 ≤ v k) (k : Nat) : (k : Int) ≤ sum v k := by
  induction k with
  | zero => simp [sum]
  | succ n ih => simp only [sum]; have := h n; omega

/-- quiet isn't together: held 100 beside, no push ever, never on it -/
theorem quiet_isnt_together : ∃ d : Nat → Int, (∀ k, d (k+1) - d k = 0) ∧ ∀ k, ¬ (-1 ≤ d k ∧ d k ≤ 1) :=
  ⟨fun _ => 100, fun _ => by simp, fun _ => by show ¬ ((-1:Int) ≤ 100 ∧ (100:Int) ≤ 1); omega⟩
/-- together isn't quiet: the ring goes along with a hole that moves -/
theorem together_isnt_quiet : ∃ y ring : Nat → Int, (∀ k, -1 ≤ y k - ring k ∧ y k - ring k ≤ 1) ∧ ∀ k, y (k+1) - y k ≠ 0 :=
  ⟨fun k => k, fun k => k, fun k => by show -1 ≤ (k:Int) - k ∧ (k:Int) - k ≤ 1; omega,
   fun k => by show ((k+1 : Nat) : Int) - (k : Int) ≠ 0; omega⟩

/-- the catch: free things (energy e at least their push p), with the energy g - 1 + m to share, take the push P -/
def tot : List (Int × Int) → Int × Int | [] => (0, 0) | a :: l => ((tot l).1 + a.1, (tot l).2 + a.2)
theorem free_things (l : List (Int × Int)) (h : ∀ a ∈ l, a.2 ≤ a.1) : (tot l).2 ≤ (tot l).1 := by
  induction l with
  | nil => simp [tot]
  | cons a l ih =>
    have h1 := h a (by simp); have h2 := ih (fun b hb => h b (by simp [hb])); simp only [tot]; omega
theorem least_weight (l : List (Int × Int)) (h : ∀ a ∈ l, a.2 ≤ a.1) (spare m P : Int)
    (hE : (tot l).1 = spare + m) (hP : (tot l).2 = P) : P - spare ≤ m := by
  have := free_things l h; omega

#print axioms sixteen_nought_iff
#print axioms on_it_then_bounded
#print axioms least_weight
end Hold1069
