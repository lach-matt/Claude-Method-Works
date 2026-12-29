/- Time992.lean (item 992).  Lean 4, core only.  Time is no line and looks like one from within: the steps that are
algebra.
   A history gives each beat a state.  On a ring of N beats it is told by the beats 0 .. N - 1; unrolled, beat n shows
   what beat n % N shows. -/
namespace Time992

/-- A clock that is carried adds something at every step, so of two marks on one way the later always shows more. -/
theorem count_adds_up (f : Nat → Int) (up : ∀ n, f n < f (n + 1)) (m k : Nat) : f m < f (m + k + 1) := by
  induction k with
  | zero => exact up m
  | succ k ih => have := up (m + k + 1); exact Int.lt_trans ih this

/-- (b), first half.  A law that is told on pieces of w beats and holds all round a ring holds all along the line on
    which that ring is laid out turn after turn. -/
theorem ring_on_line {S : Type} (law : (Nat → S) → Prop) (N : Nat) (r : Nat → S)
    (round : ∀ i, i < N → law (fun j => r ((i + j) % N))) (hN : 0 < N) :
    ∀ n, law (fun j => (fun k => r (k % N)) (n + j)) := by
  intro n
  have h := round (n % N) (Nat.mod_lt n hN)
  have e : (fun j => r ((n % N + j) % N)) = (fun j => (fun k => r (k % N)) (n + j)) := by
    funext j; simp [Nat.add_mod]
  rw [e] at h; exact h

/-- (b), second half.  What is laid out is alike after every turn; and a line's history that is alike after every turn
is a
    ring's. -/
theorem laid_out_is_alike {S : Type} (N : Nat) (r : Nat → S) (n : Nat) : r ((n + N) % N) = r (n % N) := by
  simp

theorem alike_is_a_ring {S : Type} (N : Nat) (u : Nat → S) (alike : ∀ n, u (n + N) = u n) (n : Nat) :
    u n = u (n % N) := by
  have h : ∀ q r, u (r + N * q) = u r := by
    intro q
    induction q with
    | zero => intro r; simp
    | succ q ih => intro r; rw [Nat.mul_succ, ← Nat.add_assoc, alike]; exact ih r
  have := h (n / N) (n % N)
  rw [Nat.mod_add_div] at this; exact this

/-- So no finding proves a ring: whatever some ring shows some line shows.  (`Ring`, `Line`: the lawful histories;
    `lay`: the laying out; a finding is read along the way, so it can't tell the two.) -/
theorem no_finding_proves_a_ring {Ring Line : Type} (lay : Ring → Line) (onRing : Ring → Prop) (onLine : Line → Prop)
    (same : ∀ r, onRing r → onLine (lay r)) (seen : ∃ r, onRing r) : ∃ l, onLine l :=
  seen.elim fun r h => ⟨lay r, same r h⟩

/-- What never falls and comes round has never risen: on a ring heat's law leaves disorder as it is, and no record is
made. -/
theorem never_falls_comes_round_stays (s : Nat → Int) (N : Nat) (never : ∀ n, s n ≤ s (n + 1)) (home : s N = s 0) (i :
    Nat) (hi : i ≤ N) : s i = s 0 := by
  have up : ∀ m k, s m ≤ s (m + k) := by
    intro m k
    induction k with
    | zero => simp
    | succ k ih => have := never (m + k); have e : m + (k + 1) = m + k + 1 := by omega
                   rw [e]; omega
  have a := up 0 i
  have b := up i (N - i)
  have e : i + (N - i) = N := by omega
  rw [e] at b; simp at a; omega

/-- So on a ring there is no number that rises for whoever goes round. -/
theorem no_number_rises_round (s : Nat → Int) (N : Nat) (hN : 0 < N) (up : ∀ n, s n < s (n + 1)) : s N ≠ s 0 := by
  have := count_adds_up s up 0 (N - 1)
  have e : 0 + (N - 1) + 1 = N := by omega
  rw [e] at this; omega

/-- With quanta (two states): a round that gives every look back, A V = V A for all A, is the same number on both. -/
theorem only_a_plain_number (a b c d : Int)
    (all : ∀ x y z w : Int, a * x + b * z = x * a + y * c ∧ a * y + b * w = x * b + y * d ∧
      c * x + d * z = z * a + w * c ∧ c * y + d * w = z * b + w * d) : b = 0 ∧ c = 0 ∧ a = d := by
  have h := all 1 0 0 0
  have k := all 0 1 0 0
  omega

/-- Straight down the depth, at one place of our sky (nothing apart along v), all who keep to our four find one order. -/
theorem one_order_for_ours (g dt v : Int) (hg : 0 < g) : 0 < g * (dt - v * 0) ↔ 0 < dt := by
  have e : g * (dt - v * 0) = g * dt := by simp
  rw [e]; constructor
  · intro h
    rcases Int.lt_or_le 0 dt with p | p
    · exact p
    · exact absurd (Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hg) p) (Int.not_le.mpr h)
  · intro h; exact Int.mul_pos hg h

/-- Whether in/out is a way or time at a spot is the same for all who pass there: the square of size's slope doesn't
    change under a push (g, k). -/
theorem same_for_all_there (a b g k : Int) :
    (g * a + k * b) * (g * a + k * b) - (k * a + g * b) * (k * a + g * b) = (a * a - b * b) * (g * g - k * k) := by
  grind

end Time992
