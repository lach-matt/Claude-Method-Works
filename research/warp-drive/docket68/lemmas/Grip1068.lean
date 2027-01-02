/- Item 1068, G: what is finite in "how n's plane takes hold". Lean core only.
   Whole numbers stand for amounts in one common small unit. -/
namespace Grip1068

/-- The law of the hold. w: pace where the hole stands still again, x: pace at n's plane, f: pull over the weight on the
slope, g: whole energy over weight as it goes by. Energy kept says w(f-1) = x(f-g). There is such a place just if f > g. -/
theorem stops_just_if (w x f g : Int) (hx : 0 < x) (hf : 1 < f) (h : w * (f - 1) = x * (f - g)) : 0 < w ↔ g < f := by
  constructor
  · intro hw
    have h1 : 0 < x * (f - g) := h ▸ Int.mul_pos hw (by omega)
    have := Int.pos_of_mul_pos_right h1 (by omega)
    omega
  · intro hg
    have h1 : 0 < w * (f - 1) := h.symm ▸ Int.mul_pos hx (by omega)
    exact Int.pos_of_mul_pos_left h1 (by omega)

/-- It doesn't run off deeper than that, and it is never above n's plane there: w ≤ x. -/
theorem below_the_plane (w x f g : Int) (hx : 0 < x) (hf : 1 < f) (hg : 1 ≤ g) (h : w * (f - 1) = x * (f - g)) : w ≤ x := by
  have h2 : x * (f - g) ≤ x * (f - 1) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  exact Int.le_of_mul_le_mul_right (h ▸ h2) (by omega)

/-- What the hole swallows at n (m) never makes the least pull smaller: it is the whole energy that goes by. -/
theorem swallowing_never_helps (g m f : Nat) (h : g + m < f) : g < f := by omega

/-- Two amounts a and b: (a+b)² ≥ 4ab. So a tie of any width weighs, and pulls, at least lines × one line's pull. -/
theorem any_width (a b : Int) : 4 * (a * b) ≤ (a + b) * (a + b) := by
  have h : 0 ≤ (a - b) * (a - b) := by
    rcases Int.le_total 0 (a - b) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  grind

/-- On our slope: n's push a/b of ours takes (1+2a/b)/√(a/b) times the lines; its square is 8 at the least. -/
theorem slope_price (a b : Int) : 8 * (a * b) ≤ (b + 2 * a) * (b + 2 * a) := by
  have := any_width (2 * a) b
  grind

/-- Lines through a closed skin round the spot at n: what goes in (+1) and out (-1). -/
def net (l : List Int) : Int := l.foldr (· + ·) 0

/-- A skin that was there before counts nought, and lines that only run through add nought: the net count is what was swallowed there. -/
theorem net_is_what_it_swallows (before through swallowed : List Int) (h0 : net before = 0) (h1 : net through = 0) :
    net (before ++ (through ++ swallowed)) = net swallowed := by
  have ap : ∀ a b : List Int, net (a ++ b) = net a + net b := by
    intro a b
    induction a with
    | nil => simp [net]
    | cons c t ih => simp only [net, List.cons_append, List.foldr_cons] at *; omega
  rw [ap, ap, h0, h1]; omega

/-- Who holds the hole at a step. -/
inductive Who | nobody | ours | theirs deriving DecidableEq

/-- One timetable says LOADED's span, LETSGO and GRIP together. T: the README is in. -/
def holds (w : Nat → Who) (T : Nat) : Prop := ∀ t, w t = if t < T then Who.ours else Who.theirs

theorem one_sentence (w : Nat → Who) (T : Nat) :
    holds w T ↔ (∀ t, t < T → w t = Who.ours) ∧ (∀ t, T ≤ t → w t = Who.theirs) := by
  constructor
  · intro h; exact ⟨fun t ht => by simp [h t, ht], fun t ht => by simp [h t, Nat.not_lt.mpr ht]⟩
  · intro ⟨a, b⟩ t
    by_cases ht : t < T
    · simp [ht, a t ht]
    · simp [ht, b t (Nat.le_of_not_lt ht)]

/-- With the way between the two planes told: ours till T, nobody till they meet at S, n's from then on. It gives what
PAIRS takes as given in its second half: nothing leaves here after T, and from S on all that leaves is at n. -/
def holdsWithMeeting (w : Nat → Who) (T S : Nat) : Prop :=
  ∀ t, w t = if t < T then Who.ours else if t < S then Who.nobody else Who.theirs

theorem gives_lands (w : Nat → Who) (T S : Nat) (h : holdsWithMeeting w T S) :
    (∀ t, T ≤ t → w t ≠ Who.ours) ∧ (∀ t, T ≤ t → S ≤ t → w t = Who.theirs) := by
  constructor
  · intro t ht
    by_cases hs : t < S <;> simp [h t, Nat.not_lt.mpr ht, hs]
  · intro t ht hs; simp [h t, Nat.not_lt.mpr ht, Nat.not_lt.mpr hs]

/-- The meeting has to be said: a hole that our side lets go and that never meets n's plane keeps GRIP to the letter. -/
theorem the_meeting_has_to_be_said : ∃ w : Nat → Who, (∀ t, 2 ≤ t → w t ≠ Who.ours) ∧
    (∀ s t, w s = Who.theirs → s ≤ t → w t = Who.theirs) ∧ ∀ t, w t ≠ Who.theirs :=
  ⟨fun _ => Who.nobody, fun _ _ => by simp, fun _ _ h => by simp at h, fun _ => by simp⟩

/-- Our side letting go alone doesn't: two halves. -/
theorem letting_go_isnt_enough : ∃ w : Nat → Who, (∀ t, 2 ≤ t → w t ≠ Who.ours) ∧ ¬ ∀ t, 2 ≤ t → w t = Who.theirs :=
  ⟨fun _ => Who.nobody, fun _ _ => by simp, fun h => by simpa using h 2 (Nat.le_refl 2)⟩

end Grip1068
