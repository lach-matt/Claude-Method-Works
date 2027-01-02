/- Second reader of CATCH-1067, LONGHOLE-1067, GRIP-1068: what is finite in "what holds the hole on n's plane".
   Core Lean only. Whole numbers stand for amounts in one common small unit. -/
namespace CheckHolds1067

/-- Who has the hole at a step: nobody, our plane, n's plane. -/
inductive Who | nobody | ours | theirs deriving DecidableEq

/-- Our side lets go at T: ours before, not ours after. -/
def letsGo (w : Nat → Who) (T : Nat) : Prop := (∀ t, t < T → w t = .ours) ∧ ∀ t, T ≤ t → w t ≠ .ours
/-- GRIP as worded: from the moment they meet on, n's. -/
def grip (w : Nat → Who) : Prop := ∀ s t, w s = .theirs → s ≤ t → w t = .theirs
/-- They meet at S. -/
def meets (w : Nat → Who) (S : Nat) : Prop := w S = .theirs

/-- With the meeting said, the two give what the trip needs: from S on it is n's, for good. -/
theorem with_a_meeting (w : Nat → Who) (S : Nat) (g : grip w) (m : meets w S) : ∀ t, S ≤ t → w t = .theirs :=
  fun t h => g S t m h

/-- Without it they don't: a hole that is let go and never meets n's plane keeps both to the letter. -/
theorem the_meeting_has_to_be_said : ∃ w, letsGo w 2 ∧ grip w ∧ ∀ t, w t ≠ .theirs :=
  ⟨fun t => if t < 2 then .ours else .nobody,
   ⟨fun t h => by simp [h], fun t h => by simp [Nat.not_lt.mpr h]⟩,
   fun s t h => by by_cases hs : s < 2 <;> simp [hs] at h,
   fun t => by by_cases ht : t < 2 <;> simp [ht]⟩

/-- Ways in which n's universe could hold it. -/
inductive Way | linesThatEnd | thread | other deriving DecidableEq
/-- "They stay together" doesn't say how: it is asked by each way, and gives none by name. So to take one way as given
    is to take more as given, not less. -/
theorem one_way_is_more : (∀ way : Option Way, way = some .linesThatEnd → way ≠ none) ∧
    ∃ way : Option Way, way ≠ none ∧ way ≠ some .linesThatEnd :=
  ⟨fun _ h => by simp [h], ⟨some .thread, by simp, by decide⟩⟩

/-- The catch with n's plane counted in: energy in E, push P, thing and plane weigh m before, the hole keeps its weight
    M. What is left over has energy E + m - M and can't carry more push than that. So m makes up P + M - E at least. -/
theorem catch_counts_the_plane (E P M m thing plane : Int) (h : m = thing + plane) (free : P ≤ E + m - M) :
    P + M - E ≤ thing + plane := by omega

/-- So the plane may do it alone: no other thing is asked. -/
theorem plane_alone_may_do (E P M plane : Int) (h : P + M - E ≤ plane) : P ≤ E + (0 + plane) - M := by omega

/-- One law for the three pages: hold beats energy in passing. Less motion never asks a harder hold: what is enough for
    a fall (C) is enough for a piece that begins at n's plane (L). -/
theorem enough_for_a_fall_is_enough_beside (pull fall beside : Nat) (h1 : beside ≤ fall) (h2 : fall < pull) : beside < pull := by
  omega

/-- A hole that gives off its ends in step keeps its hold: lines L for weight W with L ≥ a W; both go down by the same
    share p/q. -/
theorem shed_in_step (L W a p : Nat) (h : a * W ≤ L) : a * (p * W) ≤ p * L := by
  have := Nat.mul_le_mul_left p h
  calc a * (p * W) = p * (a * W) := by rw [Nat.mul_left_comm]
    _ ≤ p * L := this

/-- «All is out at n» fails by just what goes beside, and pairs can make that up; it is never nought if any goes. -/
theorem short_by_what_goes_beside (all n beside : Nat) (h : n + beside = all) (b : 0 < beside) : n < all := by omega

end CheckHolds1067
