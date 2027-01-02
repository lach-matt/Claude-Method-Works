/- Item 1067, C. Core Lean only, no axiom of ours. What each theorem says stands in the line above it. -/

/-- Nothing that flies off free stops a hole that keeps its weight. M: its weight at rest; a: its motion, as weight
(energy M + a); b: weight it gains; what flies off has energy a - b and has to carry all the push p, p*p = 2Ma + a*a.
Free things never carry more push than energy. So there is no such case. -/
theorem nothing_thrown_off_stops_it (M a b p : Nat) (hM : 0 < M) (ha : 0 < a)
    (push : p * p = 2 * (M * a) + a * a) (free : p ≤ a - b) : False := by
  have h1 : p ≤ a := Nat.le_trans free (Nat.sub_le a b)
  have h2 : p * p ≤ a * a := Nat.mul_le_mul h1 h1
  have h3 : 0 < M * a := Nat.mul_pos hM ha
  omega

/-- With a thing of weight m that lies there beforehand: m makes up at least what the push outruns the motion by. -/
theorem something_has_to_be_there (a b m p : Nat) (_hb : b ≤ a + m) (free : p ≤ a + m - b) : p ≤ m + a := by omega

/-- A plane with a push of its own is never the lowest place: across it the slope of the clocks' pace steps down. -/
theorem a_plane_with_push_isnt_lowest (before d : Int) (push : 0 < d) : ¬ (before ≤ 0 ∧ 0 ≤ before - d) := by omega

/-- With no push of its own it can be. -/
theorem without_push_it_can_be : ∃ before d : Int, d = 0 ∧ before ≤ 0 ∧ 0 ≤ before - d := ⟨0, 0, rfl, by omega, by omega⟩

/-- A pull T alike at every length against a weight k(s) that never falls inward: once it is drawn in, it is drawn in
from there on; so a place of balance with a stronger draw behind it isn't steady. -/
theorem no_steady_place (k : Nat → Int) (T : Int) (rises : ∀ s t, s ≤ t → k s ≤ k t) (s t : Nat) (h : s ≤ t)
    (drawn : T < k s) : T < k t := Int.lt_of_lt_of_le drawn (rises s t h)

/-- One sentence holds both halves of LANDS: all that leaves, leaves on n's plane, just if none leaves here and none in
the bulk. -/
theorem lands_in_one (here bulk n all : Nat) (sum : here + bulk + n = all) : n = all ↔ here = 0 ∧ bulk = 0 := by omega

/-- Letting go alone isn't enough, staying alone isn't either. -/
theorem neither_half_is_enough : (∃ here bulk n all : Nat, here + bulk + n = all ∧ here = 0 ∧ n ≠ all) ∧
    (∃ here bulk n all : Nat, here + bulk + n = all ∧ bulk = 0 ∧ n ≠ all) :=
  ⟨⟨0, 1, 0, 1, rfl, rfl, by decide⟩, ⟨1, 0, 0, 1, rfl, rfl, by decide⟩⟩

/-- A rope made of lines that also lead charge to us keeps our side open: lets go and stays tied can't both be. -/
theorem our_own_rope_keeps_us_open (Tied LeadsHere LetsGo : Prop) (lines : Tied → LeadsHere) (go : LetsGo → ¬ LeadsHere) :
    ¬ (Tied ∧ LetsGo) := fun h => go h.2 (lines h.1)

/-- What the trip needs of this claim follows from two smaller ones: our side lets go on n's side, and something waits
on n's plane that takes the hole in and is held there. Known law joins them (`merge`). -/
theorem waits_gives_lands (LetsGo Waits Held Lands : Prop) (merge : LetsGo → Waits → Held → Lands)
    (a : LetsGo) (b : Waits) (c : Held) : Lands := merge a b c
