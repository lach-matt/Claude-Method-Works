/-
  A face as an opening in the edge of a sky, and no part of it (items 985, 986).  Lean 4 core, no library.
  Whole numbers.  R: the size of a round sphere.  f: the number 1 - (r/R)^p, in any whole unit; it is nought at
  the face and below nought behind it.  du, dv: a step of the clock kept by light that leaves, or that falls in.
  A step along the way in or out is lawful at a white face when 0 <= du and 0 <= f*du + 2*dR,
  and at a black one when 0 <= dv and 2*dR <= f*dv.  Nothing else about four or five directions is used.
-/

def lawfulWhite (f du dR : Int) : Prop := 0 ≤ du ∧ 0 ≤ f * du + 2 * dR
def lawfulBlack (f dv dR : Int) : Prop := 0 ≤ dv ∧ 2 * dR ≤ f * dv

/-- At a white face and behind it nothing goes further in: the face takes nothing. -/
theorem white_takes_nothing (f du dR : Int) (hf : f ≤ 0) (h : lawfulWhite f du dR) : 0 ≤ dR := by
  have h1 : f * du ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg hf h.1
  have := h.2
  omega

/-- At a black face and behind it nothing comes further out: the face gives nothing by crossing. -/
theorem black_gives_nothing (f dv dR : Int) (hf : f ≤ 0) (h : lawfulBlack f dv dR) : dR ≤ 0 := by
  have h1 : f * dv ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg hf h.1
  have := h.2
  omega

/-- Items 985 and 986 are one sentence: a step is lawful at a white face just when the same step,
    run backward (dR turned round, the clock dv = du of the backward film), is lawful at a black one. -/
theorem one_sentence_both_ways (f d dR : Int) : lawfulWhite f d dR ↔ lawfulBlack f d (-dR) := by
  unfold lawfulWhite lawfulBlack
  constructor <;> intro h <;> exact ⟨h.1, by have := h.2; omega⟩

/-- V marks the face by 0 and position n's sky by V > 0; on no lawful way does V fall.
    So nobody who has ever been in n's sky comes to the face. -/
theorem sky_never_meets_the_face (V : Nat → Int) (h0 : 0 < V 0) (hstep : ∀ k, V k ≤ V (k + 1)) :
    ∀ k, V k ≠ 0 := by
  have h : ∀ k, 0 < V k := by
    intro k
    induction k with
    | zero => exact h0
    | succ j ih => have := hstep j; omega
  intro k; have := h k; omega

/-- What comes to an edge goes in, or back, or waits there. If the edge takes nothing and nothing gathers,
    all of it is sent back. -/
theorem in_back_or_wait (came goesIn back waits : Nat) (h : came = goesIn + back + waits)
    (takesNothing : goesIn = 0) (gathersNothing : waits = 0) : back = came := by omega

/-- A white edge that sends nothing back: all that comes waits. -/
theorem takes_nothing_sends_nothing_back (came goesIn back waits : Nat) (h : came = goesIn + back + waits)
    (h1 : goesIn = 0) (h2 : back = 0) : waits = came := by omega

/-- A skin at rest that loses nothing. S: a full lane. Out of the face: through a, thrown back d.
    From n's sky: through c, thrown back b. Each lane that leaves is just full. Then it throws back alike on both
    sides and lets through alike: what turns n's strays round turns the README's light round as well. -/
theorem skin_is_alike_both_ways (S a b c d : Int) (fromFace : a + d = S) (fromSky : c + b = S)
    (laneToSky : a + b = S) (_laneToFace : c + d = S) : b = d ∧ a = c := by
  constructor <;> omega

/-- So a lane that lets all of the README out sends back none of what comes to it from outside. -/
theorem all_out_none_back (S a b c d : Int) (h1 : a + d = S) (h2 : c + b = S) (h3 : a + b = S) (h4 : c + d = S)
    (whole : a = S) : b = 0 ∧ c = S := by
  have := skin_is_alike_both_ways S a b c d h1 h2 h3 h4
  omega

/-- An edge that takes nothing by law weighs something. In five directions the face is where R*R = m;
    m is the weight that n's sky feels. With no weight there is no such face at any size. -/
theorem no_weight_no_face (R m : Int) (hR : 0 < R) (face : R * R = m) : 0 < m := by
  have : 0 < R * R := Int.mul_pos hR hR
  omega

/-- With no bulk the far pull is one sum all along: what is still in the opening and what is out.
    What comes out at n was n's already, as pull. -/
theorem with_no_bulk_it_was_ns (farPull inside outside : Nat → Int) (E : Int)
    (sum : ∀ t, farPull t = inside t + outside t) (still : ∀ t, farPull t = farPull 0)
    (h0 : outside 0 = 0) (T : Nat) (hin : inside T = 0) (hout : outside T = E) : farPull 0 = E ∧ inside 0 = E := by
  have a := sum 0; have b := sum T; have c := still T
  omega

/-- What waits (e, not below nought) makes a black face of n's own, no smaller than the opening: it closes round it. -/
theorem ns_own_black_face_is_outside (m e : Int) (he : 0 ≤ e) : m ≤ m + e := by omega

/-- With plain matter alone a white face only shrinks and a black one only grows.
    So a white one can't come small, and a black one can't go: that takes something below nought. -/
theorem white_only_shrinks (m d : Int) (hd : 0 ≤ d) : m - d ≤ m := by omega
theorem black_goes_only_below_nought (m e : Int) (goes : m + e < m) : e < 0 := by omega

/-- By the law every part passes the opening. It gets away into n's sky just when no black face of n's own
    stands round it by then. So "the README passes into n" and "n's face stays white till it is out" say one thing. -/
theorem third_clause_is_L186 {Part : Type} (away clear : Part → Prop) (law : ∀ k, away k ↔ clear k) :
    (∀ k, away k) ↔ (∀ k, clear k) := by
  constructor <;> intro h k
  · exact (law k).mp (h k)
  · exact (law k).mpr (h k)

/-- The twenty rows on L186, each with the other dropped laws it leans on (ROWS-971.tsv). -/
def rows : List (String × List Nat) :=
  [("O1a", [88, 114, 215]), ("B3s", [3, 34, 88, 91, 121, 125, 189, 215]), ("B3", [3, 34, 88, 91, 125, 189, 215]),
   ("B4ds", [3, 34, 88, 91, 121, 125, 189]), ("B4d", [3, 34, 88, 91, 125, 189]), ("E2us", [88]), ("E2u", []),
   ("E1xs", [38, 88, 176]), ("E1x", [88, 176]), ("E2xs", [88, 188]), ("E2x", []), ("E3", [188]), ("R5", [188]),
   ("M1P2xs", [88]), ("M1P2x", [88]), ("CLOSEs", [62, 88]), ("FACE2s", [88]), ("CLOSE", [88]), ("FACE2", []),
   ("RL", [88, 189])]

theorem twenty_rows : rows.length = 20 := by decide
theorem three_stand_on_it : (rows.filter (fun r => r.2.isEmpty)).length = 3 := by decide
theorem five_more_with_the_bulk : (rows.filter (fun r => r.2 == [88])).length = 5 := by decide
theorem twelve_lean_all_the_same :
    (rows.filter (fun r => r.2.any (fun x => x != 88))).length = 12 := by decide
