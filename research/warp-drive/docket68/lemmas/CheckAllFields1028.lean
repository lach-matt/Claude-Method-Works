/- Second reader of item 1028: what has to be added to, or taken from, the page's exact part.  Lean core only.
   check_allfields.py --lean checks this file alone, and that the false copies are refused. -/
namespace CheckAllFields1028

def S : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => S n f + f n

theorem S_mul (k : Int) (n : Nat) (f : Nat → Int) : S n (fun i => k * f i) = k * S n f := by
  induction n with
  | zero => simp [S]
  | succ n ih => simp only [S, Int.mul_add, ih]
theorem S_le (n : Nat) (f g : Nat → Int) (h : ∀ i, f i ≤ g i) : S n f ≤ S n g := by
  induction n with
  | zero => simp [S]
  | succ n ih => simp only [S]; exact Int.add_le_add ih (h n)

/-- No finite list keeps four thirds for all its waves.  g i is a strength squared, m i a weight squared, M the largest:
    what the heaviest makes with itself has three times its sum under four times M. -/
theorem heaviest_breaks (n : Nat) (g m : Nat → Int) (M : Int) (hg : ∀ i, 0 ≤ g i) (hm : ∀ i, m i ≤ M) (hM : 0 < M)
    (some : 0 < S n g) : 3 * S n (fun i => g i * m i) < 4 * (M * S n g) := by
  have h : S n (fun i => g i * m i) ≤ S n (fun i => M * g i) :=
    S_le n _ _ (fun i => by rw [Int.mul_comm M]; exact Int.mul_le_mul_of_nonneg_left (hm i) (hg i))
  rw [S_mul] at h
  have : 0 < M * S n g := Int.mul_pos hM some
  omega

/-- A chain of places in plain four: link by link, three times what is made falls short of four times one's own by the step
    squared.  So a chain never reaches four thirds. -/
theorem chain_falls_short (f g : Int) : 3 * ((f + g) * (f + g)) + (f - g) * (f - g) = 4 * (f * f + f * g + g * g) := by grind

/-- Each kind counts a place by its own measure, unlike light's (r for the one, q for the other); if each fills its own sum
    to the same whole, the even wave is read alike by both. -/
theorem even_wave_own_measures (N K : Nat) (e8 whole : Int) (r u q v : Nat → Int)
    (one : S N (fun i => r i * (u i * u i)) = whole) (two : S K (fun i => q i * (v i * v i)) = whole) :
    S N (fun i => e8 * (r i * (u i * u i))) = S K (fun i => e8 * (q i * (v i * v i))) := by
  rw [S_mul, S_mul, one, two]

/-- A wave that makes the law's tie differ from place to place is read unlike: two places, two kinds, one on each. -/
theorem uneven_wave_two_strengths (a b e8 : Int) (h : a ≠ b) (he : e8 ≠ 0) : e8 * a ≠ e8 * b := by
  intro k; exact h (Int.eq_of_mul_eq_mul_left he k)

/-- Gravity's own forces.  A spot is carried round in (turnings) - (those that hold it still) ways.  Of colour's eight at
    most four hold it, of light's one none (else it would do nothing anywhere): five ways for the two alone. -/
theorem colour_and_light_take_five (ways hold col circ : Nat) (orbit : 8 + 1 ≤ ways + hold) (parts : hold ≤ col + circ)
    (hc : col ≤ 4) (hl : circ = 0) : 5 ≤ ways := by omega
/-- All twelve: beside colour's four at most one more holds still.  Seven, whether the ways close or not. -/
theorem twelve_take_seven (ways hold col rest : Nat) (orbit : 12 ≤ ways + hold) (parts : hold ≤ col + rest)
    (hc : col ≤ 4) (hr : rest ≤ 1) : 7 ≤ ways := by omega

/-- The known W: with light and the Z it keeps the first rule by itself, in plain four; c2 and s2 are the shares, parts of
    a whole w. -/
theorem known_w_crosses (g2 c2 s2 w : Int) (h : c2 + s2 = w) : g2 * w = g2 * c2 + g2 * s2 := by rw [← h]; grind

end CheckAllFields1028
