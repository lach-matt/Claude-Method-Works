/-! Holder938.lean -- item 938, the holder: the steps that are algebra or order.  Lean 4 core, no Mathlib.
Page: HOLDER-938.md.  Angles are counted in half turns of the heavy field: bulk 0, ours 1, strip 2, c(n)'s 3, bulk 4. -/

/-- half turns met on the way across: +1 for one that goes on, -1 for one that turns back -/
def turns : List Int → Int
  | [] => 0
  | a :: l => a + turns l

/-- planes that all turn on can never add up to nothing: the count is their number -/
theorem on_adds (n : Nat) : turns (List.replicate n 1) = n := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [List.replicate, turns, ih]; omega

theorem pair_stays : turns [1, 1] ≠ turns [] := by decide
theorem back_goes : turns [1, -1] = turns [] := by decide

/-- a counted angle has one value at a place, so ours (1) and c(n)'s (3) are never one sheet: no tube, no tips that
join -/
theorem no_neck {X : Type} (a : X → Int) (x : X) (h : a x = 1) : a x ≠ 3 := by omega

/-- like sides: the bend is `whole` outside; two half pushes leave nought in the strip, one whole push already does so
alone -/
theorem strip_flat (whole half : Int) (h : whole = 2 * half) : whole - 2 * half = 0 := by omega

/-- the move: up for down (c), light field half a turn on (z → -z), charge and mirror (each turns a rest energy's
sign, q and m).
Every term of the law is as before, the second wave (it knows only s) with it -/
theorem move_keeps (V : Int → Int → Int) (c s z q m w : Int) :
    V ((-c) * (-c)) s = V (c * c) s ∧ (-c) * (-z) = c * z ∧ ((-q) * (-m)) * (s * w) = (q * m) * (s * w) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.neg_mul_neg]
  · exact Int.neg_mul_neg c z
  · rw [Int.neg_mul_neg]

/-- without the charge the mirror alone turns the rest energy: then the law isn't kept -/
theorem mirror_alone : ∃ m s w : Int, (-m) * (s * w) ≠ m * (s * w) := ⟨1, 1, 1, by decide⟩

/-- what comes back after a third of a turn (2 sixths) and after a half (3 sixths) comes back after a sixth: no bill -/
theorem no_bill {A : Type} (V : Int → A) (h2 : ∀ x, V (x + 2) = V x) (h3 : ∀ x, V (x + 3) = V x) (x : Int) : V
    (x + 1) = V x := by
  have a := h3 (x + 1 - 3)
  have b := h2 (x - 2)
  have e1 : x + 1 - 3 + 3 = x + 1 := by omega
  have e2 : x - 2 + 2 = x := by omega
  have e3 : x + 1 - 3 = x - 2 := by omega
  rw [e1] at a; rw [e2] at b; rw [a, e3, ← b]

/-- at rest: push = pull of the shut-in waves + second wave, less the need.  A push that fades by e in one thickness
beats a pull
that goes as 1/gap^5 if the gap is over five thicknesses and the push is not under that pull -/
theorem steady (D F P : Int) (hD : 5 < D) (hF : 0 < F) (hP : F ≤ P) : 5 * F < D * P := by
  have h1 : 5 * F < D * F := Int.mul_lt_mul_of_pos_right hD hF
  have h2 : D * F ≤ D * P := Int.mul_le_mul_of_nonneg_left hP (by omega)
  omega

/-- two lights, two kept counts: if a hole that had no charge of ours is gone again and ours is all it was, what it
took over in all
had none -/
theorem balanced_only (before went after : Int) (kept : before = went + after) (same : after = before)
    : went = 0 := by omega

/-- lines: the move turns charge, so in at ours (-p) is the mirror state of out at theirs (+p), and only that -/
theorem in_here_out_there (ours theirs : Int) (mirror : theirs = -ours) (p : Int) (h : ours = -p) : theirs = p :=
    by omega

/-- no heat passes and one growth for both: the share of warmth and of atoms stays what it was -/
theorem share_stays (ours theirs grow : Nat) (a b : Nat) (h : a * theirs = b * ours) : a * (theirs * grow) = b *
    (ours * grow) := by
  rw [← Nat.mul_assoc, h, Nat.mul_assoc]
