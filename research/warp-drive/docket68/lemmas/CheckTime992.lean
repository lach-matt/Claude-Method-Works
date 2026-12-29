/- CheckTime992.lean: second reading of TIME-992 (item 992).  Lean 4, core only.
   A step from one thing to another is told by dt (its time) and dx (its way), light's pace 1.  An observer's own line
   is given by whole numbers g, k with |k| < g: it puts the second thing later just if g dt - k dx is above nought. -/
namespace CheckTime992

/-- First for every observer: just where light, or something slower, can go from the one to the other. -/
theorem order_is_what_all_lines_share (dt dx : Int) :
    (∀ g k : Int, k < g → -g < k → 0 < g * dt - k * dx) ↔ (0 < dt ∧ dx ≤ dt ∧ -dx ≤ dt) := by
  constructor
  · intro h
    have h0 : 0 < dt := by have := h 1 0 (by omega) (by omega); omega
    refine ⟨h0, ?_, ?_⟩
    · rcases Int.lt_or_le dt dx with p | p
      · have := h dx dt p (by omega)
        rw [Int.mul_comm dx dt] at this; omega
      · exact p
    · rcases Int.lt_or_le dt (-dx) with p | p
      · have := h (-dx) (-dt) (by omega) (by omega)
        have e : -dx * dt - -dt * dx = 0 := by
          rw [Int.neg_mul, Int.neg_mul, Int.mul_comm dx dt]; omega
        omega
      · exact p
  · rintro ⟨h0, a, b⟩ g k p q
    have e : (g - k) * (dt + dx) + (g + k) * (dt - dx) = 2 * (g * dt - k * dx) := by grind
    have u : 0 < g - k := by omega
    have v : 0 < g + k := by omega
    rcases Int.lt_or_le 0 (dt + dx) with r | r
    · have := Int.mul_pos u r
      have := Int.mul_nonneg (Int.le_of_lt v) (show (0 : Int) ≤ dt - dx by omega)
      omega
    · have := Int.mul_pos v (show (0 : Int) < dt - dx by omega)
      have := Int.mul_nonneg (Int.le_of_lt u) (show (0 : Int) ≤ dt + dx by omega)
      omega

def Before (p q : Int × Int) : Prop := 0 < q.1 - p.1 ∧ q.2 - p.2 ≤ q.1 - p.1 ∧ -(q.2 - p.2) ≤ q.1 - p.1

/-- So time is no line, not even one with ties: a and b have no order, nor have b and c, yet a is before c. -/
theorem no_line_for_all : ∃ a b c : Int × Int,
    ¬ Before a b ∧ ¬ Before b a ∧ ¬ Before b c ∧ ¬ Before c b ∧ Before a c :=
  ⟨(0, 0), (1, 5), (2, 0), by unfold Before; omega, by unfold Before; omega, by unfold Before; omega,
    by unfold Before; omega, by unfold Before; omega⟩

/-- And everyone's own way is one: of any two marks on it the one comes before the other. -/
theorem own_way_is_a_line (w : Nat → Int × Int) (go : ∀ n, Before (w n) (w (n + 1))) (m n : Nat) :
    m = n ∨ Before (w m) (w n) ∨ Before (w n) (w m) := by
  have up : ∀ a k, Before (w a) (w (a + k + 1)) := by
    intro a k
    induction k with
    | zero => exact go a
    | succ k ih =>
      have := go (a + k + 1)
      have e : a + (k + 1) + 1 = a + k + 1 + 1 := by omega
      rw [e]; unfold Before at *; omega
  rcases Nat.lt_trichotomy m n with h | h | h
  · right; left; have := up m (n - m - 1); have e : m + (n - m - 1) + 1 = n := by omega
    rw [e] at this; exact this
  · left; exact h
  · right; right; have := up n (m - n - 1); have e : n + (m - n - 1) + 1 = m := by omega
    rw [e] at this; exact this

/-- A machine that comes round and keeps records: a tape of two marks, a memory of two, and a place that goes round
    0 .. 3.  At each beat the mark at place % 2 is written into the memory (or taken out, if it is there). -/
def beat (s : Fin 4 × (Bool × Bool) × (Bool × Bool)) : Fin 4 × (Bool × Bool) × (Bool × Bool) :=
  (s.1 + 1, s.2.1, if s.1.val % 2 = 0 then (xor s.2.2.1 s.2.1.1, s.2.2.2) else (s.2.2.1, xor s.2.2.2 s.2.1.2))

/-- After four beats everything is as it was, whatever it was; and half way round the whole tape is on record. -/
theorem comes_round_with_records :
    (∀ p a b c d, beat (beat (beat (beat (p, (a, b), (c, d))))) = (p, (a, b), (c, d))) ∧
    (∀ a b, (beat (beat (0, (a, b), (false, false)))).2.2 = (a, b)) := by
  decide

/-- Told sideways, from spot to spot, a wave that comes round at two spots beside one another comes round at all, however
    it feels itself (f) and whatever the spot is (x): so a ring of N beats has room for it. -/
theorem sideways_keeps_the_round (N : Int) (f : Nat → Int → Int) (u : Nat → Int → Int)
    (law : ∀ x t, u (x + 2) t = u (x + 1) (t + 1) + u (x + 1) (t - 1) - u x t - f x (u (x + 1) t))
    (h0 : ∀ t, u 0 (t + N) = u 0 t) (h1 : ∀ t, u 1 (t + N) = u 1 t) :
    ∀ x t, u x (t + N) = u x t ∧ u (x + 1) (t + N) = u (x + 1) t := by
  intro x
  induction x with
  | zero => intro t; exact ⟨h0 t, h1 t⟩
  | succ x ih =>
    intro t
    refine ⟨(ih t).2, ?_⟩
    have a := (ih (t + 1)).2
    have b := (ih (t - 1)).2
    have e : t + N + 1 = t + 1 + N := by omega
    have g : t + N - 1 = t - 1 + N := by omega
    show u (x + 2) (t + N) = u (x + 2) t
    rw [law x (t + N), law x t, e, g, a, b, (ih t).1, (ih t).2]

/-- In/out at a spot: way² less watch² is the place's own number s.  Where s is below nought nobody stands. -/
theorem nobody_stands_inside (way watch s : Int) (split : way * way - watch * watch = s) (inside : s < 0) :
    watch ≠ 0 := by
  intro h; subst h
  have := @Int.natAbs_mul_self way
  omega

end CheckTime992
