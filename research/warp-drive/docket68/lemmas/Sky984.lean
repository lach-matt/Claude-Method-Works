/-
  Position n's sky: bare, quiet, and how full (item 984, F).  Lean 4 core, no library.
  Lengths are in the hole's radius, times in clocks, so light goes one length a clock.
  Grains are protons and neutrons, counted with their sign: a grain of antimatter counts as -1.
-/

/-- Nothing goes faster than light, so nothing gets nearer by more than one length a clock:
    what is out at the end was no farther than that plus the clocks. -/
theorem reach (r : Nat → Int) (h : ∀ t, r t ≤ r (t + 1) + 1) (T : Nat) : r 0 ≤ r T + T := by
  induction T with
  | zero => simp
  | succ k ih => have := h k; omega

/-- So whatever starts farther off than the face's life can't touch it. -/
theorem out_of_reach (r : Nat → Int) (h : ∀ t, r t ≤ r (t + 1) + 1) (T : Nat) (far : (T : Int) < r 0) : 0 < r T := by
  have := reach r h T; omega

/-- M's reason as a proof.  The count of grains is kept, none comes over, and nothing below nought is left:
    then position n held at least as many as the copy has, before. -/
theorem not_bare (before came copy left : Int) (kept : before + came = copy + left) (none_over : came = 0)
    (no_anti : 0 ≤ left) : copy ≤ before := by omega

/-- Without "no antimatter is left" it doesn't follow: a bare sky, a copy, and as much antimatter beside it. -/
theorem pairs_slip_by : ∃ before came copy left : Int,
    before + came = copy + left ∧ came = 0 ∧ before = 0 ∧ 0 < copy := ⟨0, 0, 1, -1, by decide⟩

/-- But a bare sky has to pay for it twice over. -/
theorem bare_pays_twice (copy left pay : Int) (kept : 0 = copy + left) (bill : copy + -left ≤ pay) :
    2 * copy ≤ pay := by omega

/-- So if there is less to pay with than two bodies' weight, the sky wasn't bare. -/
theorem too_poor_for_bare (before copy left pay : Int) (kept : before = copy + left) (bill : copy + -left ≤ pay)
    (poor : pay < 2 * copy) : 0 < before := by omega

/-- Full and quiet at once: any count of grains, and none of them within reach. -/
theorem full_and_quiet (B T : Nat) : ∃ sky : List Nat, sky.length = B ∧ ∀ d ∈ sky, T < d :=
  ⟨List.replicate B (T + 1), by simp, by intro d hd; rw [List.eq_of_mem_replicate hd]; omega⟩

/-- A bare sky is quiet. -/
theorem bare_is_quiet (T : Nat) : ∀ d ∈ ([] : List Nat), T < d := by intro d hd; cases hd

/-- The board's sum: own size, a face that lasts until the README is out, a quiet sky: not all three.
    And a bare sky is quiet. -/
def lawful (own white quiet bare : Bool) : Bool := !(own && white && quiet) && (!bare || quiet)

/-- M's guess with "bare" for "empty": n isn't bare, and still each of the three may be the one that goes. -/
theorem guess_leaves_all_open :
    lawful false true true false = true ∧ lawful true false true false = true ∧ lawful true true false false = true := by
  decide

/-- What would free the other two is that n's sky isn't quiet; "not bare" doesn't give it. -/
theorem what_it_takes : ∀ own white quiet bare : Bool,
    lawful own white quiet bare = true → own = true → white = true → quiet = false := by decide

/-- A body's matter fills more room than the reach does, as soon as one grain's room is wider than the reach:
    then a sky can serve and be quiet, at any count of grains. -/
theorem window_open (grains room reachroom : Nat) (h : reachroom < room) (hg : 1 ≤ grains) :
    reachroom < grains * room := Nat.lt_of_lt_of_le h (by simpa using Nat.mul_le_mul_right room hg)

/-- Of a README of n^3 bits both the hole and the body's ball are n times as wide (while ℓ is wider than the hole):
    so which is wider hangs on the clocks alone, not on the README. -/
theorem any_size (n hole clocks ball : Nat) (hn : 0 < n) :
    n * hole * clocks < n * ball ↔ hole * clocks < ball := by
  rw [Nat.mul_assoc]; exact Nat.mul_lt_mul_left hn
