/- CHECK-MOTION-908: the three ways to be a shape.  Lean core only.
   A number x of the bulk's shape (any finite list of values), two things with states i and j.
   If x has no push that leads it on, each thing goes its own way for each x: amplitude c x * a x i * b x j.
   The primed letters stand for the mirrored (conjugate) amplitudes. -/
section
variable {R X I J : Type} (add mul : R → R → R) (zero : R)
def total (add : R → R → R) (zero : R) (f : X → R) : List X → R
  | [] => zero
  | x :: xs => add (f x) (total add zero f xs)

theorem total_congr (f g : X → R) (h : ∀ x, f x = g x) (xs : List X) :
    total add zero f xs = total add zero g xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [total, h x, ih]

/-- The two things' joint table, the shape left out, is that of a shape unsure by mere chance (odds c x * c' x),
    each thing in a state of its own for each x.  So a superposition without push joins nothing. -/
theorem no_push_is_chance [Std.Commutative mul] [Std.Associative mul]
    (c c' : X → R) (a a' : X → I → R) (b b' : X → J → R) (xs : List X) (i i' : I) (j j' : J) :
    total add zero (fun x => mul (mul (mul (c x) (a x i)) (b x j)) (mul (mul (c' x) (a' x i')) (b' x j'))) xs
      = total add zero (fun x => mul (mul (c x) (c' x)) (mul (mul (a x i) (a' x i')) (mul (b x j) (b' x j')))) xs := by
  apply total_congr
  intro x
  ac_rfl

/-- Held fixed is the case of one value: the table is a plain product. -/
theorem held_is_product [Std.Commutative mul] [Std.Associative mul]
    (c c' : X → R) (a a' : X → I → R) (b b' : X → J → R) (x : X) (i i' : I) (j j' : J) :
    total add zero (fun x => mul (mul (mul (c x) (a x i)) (b x j)) (mul (mul (c' x) (a' x i')) (b' x j'))) [x]
      = add (mul (mul (c x) (c' x)) (mul (mul (a x i) (a' x i')) (mul (b x j) (b' x j')))) zero :=
  no_push_is_chance add mul zero c c' a a' b b' [x] i i' j j'
end

/-- Two springs tied to one number that has a push.  By hand: they could be unshared only if
    w²(q + 2p)² ≤ w² q²  (w: product of the ties, not nought; p, q: paces, above nought).  That never is. -/
theorem one_number_always_joins (w p q : Int) (hw : w ≠ 0) (hp : 0 < p) (hq : 0 < q) :
    w * w * (q * q) < w * w * ((q + 2 * p) * (q + 2 * p)) := by
  have h1 : 0 < w * w := by
    rcases Int.lt_or_gt_of_ne hw with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  have h2 : q < q + 2 * p := by omega
  have h3 : q * q < (q + 2 * p) * (q + 2 * p) :=
    Int.lt_of_lt_of_le (Int.mul_lt_mul_of_pos_left h2 hq)
      (Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h2) (by omega))
  exact Int.mul_lt_mul_of_pos_left h3 h1

#print axioms no_push_is_chance
#print axioms held_is_product
#print axioms one_number_always_joins
