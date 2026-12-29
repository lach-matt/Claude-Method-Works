/- Item 968, list N: what a hole holds and how it glows. Lean 4 core, no libraries.
   1 two_books       : a law that treats a step and its film alike gives (rate out) x (ways after) books that balance
   2 cap             : if nothing is doubled up, K insides need at least K ends (one-to-one into M gives K <= M)
   3 both_ways       : fed in one-to-one and let out one-to-one: ways in <= insides <= ways out
   4 sharp_count     : with the count sharp the mean of (count, colour) commutator is nought: the colour's odds stand
     still
   5 least_energy    : of all still holes with one outer size the uncharged one weighs least, by the inner size squared
   6 even_ray        : if every full stretch of an even ray sums to at least -c, the value itself is not below nought
   7 fed_hole        : at one size, bits in are at most bits out: no top by itself
   8 full_is_full    : what is shared in full with one leaves nought for a third (books) -/
namespace Find968N

def sum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n+1, f => sum n f + f n

theorem sum_add (n : Nat) (f g : Nat → Int) : sum n (fun i => f i + g i) = sum n f + sum n g := by
  induction n with
  | zero => simp [sum]
  | succ n ih => simp [sum, ih]; omega

theorem sum_zero (n : Nat) : sum n (fun _ => (0:Int)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sum, ih]

theorem sum_congr (n : Nat) (f g : Nat → Int) (h : ∀ i, f i = g i) : sum n f = sum n g := by
  have : f = g := funext h
  rw [this]

/-- sums over two lists may be swapped -/
theorem swap (m n : Nat) (p : Nat → Nat → Int) :
    sum m (fun i => sum n (fun j => p i j)) = sum n (fun j => sum m (fun i => p i j)) := by
  induction m with
  | zero => simp [sum, sum_zero]
  | succ m ih =>
      have : (fun j => sum (m+1) (fun i => p i j)) = (fun j => sum m (fun i => p i j) + p m j) := by
        funext j; rfl
      rw [this, sum_add, ← ih]; rfl

/-- 1. m ways above, n ways below; w i j the odds of a step down, r j i of the film.  If each step is as likely as its
film, the total out of all the ways above equals the total into them.  (Total out = m x mean rate out, total in =
n x mean rate in, so mean out / mean in = n/m: e to the change of room.) -/
theorem two_books (m n : Nat) (w r : Nat → Nat → Int) (film : ∀ i j, w i j = r j i) :
    sum m (fun i => sum n (fun j => w i j)) = sum n (fun j => sum m (fun i => r j i)) := by
  rw [swap]
  apply sum_congr; intro j
  apply sum_congr; intro i
  exact film i j

/-- 2. one-to-one from K into M gives K <= M (no two insides end alike) -/
theorem cap : ∀ (M K : Nat) (f : Nat → Nat), (∀ i, i < K → f i < M) →
    (∀ i j, i < K → j < K → f i = f j → i = j) → K ≤ M := by
  intro M
  induction M with
  | zero =>
      intro K f hr _
      cases K with
      | zero => exact Nat.le_refl 0
      | succ k => exact absurd (hr 0 (Nat.succ_pos k)) (Nat.not_lt_zero _)
  | succ M ih =>
      intro K f hr hi
      cases K with
      | zero => exact Nat.zero_le _
      | succ k =>
          apply Nat.succ_le_succ
          -- send the last way's place to the top
          let g : Nat → Nat := fun i => if f i = M then f k else f i
          apply ih k g
          · intro i hik
            show (if f i = M then f k else f i) < M
            by_cases h : f i = M
            · rw [if_pos h]
              have h1 := hr k (Nat.lt_succ_self k)
              have h2 : f k ≠ M := by
                intro e
                have := hi i k (Nat.lt_succ_of_lt hik) (Nat.lt_succ_self k) (h.trans e.symm)
                omega
              omega
            · rw [if_neg h]
              have := hr i (Nat.lt_succ_of_lt hik)
              omega
          · intro i j hik hjk hg
            have hi' := Nat.lt_succ_of_lt hik
            have hj' := Nat.lt_succ_of_lt hjk
            have hkk := Nat.lt_succ_self k
            have hg2 : (if f i = M then f k else f i) = (if f j = M then f k else f j) := hg
            by_cases h1 : f i = M
            · by_cases h2 : f j = M
              · exact hi i j hi' hj' (h1.trans h2.symm)
              · rw [if_pos h1, if_neg h2] at hg2
                have := hi k j hkk hj' hg2
                omega
            · by_cases h2 : f j = M
              · rw [if_neg h1, if_pos h2] at hg2
                have := hi i k hi' hkk hg2
                omega
              · rw [if_neg h1, if_neg h2] at hg2
                exact hi i j hi' hj' hg2

/-- 3. A ways of feeding, one-to-one into K insides; K insides one-to-one into B ways of glowing out -/
theorem both_ways (A K B : Nat) (f g : Nat → Nat)
    (hf : ∀ i, i < A → f i < K) (fi : ∀ i j, i < A → j < A → f i = f j → i = j)
    (hg : ∀ i, i < K → g i < B) (gi : ∀ i j, i < K → j < K → g i = g j → i = j) : A ≤ K ∧ K ≤ B :=
  ⟨cap K A f hf fi, cap B K g hg gi⟩

/-- if feeding and letting out are one and the same number of ways, the insides are just that many -/
theorem just_so (A K : Nat) (f g : Nat → Nat)
    (hf : ∀ i, i < A → f i < K) (fi : ∀ i j, i < A → j < A → f i = f j → i = j)
    (hg : ∀ i, i < K → g i < A) (gi : ∀ i j, i < K → j < K → g i = g j → i = j) : K = A := by
  have := both_ways A K A f g hf fi hg gi
  omega

/-- 4. H: the energy, self-adjoint for the pairing `p`; v of sharp count, H v = e v; C any colour. -/
theorem sharp_count {V : Type} (p : V → V → Int) (H C : V → V) (smul : Int → V → V) (v : V) (e : Int)
    (lin1 : ∀ a x y, p (smul a x) y = a * p x y) (lin2 : ∀ a x y, p x (smul a y) = a * p x y)
    (adj : ∀ x y, p (H x) y = p x (H y)) (sharp : H v = smul e v)
    (Clin : ∀ a x, C (smul a x) = smul a (C x)) :
    p v (H (C v)) - p v (C (H v)) = 0 := by
  have a : p v (H (C v)) = e * p v (C v) := by rw [← adj, sharp, lin1]
  have b : p v (C (H v)) = e * p v (C v) := by rw [sharp, Clin, lin2]
  omega

/-- 5. weight of a still hole goes as (outer size)^2 + (inner size)^2 -/
theorem least_energy (outer inner : Int) : outer * outer ≤ outer * outer + inner * inner := by
  have : 0 ≤ inner * inner := by
    cases Int.le_total 0 inner with
    | inl h => exact Int.mul_nonneg h h
    | inr h => exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

/-- and it is that least only without an inner size -/
theorem least_only_empty (outer inner : Int) (h : outer * outer + inner * inner = outer * outer) : inner = 0 := by
  have h0 : inner * inner = 0 := by omega
  cases Int.mul_eq_zero.mp h0 with
  | inl h => exact h
  | inr h => exact h

/-- 6. even along the ray: n steps sum to n T.  If no stretch falls under -c, T is not below nought -/
theorem even_ray (T c : Int) (h : ∀ n : Nat, -c ≤ (n : Int) * T) : 0 ≤ T := by
  cases Int.lt_or_le T 0 with
  | inr h0 => exact h0
  | inl h0 =>
      exfalso
      have h1 := h (c.natAbs + 1)
      have h2 : c ≤ (c.natAbs : Int) := Int.le_natAbs
      have h3 : ((c.natAbs + 1 : Nat) : Int) * T ≤ ((c.natAbs + 1 : Nat) : Int) * (-1) :=
        Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
      omega

/-- 7. second law at one size: room before + bits in <= room after + bits out, room unchanged -/
theorem fed_hole (room bin bout : Nat) (law : room + bin ≤ room + bout) : bin ≤ bout := by omega

/-- ... and it sets no top: any feed is lawful if as much glows out -/
theorem no_top (room bin : Nat) : ∃ bout, room + bin ≤ room + bout ∧ bin ≤ bout := ⟨bin, by omega, by omega⟩

/-- 8. the books of sharing: with a full share, a third gets nought (S(ab)=0 so S(abc)=S(c)) -/
theorem full_is_full (sa sc sac : Int) (whole : sac = sa + sc) : sa + sc - sac = 0 := by omega

end Find968N
