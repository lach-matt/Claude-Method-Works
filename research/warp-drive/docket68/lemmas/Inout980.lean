/-! Item 980: what if in and out were time. Orders, counts and signs. Core Lean, nothing imported. -/
namespace Inout980

/-! ## Moments: "no moment is the last" and "the watch never stops" are two things -/

/-- The moments k/(k+1): each has a later one, and none comes up to 1. So "no moment is the last" holds in a time that
    ends: it is weaker than "the watch never stops". -/
theorem no_last_and_yet_an_end (k : Nat) : k * (k + 2) < (k + 1) * (k + 1) ∧ k < k + 1 := by
  refine ⟨?_, Nat.lt_succ_self k⟩
  rw [Nat.mul_add, Nat.add_mul, Nat.mul_add]; omega

/-- In whole beats the two are one: if each beat that comes has a later one, there is no top. -/
theorem whole_beats_no_top (P : Nat → Prop) (first : P 0) (later : ∀ n, P n → ∃ m, n < m ∧ P m) :
    ∀ top, ∃ m, top ≤ m ∧ P m := by
  intro top
  induction top with
  | zero => exact ⟨0, Nat.le_refl 0, first⟩
  | succ t ih =>
    obtain ⟨m, hm, pm⟩ := ih
    obtain ⟨k, hk, pk⟩ := later m pm
    exact ⟨k, by omega, pk⟩

theorem never_stops_has_no_last (P : Nat → Prop) (noTop : ∀ top, ∃ m, top ≤ m ∧ P m) (n : Nat) : ∃ m, n < m ∧ P m := by
  obtain ⟨m, hm, pm⟩ := noTop (n + 1); exact ⟨m, by omega, pm⟩

/-! ## In/out is time: no idle beat -/

/-- If no beat is idle, a watch that never stops must step out after as many beats as there is size at the most. -/
theorem no_idle_beat_turns : ∀ (s : Nat) (size : Nat → Nat), size 0 ≤ s → (∀ k, size (k + 1) ≠ size k) →
    ∃ k, k ≤ s ∧ size k < size (k + 1) := by
  intro s
  induction s with
  | zero => intro size h busy; exact ⟨0, Nat.le_refl 0, by have := busy 0; omega⟩
  | succ s ih =>
    intro size h busy
    by_cases up : size 0 < size 1
    · exact ⟨0, by omega, up⟩
    · have b0 : size 1 ≠ size 0 := busy 0
      obtain ⟨k, hk, out⟩ := ih (fun j => size (j + 1)) (by show size 1 ≤ s; omega) (fun j => busy (j + 1))
      exact ⟨k + 1, by omega, out⟩

/-- With idle beats allowed a room at the end is lawful: the watch runs on and nothing ever steps out. -/
theorem room_never_turns (s : Nat) : ∀ k, ¬ ((fun j : Nat => s - j) k < (fun j : Nat => s - j) (k + 1)) := by
  intro k; show ¬ (s - k < s - (k + 1)); omega

/-- "Endless inward" taken for time: if each later moment is further in, no later moment is further out. -/
theorem endless_inward_never_out (size : Nat → Int) (inward : ∀ k, size (k + 1) < size k) (a d : Nat) :
    size (a + d + 1) < size a := by
  induction d with
  | zero => exact inward a
  | succ d ih => exact Int.lt_trans (inward (a + d + 1)) ih

/-! ## The law alike backward: an end and a beginning are mirror images -/

theorem no_first_iff_no_last {S : Type} (next : S → S → Prop) (back : S → S) (twice : ∀ x, back (back x) = x)
    (alike : ∀ x y, next x y ↔ next (back y) (back x)) :
    (∀ y, ∃ x, next x y) ↔ (∀ x, ∃ y, next x y) := by
  constructor
  · intro h x
    obtain ⟨z, hz⟩ := h (back x)
    exact ⟨back z, by have := (alike z (back x)).mp hz; rwa [twice] at this⟩
  · intro h y
    obtain ⟨z, hz⟩ := h (back y)
    exact ⟨back z, by have := (alike (back y) z).mp hz; rwa [twice] at this⟩

/-! ## A finite count of states -/

theorem pigeon : ∀ (n : Nat) (g : Nat → Nat), (∀ i, i < n + 1 → g i < n) → ∃ i j, i < j ∧ j < n + 1 ∧ g i = g j := by
  intro n
  induction n with
  | zero => intro g h; exact absurd (h 0 (by omega)) (by omega)
  | succ n ih =>
    intro g h
    by_cases hit : ∃ i, i < n + 1 ∧ g i = g (n + 1)
    · obtain ⟨i, hi, e⟩ := hit; exact ⟨i, n + 1, hi, by omega, e⟩
    · have miss : ∀ i, i < n + 1 → g i ≠ g (n + 1) := fun i hi e => hit ⟨i, hi, e⟩
      obtain ⟨i, j, hij, hj, e⟩ := ih (fun i => if g i = n then g (n + 1) else g i) (by
        intro i hi
        have a := h i (by omega); have b := h (n + 1) (by omega); have c := miss i hi
        show (if g i = n then g (n + 1) else g i) < n
        split <;> omega)
      have mi := miss i (by omega); have mj := miss j hj
      refine ⟨i, j, hij, by omega, ?_⟩
      have e' : (if g i = n then g (n + 1) else g i) = (if g j = n then g (n + 1) else g j) := e
      split at e' <;> split at e' <;> omega

/-- Every state has a before, and there are finitely many: then every state has an after. -/
theorem no_first_gives_no_last (n : Nat) (next : Nat → Option Nat)
    (before : ∀ y, y < n → ∃ x, x < n ∧ next x = some y) : ∀ x, x < n → ∃ y, next x = some y := by
  intro x hx
  cases hn : next x with
  | some y => exact ⟨y, rfl⟩
  | none =>
    exfalso
    let b : Nat → Nat := fun y => if h : y < n then Classical.choose (before y h) else x
    have hb : ∀ y, y < n → b y < n ∧ next (b y) = some y := by
      intro y h; show (dite _ _ _) < n ∧ next (dite _ _ _) = some y
      rw [dif_pos h]; exact Classical.choose_spec (before y h)
    have hbn : b n = x := by show dite _ _ _ = x; rw [dif_neg (Nat.lt_irrefl n)]
    obtain ⟨i, j, hij, hj, e⟩ := pigeon n b (by
      intro i hi
      by_cases h : i < n
      · exact (hb i h).1
      · have : i = n := by omega
        rw [this, hbn]; exact hx)
    have hi := (hb i (by omega)).2
    by_cases h : j < n
    · have h2 := (hb j h).2; rw [← e, hi] at h2; injection h2 with h3; omega
    · have : j = n := by omega
      rw [this, hbn] at e; rw [e, hn] at hi; exact absurd hi (by simp)

/-- ... and no two states run into one: nothing is lost. -/
theorem no_first_loses_nothing (n : Nat) (next : Nat → Option Nat)
    (before : ∀ y, y < n → ∃ x, x < n ∧ next x = some y) (x z y : Nat) (hx : x < n) (hz : z < n) (hy : y < n)
    (ex : next x = some y) (ez : next z = some y) : x = z := by
  by_cases same : x = z
  · exact same
  · exfalso
    let b : Nat → Nat := fun w => if h : w < n then (if w = y then x else Classical.choose (before w h)) else z
    have hb : ∀ w, w < n → b w < n ∧ next (b w) = some w := by
      intro w h; show (dite _ _ _) < n ∧ next (dite _ _ _) = some w
      rw [dif_pos h]
      by_cases hwy : w = y
      · rw [if_pos hwy, hwy]; exact ⟨hx, ex⟩
      · rw [if_neg hwy]; exact Classical.choose_spec (before w h)
    have hbn : b n = z := by show dite _ _ _ = z; rw [dif_neg (Nat.lt_irrefl n)]
    have hby : b y = x := by show dite _ _ _ = x; rw [dif_pos hy, if_pos rfl]
    obtain ⟨i, j, hij, hj, e⟩ := pigeon n b (by
      intro i hi
      by_cases h : i < n
      · exact (hb i h).1
      · have : i = n := by omega
        rw [this, hbn]; exact hz)
    have hi := (hb i (by omega)).2
    by_cases h : j < n
    · have h2 := (hb j h).2; rw [← e, hi] at h2; injection h2 with h3; omega
    · have : j = n := by omega
      rw [this, hbn] at e
      rw [e, ez] at hi; injection hi with h3
      rw [← h3, hby] at e; exact same e

/-- Nothing lost and always a next: then every state has a before. -/
theorem no_last_gives_no_first (n : Nat) (step : Nat → Nat) (stays : ∀ x, x < n → step x < n)
    (keeps : ∀ x z, x < n → z < n → step x = step z → x = z) : ∀ y, y < n → ∃ x, x < n ∧ step x = y := by
  intro y hy
  by_cases h : ∃ x, x < n ∧ step x = y
  · exact h
  · exfalso
    obtain ⟨i, j, hij, hj, e⟩ := pigeon n (fun i => if i < n then step i else y) (by
      intro i hi; show (if i < n then step i else y) < n
      split
      · exact stays i (by assumption)
      · exact hy)
    have e' : (if i < n then step i else y) = (if j < n then step j else y) := e
    rw [if_pos (by omega : i < n)] at e'
    by_cases hjn : j < n
    · rw [if_pos hjn] at e'; have := keeps i j (by omega) hjn e'; omega
    · rw [if_neg hjn] at e'; exact h ⟨i, by omega, e'⟩

def steps (step : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | k + 1, x => step (steps step k x)

/-- A finite room that is shut and never stops comes round. -/
theorem shut_and_never_stops_comes_round (n : Nat) (step : Nat → Nat) (stays : ∀ x, x < n → step x < n)
    (keeps : ∀ x z, x < n → z < n → step x = step z → x = z) (x : Nat) (hx : x < n)
        : ∃ k, 0 < k ∧ steps step k x = x := by
  have inside : ∀ k, steps step k x < n := by
    intro k; induction k with
    | zero => exact hx
    | succ k ih => exact stays _ ih
  have back : ∀ i d, steps step i x = steps step (i + d) x → steps step d x = x := by
    intro i; induction i with
    | zero => intro d h; rw [Nat.zero_add] at h; exact h.symm
    | succ i ih =>
      intro d h
      have e : i + 1 + d = (i + d) + 1 := by omega
      rw [e] at h
      exact ih d (keeps _ _ (inside i) (inside (i + d)) h)
  obtain ⟨i, j, hij, _, e⟩ := pigeon n (fun k => steps step k x) (fun i _ => inside i)
  refine ⟨j - i, by omega, back i (j - i) ?_⟩
  have : i + (j - i) = j := by omega
  rw [this]; exact e

/-! ## What flips at the turn -/

/-- A size that is the same before and after: each rate comes back with its sign turned ... -/
theorem rates_flip (size : Int → Int) (even : ∀ t, size (-t) = size t) (t : Int) :
    size (t + 1) - size t = -(size (-t) - size (-t - 1)) := by
  have h : -t - 1 = -(t + 1) := by omega
  rw [h, even t, even (t + 1)]; omega

/-- ... and each rate of a rate as it was: pull stays pull. -/
theorem pulls_stay (size : Int → Int) (even : ∀ t, size (-t) = size t) (t : Int) :
    size (t + 1) - 2 * size t + size (t - 1) = size (-t + 1) - 2 * size (-t) + size (-t - 1) := by
  have h : -t - 1 = -(t + 1) := by omega
  have g : -t + 1 = -(t - 1) := by omega
  rw [h, g, even t, even (t + 1), even (t - 1)]; omega

/-- The weight is the square of the pace at the middle: if it is kept, only the sign is free. -/
theorem only_the_sign_is_free (p q : Int) (weight : p * p = q * q) : q = p ∨ q = -p := by
  have h : (q - p) * (q + p) = 0 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm p q]; omega
  rcases Int.mul_eq_zero.mp h with a | a
  · left; omega
  · right; omega

/-! ## Which way is time: must and may -/

/-- The bend of a shape whose size grows by h a step along w is −ε h²: outward if the step is time (ε = −1), inward if it
    is a way (ε = 1). -/
theorem one_sign_turned (h : Int) : -(-1 : Int) * (h * h) = -(-(1 : Int) * (h * h)) := by omega

/-- Something that only grows along every forward step has no loop: where loops are, no such measure is left. -/
theorem a_must_has_no_loop (when_ : Nat → Int) (grows : ∀ k, when_ k < when_ (k + 1)) (k : Nat) : when_ 0 < when_
    (k + 1) := by
  induction k with
  | zero => exact grows 0
  | succ k ih => exact Int.lt_trans ih (grows (k + 1))

/-- With two times a square of four steps, each within time, comes back to where it began. -/
theorem two_times_loop : ((1 : Int) + 0 + -1 + 0 = 0 ∧ (0 : Int) + 1 + 0 + -1 = 0) ∧
    (∀ s ∈ [((1 : Int), (0 : Int)), (0, 1), (-1, 0), (0, -1)], -(s.1 * s.1) - s.2 * s.2 < 0) := by decide

/-- 611: three ways, time, the depth, three more. The depth is the one that changes camp. -/
theorem two_counts (ways time depth more : Nat) (a : ways = 3) (b : time = 1) (c : depth = 1) (d : more = 3) :
    (ways + time + depth = 5 ∧ more = 3) ∧ (ways + time = 4 ∧ depth + more = 4) ∧
    (ways + time + depth) + more = (ways + time) + (depth + more) := by omega

end Inout980
