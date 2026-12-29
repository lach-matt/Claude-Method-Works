/-
  Second reader of SKY-984 and OPENING-985 (items 984, 985, 986).  Lean 4 core, no library, whole numbers.
  Light goes one length a tick.  Nothing here says how a README is read, found or put together.
-/

/-- An edge that closes at light's pace: R falls by one a tick.  What is outside comes in by one a tick at the most.
    So it never gets nearer to the edge than it was, and never gets in.  No weight is named: none is needed. -/
theorem closing_edge_takes_nothing (r R : Nat → Int) (light : ∀ t, r t ≤ r (t + 1) + 1)
    (closes : ∀ t, R (t + 1) = R t - 1) (T : Nat) : r 0 - R 0 ≤ r T - R T := by
  induction T with
  | zero => exact Int.le_refl _
  | succ k ih => have a := light k; have b := closes k; omega

/-- The fourth way: what comes when the opening is gone runs on through the place.  Nothing goes in, back, or waits. -/
theorem fourth_way (came goesIn back waits runsOn : Nat) (h : came = goesIn + back + waits + runsOn)
    (takesNothing : goesIn = 0) (gone : back = 0) (young : waits = 0) : runsOn = came := by omega

/-- "Nothing reaches the face" is so in every sky, full or bare: V marks the face by 0 and no way of n's lets V fall.
    So by that wording every sky is quiet, and the word parts nothing from nothing. -/
theorem every_sky_is_quiet_by_the_letter {Stray : Type} (V : Stray → Nat → Int) (sky : ∀ s, 0 < V s 0)
    (law : ∀ s k, V s k ≤ V s (k + 1)) : ∀ s k, V s k ≠ 0 := by
  intro s k
  have h : 0 < V s k := by
    induction k with
    | zero => exact sky s
    | succ j ih => have := law s j; omega
  omega

/-- M's third part.  The opening is there from a to b, the README passes from c to d.
    "Does the last read as it passes" has it there all that time; "only" has it there no other time. -/
theorem third_part_lasts (a b c d : Int) (does : a ≤ c ∧ d ≤ b) : d ≤ b := does.2
theorem only_takes_before_and_after_away (a b c d : Int) (does : a ≤ c ∧ d ≤ b) (only : c ≤ a ∧ b ≤ d) :
    a = c ∧ b = d := by omega
/-- "Temporary" by itself doesn't say that it lasts till the README is out. -/
theorem temporary_is_not_enough : ∃ a b c d : Int, a ≤ b ∧ c ≤ d ∧ b < d := ⟨0, 1, 0, 2, by decide⟩
/-- And L186 by itself doesn't say that the opening wasn't there before. -/
theorem L186_does_not_say_only : ∃ a b c d : Int, d ≤ b ∧ a < c := ⟨0, 2, 1, 2, by decide⟩

/-- E is one amount.  What stays here and what goes over can't each be all of it. -/
theorem one_amount (E stays goes : Int) (all : stays + goes = E) (h336 : stays = E) (h785 : goes = E) : E = 0 := by omega

/-- A copy made of n's own matter needs that much matter there, whatever is said of antimatter. -/
theorem made_of_its_own (before used copy : Nat) (own : used ≤ before) (made : copy = used) : copy ≤ before := by omega

/-- The cut that a plane makes through a round face: s*s + h*h = r*r.  When the hole has gone its own radius off,
    the cut is a point, and the face is as large as ever. -/
theorem cut_closes_face_stays (s h r : Int) (cut : s * s + h * h = r * r) (off : h = r) : s = 0 := by
  subst off
  have : s * s = 0 := by omega
  exact (Int.mul_eq_zero.mp this).elim id id

/-- What gathers may be more than nothing and still not hold the README: "nothing gathers" asks too much. -/
theorem may_gather_and_get_away : ∃ (gathers bears : Nat → Nat), (∀ u, 0 < gathers u) ∧ (∀ u, gathers u < bears u) :=
  ⟨fun _ => 1, fun _ => 2, fun _ => Nat.one_pos, fun _ => Nat.lt_succ_self 1⟩

/-- The rows on L186: the other dropped laws under each; 1 if its own words have a face give energy. -/
def rows : List (String × List Nat × Nat) :=
  [("O1a", [88, 114, 215], 0), ("B3s", [3, 34, 88, 91, 121, 125, 189, 215], 0),
      ("B3", [3, 34, 88, 91, 125, 189, 215], 0),
   ("B4ds", [3, 34, 88, 91, 121, 125, 189], 0), ("B4d", [3, 34, 88, 91, 125, 189], 0), ("E2us", [88], 1), ("E2u", [], 1),
   ("E1xs", [38, 88, 176], 0), ("E1x", [88, 176], 0), ("E2xs", [88, 188], 1), ("E2x", [], 1), ("E3", [188], 1),
   ("R5", [188], 1), ("M1P2xs", [88], 0), ("M1P2x", [88], 0), ("CLOSEs", [62, 88], 1), ("FACE2s", [88], 0),
   ("CLOSE", [88], 1), ("FACE2", [], 0), ("RL", [88, 189], 0)]
theorem twenty : rows.length = 20 := by decide
theorem word_for_word_one_stands : (rows.filter (fun r => r.2.1.isEmpty && r.2.2 == 0)).length = 1 := by decide
theorem word_for_word_three_more : (rows.filter (fun r => r.2.1 == [88] && r.2.2 == 0)).length = 3 := by decide
