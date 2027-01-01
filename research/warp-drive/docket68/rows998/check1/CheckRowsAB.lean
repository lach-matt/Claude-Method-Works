/- CheckRowsAB: second reading of parts A and B (items 998, 1003, 1004).  Lean 4, core only, no sorry, no axiom.
   What breaks a sentence is a small world; what mends it is a theorem with its premises as hypotheses. -/
namespace CheckRowsAB

/-! ## Z3bs, Z3b: what a bundle of rays meets -/

/-- Raychaudhuri's sum with the twist left in: met = in − out − squares + twist.  A bundle that turns about itself goes in
closing, comes out opening and has met nought: the old sentence leaves this case out. -/
theorem twist_breaks : ∃ met in_ out squares twist : Int, met = in_ - out - squares + twist ∧ 0 ≤ squares ∧ 0 ≤ twist ∧
    in_ < 0 ∧ 0 < out ∧ met = 0 := ⟨0, -1, 1, 0, 2, by decide⟩

/-- No twist, and a spread that stays finite all along (the rays never meet): then what was met is under nought, and if
nought or more was met outside the quantum part, all the lack lies in it. -/
theorem lack_lies_inside (met outer inner in_ out squares twist : Int) (sum : met = in_ - out - squares + twist)
    (sq : 0 ≤ squares) (no_twist : twist = 0) (closing : in_ < 0) (opening : 0 < out) (parts : met = outer + inner)
    (outside : 0 ≤ outer) : met < 0 ∧ inner < 0 := by omega

/-- Z3b.  A plane's push gives a ray that crosses it push · v²; with a push under nought that is under nought. -/
theorem crossing_needs_push : ∃ push v : Int, v ≠ 0 ∧ push * (v * v) < 0 := ⟨-1, 1, by decide⟩

/-! ## Z3a, Z3c: a plain field is never under −1, trade or no trade (so DARK is in MATTER) -/

theorem sq (x : Rat) : 0 ≤ x * x := by
  rcases @Rat.le_total 0 x with a | a
  · exact Rat.mul_nonneg a a
  · have := Rat.mul_nonneg (show 0 ≤ -x by grind) (show 0 ≤ -x by grind); grind

theorem dark_in_matter (pace hill weight push : Rat) (w : weight = pace * pace / 2 + hill)
    (p : push = pace * pace / 2 - hill) : -weight ≤ push := by have := sq pace; grind

/-! ## I3s, I3: a mere copy counts half -/

/-- R: a twin of the list; n, o: two sides that each hold a copy of it.  Each side by itself knows all of it (what it has
in common with R is all of R), and what both have comes to twice that: one README only if a copy is counted half. -/
theorem copies_count_half (N : Int) (sR sn so sRn sRo : Int) (hR : sR = N) (hn : sn = N) (ho : so = N)
    (whole₁ : sRn = so) (whole₂ : sRo = sn) : sR + sn - sRn = N ∧ sR + so - sRo = N := by omega

/-! ## E1xs, E1x: one total on one wave -/

/-- One total, told by one clock: what comes out at n weighed there before or is missing here or in the bulk. -/
theorem one_total (n n' us us' bulk bulk' : Int) (kept : n + us + bulk = n' + us' + bulk') :
    n' - n = (us - us') + (bulk - bulk') := by omega

/-- And then neither sky need keep a total of its own: TWO doesn't follow on one wave. -/
theorem two_isnt_forced : ∃ n us n' us' : Int, n + us = n' + us' ∧ n ≠ n' ∧ us ≠ us' := ⟨0, 1, 1, 0, by decide⟩

/-- All of the README is out if what is left tells nothing of it: END as it has to read beside lines without ends. -/
theorem all_out {S H O : Type} (last : S → H × O) (NOLOSS : ∀ s t, last s = last t → s = t)
    (END : ∀ s t, (last s).1 = (last t).1) : ∀ s t, (last s).2 = (last t).2 → s = t :=
  fun s t h => NOLOSS s t (Prod.ext (END s t) h)

/-- «Something with lines is left» alone isn't enough: it can keep the README. -/
theorem left_with_lines_can_keep : ∃ last : Bool → (Nat × Bool) × Unit,
    (∀ s t, last s = last t → s = t) ∧ (∀ s, (last s).1.1 = 7) ∧ (last true).2 = (last false).2 :=
  ⟨fun b => ((7, b), ()), by decide, by decide, rfl⟩

/-! ## END and LOADED; EDGE, ROOM and NOLOSS -/

/-- END read strictly (nothing at all is left) can't stand beside lines that are kept and have no ends. -/
theorem end_strict_fights_lines (q left : Nat) (LOADED : 0 < q) (no_ends : left = q) : ¬ left = 0 := by omega

/-- An edge that looks empty adds to what the hole shares with each pair born; the room stops it.  So EDGE for every age
can't stand in one theorem with ROOM and NOLOSS once more pairs are born than there is room for. -/
theorem edge_for_ever_fights_room (N : Nat) (shared : Nat → Nat) (EDGE : ∀ t, shared t + 1 ≤ shared (t + 1))
    (ROOM : ∀ t, shared t ≤ N) : False := by
  have h : ∀ t, t ≤ shared t := by
    intro t
    induction t with
    | zero => exact Nat.zero_le _
    | succ t ih => have := EDGE t; omega
  have a := h (N + 1)
  have b := ROOM (N + 1)
  omega

/-! ## TURN beside RL -/

/-- «What falls in comes out by a white face» against «at most `few` of N get out while it is white»: both can't be. -/
theorem turn_fights_way_out (N few out : Nat) (TURN_as_printed : out = N) (RL : out ≤ few) (body : few < N) : False := by
  omega

/-! ## E3: the copy's stock -/

/-- Made of n's own nucleons a copy takes `most` at the most; without that clause it may take all its rest energy. -/
theorem copy_without_stock (most rest_energy : Nat) (h : most < rest_energy) : ∃ stock taken copy : Nat,
    copy = stock + taken ∧ copy = rest_energy ∧ most < taken := ⟨0, rest_energy, rest_energy, by omega, rfl, h⟩

theorem books (rest rest' stock gift copy over taken : Int) (made : copy = stock + taken) (beside : over = gift - taken)
    (kept : rest + stock + gift = rest' + copy + over) : rest' = rest := by omega

/-! ## G1: «a roomier hole weighs more» -/

structure Hole where
  room : Nat
  weight : Nat

/-- more than the lightest one, yes -/
theorem over_the_least (least : Nat → Nat) (N : Nat) (grows : ∀ a b, a < b → least a < least b) (h : Hole)
    (LAW : least h.room ≤ h.weight) (roomier : N < h.room) : least N < h.weight :=
  Nat.lt_of_lt_of_le (grows _ _ roomier) LAW

/-- more than any hole with less room, no: one that spins or has lines on it can weigh more -/
theorem not_over_all : ∃ a b : Hole, a.room < b.room ∧ b.weight < a.weight ∧ a.room ≤ a.weight ∧ b.room ≤ b.weight :=
  ⟨⟨1, 5⟩, ⟨2, 2⟩, by decide⟩

/-! ## B6: k's ratio -/

/-- Between alike, even sides own gravity is the bulk's times k: then k_n : k = (G_n : G) : (G5_n : G5). -/
theorem k_ratio (G Gn G5 G5n k kn : Nat) (own : G = G5 * k) (own_n : Gn = G5n * kn) :
    kn * (G * G5n) = k * (Gn * G5) := by subst own own_n; grind

end CheckRowsAB
