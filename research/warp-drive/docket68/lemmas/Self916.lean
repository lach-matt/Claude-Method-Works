/- Item 916, self. Lean 4 core only, no gaps. Whole numbers stand for sizes; operators are maps on any V. -/

/- 1. What goes together with every move of A is the same after a move: B can't tell where A is. -/
theorem blind_to_place {V : Type} (f u ui : V → V) (h : ∀ v, f (u v) = u (f v)) (i : ∀ v, u (ui v) = v) :
    ∀ v, u (f (ui v)) = f v := by
  intro v; rw [← h, i]

/- 2. Run's mean: if (energy at the end x chance of the run) = (energy at the start) x (chance of the run) in every state
   c, s of two places with unlike energies, then the chance of the run is one number: nothing is recorded. -/
theorem run_is_blind (a1 a2 b1 b2 b c1 c2 k : Int) (ne : a1 ≠ a2)
    (h : ∀ c s : Int, (c*c + s*s) * (c*c*c1 + s*s*c2 + 2*(c*s)*k) = (c*c*a1 + s*s*a2) * (c*c*b1 + s*s*b2 + 2*(c*s)*b)) :
    b = 0 ∧ b1 = b2 := by
  have h10 : c1 = a1 * b1 := by have := h 1 0; simpa using this
  have h01 : c2 = a2 * b2 := by have := h 0 1; simpa using this
  have h11 : 2 * (c1 + c2 + 2*k) = (a1 + a2) * (b1 + b2 + 2*b) := by have := h 1 1; simpa using this
  have hm : 2 * (c1 + c2 + -2*k) = (a1 + a2) * (b1 + b2 + -2*b) := by have := h 1 (-1); simpa using this
  have h21 : 5 * (4*c1 + c2 + 4*k) = (4*a1 + a2) * (4*b1 + b2 + 4*b) := by have := h 2 1; simpa using this
  simp only [Int.add_mul, Int.mul_add, Int.mul_assoc] at h11 hm h21
  have q1 := Int.mul_left_comm a1 2 b; have q2 := Int.mul_left_comm a2 2 b
  have q3 := Int.mul_left_comm a1 (-2) b; have q4 := Int.mul_left_comm a2 (-2) b
  have q5 := Int.mul_left_comm a1 4 b; have q6 := Int.mul_left_comm a2 4 b
  have q7 := Int.mul_left_comm a1 4 b1; have q8 := Int.mul_left_comm a2 4 b1
  have e1 : (a1 - a2) * b = 0 := by rw [Int.sub_mul]; omega
  have e2 : (a1 - a2) * (b1 - b2) = 0 := by rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have n0 : a1 - a2 ≠ 0 := by omega
  constructor
  · exact (Int.mul_eq_zero.mp e1).resolve_left n0
  · have := (Int.mul_eq_zero.mp e2).resolve_left n0; omega

/- 3. The dark middle: a run is (x1, x3), places at two times; half way it is at (x1+x3)/2. Same side in every run:
   then the mean way from the middle, half way, is the mean of both: it can't be less. -/
def sumBy (f : Int × Int → Int) : List (Int × Int) → Int
  | [] => 0
  | r :: l => f r + sumBy f l
theorem same_side (l : List (Int × Int)) (h : ∀ r ∈ l, (0 ≤ r.1 ∧ 0 ≤ r.2) ∨ (r.1 ≤ 0 ∧ r.2 ≤ 0)) :
    sumBy (fun r => ((r.1 + r.2).natAbs : Int)) l
      = sumBy (fun r => (r.1.natAbs : Int)) l + sumBy (fun r => (r.2.natAbs : Int)) l := by
  induction l with
  | nil => rfl
  | cons r l ih =>
    have hr := h r (by simp); have hl := ih (fun q hq => h q (by simp [hq]))
    simp only [sumBy, hl]; omega
theorem dark_middle (l : List (Int × Int)) (h : ∀ r ∈ l, (0 ≤ r.1 ∧ 0 ≤ r.2) ∨ (r.1 ≤ 0 ∧ r.2 ≤ 0))
    (waist : sumBy (fun r => ((r.1 + r.2).natAbs : Int)) l
      < sumBy (fun r => (r.1.natAbs : Int)) l + sumBy (fun r => (r.2.natAbs : Int)) l) : False := by
  have := same_side l h; omega

/- 4. Two sure weights at neighbour spots: their order doesn't matter there, so what flows between them is nought. -/
theorem sure_so_no_flow {V : Type} (sm : Int → V → V) (A B : V → V) (v : V) (a b : Int)
    (ss : ∀ k l w, sm k (sm l w) = sm (k*l) w) (la : ∀ k w, A (sm k w) = sm k (A w))
    (lb : ∀ k w, B (sm k w) = sm k (B w))
    (ha : A v = sm a v) (hb : B v = sm b v) : A (B v) = B (A v) := by
  rw [hb, la, ha, lb, hb, ss, ss, Int.mul_comm]

/- 5. The ties close: read by any number-valued reading r. S: shape, T: matter; each leaves the other alone.
Both ties hold.
   Shape's flow x (quantum p), matter's flow y (quantum q), and the tie of flows x + y = 0: one quantum, or no flow. -/
theorem ties_close {V : Type} (add : V → V → V) (r : V → Int) (z v : V) (S S' T T' : V → V)
    (rz : r z = 0) (ra : ∀ a b, r (add a b) = r a + r b)
    (aS : ∀ a b, S (add a b) = add (S a) (S b)) (aS' : ∀ a b, S' (add a b) = add (S' a) (S' b))
    (aT : ∀ a b, T (add a b) = add (T a) (T b)) (aT' : ∀ a b, T' (add a b) = add (T' a) (T' b))
    (zS : S z = z) (zS' : S' z = z) (zT : T z = z) (zT' : T' z = z)
    (c1 : ∀ w, S (T' w) = T' (S w)) (c2 : ∀ w, T (S' w) = S' (T w))
    (tie : add (S v) (T v) = z) (tie' : add (S' v) (T' v) = z)
    (p q x y : Int) (hS : r (S (S' v)) - r (S' (S v)) = p * x) (hT : r (T (T' v)) - r (T' (T v)) = q * y)
    (flow : x + y = 0) : p = q ∨ y = 0 := by
  have e1 : r (S (add (S' v) (T' v))) + r (T (add (S' v) (T' v))) = 0 := by rw [tie', zS, zT, rz]; rfl
  have e2 : r (S' (add (S v) (T v))) + r (T' (add (S v) (T v))) = 0 := by rw [tie, zS', zT', rz]; rfl
  rw [aS, aT, ra, ra] at e1; rw [aS', aT', ra, ra] at e2
  rw [c1, c2] at e1
  have hx : x = -y := by omega
  subst hx
  have k : (q - p) * y = 0 := by rw [Int.sub_mul]; rw [Int.mul_neg] at hS; omega
  rcases Int.mul_eq_zero.mp k with h | h
  · left; omega
  · right; exact h

/- 6. The purse: right after the find the weight there is w, before it was the mean u < w, nothing flowed:
the purse is below nought. -/
theorem purse_below (w u purse : Int) (h : u < w) (kept : w + purse = u) : purse < 0 := by omega

#print axioms blind_to_place
#print axioms run_is_blind
#print axioms dark_middle
#print axioms sure_so_no_flow
#print axioms ties_close
#print axioms purse_below
