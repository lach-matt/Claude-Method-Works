/- Item 1000: the README's way out. Lean 4, core only.
   A layer's place: a way (true: in, false: out), its distance from the middle in steps, and a mark of any sort A
   (its aim, its colour, all the other layers). One tick moves it one step. -/
namespace WayOut1000

/-- If no two states become one, and there is no place but these, a layer at the middle goes out, whatever its mark. -/
theorem turns {A : Type} (f : Bool × Nat × A → Bool × Nat × A)
    (inj : ∀ x y, f x = f y → x = y)
    (hin : ∀ k a, f (true, k + 1, a) = (true, k, a))
    (hout : ∀ k a, f (false, k, a) = (false, k + 1, a)) (a : A) :
    ∃ b, f (true, 0, a) = (false, 0, b) := by
  cases h : f (true, 0, a) with
  | mk w p =>
    cases p with
    | mk k b =>
      cases w with
      | true =>
        have e := inj (true, k + 1, b) (true, 0, a) (by rw [hin, h])
        simp at e
      | false =>
        cases k with
        | zero => exact ⟨b, rfl⟩
        | succ k =>
          have e := inj (false, k, b) (true, 0, a) (by rw [hout, h])
          simp at e

/-- With an endless room past the middle nothing is lost either, and nothing ever turns. -/
theorem room_no_turn : ∃ f : Int → Int, (∀ x y, f x = f y → x = y) ∧ ∀ z, f z < z :=
  ⟨fun z => z - 1, fun x y h => by simp at h; omega, fun z => by simp; omega⟩

def it {S : Type} (f : S → S) : Nat → S → S
  | 0, x => x
  | n + 1, x => f (it f n x)

/-- What comes in from far off is never in one state twice, unless it began there: so a middle with finitely many
    places can't keep it. -/
theorem never_same_twice {S : Type} (f : S → S) (inj : ∀ x y, f x = f y → x = y) (x : S) (n k : Nat)
    (h : it f (n + k) x = it f n x) : it f k x = x := by
  induction n with
  | zero => simpa [it] using h
  | succ n ih =>
    apply ih; apply inj
    have e : n + 1 + k = (n + k) + 1 := by omega
    rw [e] at h; exact h

/-- A layer coming out (e) that meets one going in (w) inside their common face (y > 0, y - w < 0) stays shut in. -/
theorem first_cant_pass (y e w : Int) (hy : 0 < y + e) (hs : y - w < 0) : (y + e) * (y - w) < 0 :=
  Int.mul_neg_of_pos_of_neg hy hs

/-- The area that every lawful rule keeps, for the difference of two layers (colour p, moment q). -/
def area (p q p' q' : Int) : Int := p * q' - q * p'

theorem film_turns_it (p q p' q' : Int) : area p (-q) p' (-q') = -(area p q p' q') := by
  unfold area; simp only [Int.mul_neg, Int.neg_mul]; omega

theorem film_isnt_lawful : ¬ ∀ p q p' q' : Int, area p (-q) p' (-q') = area p q p' q' := by
  intro h; have := h 1 0 0 1; revert this; decide

theorem order_turned_colours_changed_is (p q p' q' : Int) : area (-p) (-q) (-p') (-q') = area p q p' q' := by
  unfold area; simp only [Int.mul_neg, Int.neg_mul, Int.neg_neg]

/-- Room N^(4/3): with N = a^3 bits in room a^4 the count of beats has no N in it. -/
theorem same_for_every_N (a : Nat) : (a ^ 3) ^ 4 = (a ^ 4) ^ 3 := by
  rw [← Nat.pow_mul, ← Nat.pow_mul]

/-- The even part pushes most: a / (L (L + k) + a) is never over 1. -/
theorem even_part_pushes_most (a L k : Nat) : a ≤ L * (L + k) + a := Nat.le_add_left _ _

/-- The layer's distance squared, as a sum of a square and the spread, is never under the spread. -/
theorem never_under_the_spread (t t0 s : Int) : s ≤ (t - t0) * (t - t0) + s := by
  have h : 0 ≤ (t - t0) * (t - t0) := by
    rcases Int.le_total 0 (t - t0) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

/-- No n helps a hole that is too small here: if out takes as long as in, and in took longer than any face lasts. -/
theorem no_n_helps (tin tout : Nat) (life : Nat → Nat) (same : tout = tin) (slow : ∀ n, life n < tin) :
    ∀ n, ¬ tout ≤ life n := by
  intro n h; have := slow n; omega

end WayOut1000
