/- item 1039, three leads: what is logic or whole numbers in them.  Core Lean, no axiom beyond Lean's own.
Second reader: `CHECK-LEADS-1039.md`; its corrections are worked in (the remarks marked Q2). -/

/-! Lead 1: the count of ways -/

/-- three walls of one reach `a`, looked at with waves of length `s`: each is shut for longer waves, open for shorter -/
def openWays (s a b c : Nat) : Nat := 5 + (if s < a then 1 else 0) + (if s < b then 1 else 0) + (if s < c then 1 else 0)

/-- walls that reach alike: no wave counts six or seven.  (Q2: for walls taken as open or shut; the count itself slides through both) -/
theorem alike_never_six_or_seven (s a : Nat) : openWays s a a a = 5 ∨ openWays s a a a = 8 := by
  unfold openWays; by_cases h : s < a <;> simp [h]

/-- walls of unlike reach: some wave does count six, and some seven -/
theorem unlike_six_and_seven : (∃ s, openWays s 1 10 100 = 6) ∧ (∃ s, openWays s 1 10 100 = 7) := ⟨⟨10, by decide⟩, ⟨1, by decide⟩⟩

/-- the eight regions are the pairs (walls through the place, our plane or not): 4 x 2, and the two numbers tell any two apart -/
theorem eight_regions : ((List.range 4).flatMap fun w => (List.range 2).map fun p => 2 * w + p) = List.range 8 := by decide

/-- far off the sheets the ways add up to D + 2 - N beside our four: partner q = m/2 + 2 - N of the held wave, m = D - 2, count 2q + N -/
theorem climb (D N h q : Int) (hm : 2 * h = D - 2) (hq : q = h + 2 - N) : 4 + (2 * q + N) = D + 6 - N := by omega

/-- one way in five directions: ten, and its pull dies as the eighth power -/
theorem five_gives_ten : (5 : Int) + 6 - 1 = 10 ∧ (10 : Int) - 2 = 8 := by decide

/-! Lead 2: out of balance -/

/-- if each step that leaves the heat state as it is never takes a thing farther from it, no run of such steps does -/
theorem only_falls {S : Type} (D : S → Nat) (step : S → S) (h : ∀ r, D (step r) ≤ D r) (r : S) (n : Nat) :
    D (Nat.repeat step n r) ≤ D r := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => exact Nat.le_trans (h _) ih

/-- what stands at one distance though it loses `loss` has been given at least that -/
theorem fed_or_falling (before after loss gain : Int) (h : after ≤ before - loss + gain) (stands : after = before) : loss ≤ gain := by omega

/-- (Q2: one such number for each store and each step) grains x times as heavy: store x times, power x² times, step an x-th; store over (power × step) stays -/
theorem reserve_stays (store power step x : Nat) : (store * x) * (power * (step * x)) = store * (power * x * x * step) := by
  simp [Nat.mul_comm, Nat.mul_left_comm]

/-! Lead 3: gravity from a count -/

/-- the known kinds, in sixths: 4 plain, 45 hands, 12 of light at -4 -/
theorem known_sum : (4 : Int) + 45 - 4 * 12 = 1 ∧ (4 : Int) + 48 - 4 * 12 = 4 := by decide

/-- light's weight is D - 8: nought in eight directions only -/
theorem light_silent_in_eight (D : Int) : D - 8 = 0 ↔ D = 8 := by omega

/-- the leak doesn't ask what the bulk's gravity is made of: put in, counted, or both, times one room -/
theorem leak_is_blind (bare counted room : Nat) : (bare + counted) * room = bare * room + counted * room := Nat.add_mul _ _ _

/-- two worlds, one gravity: all of it counted, or none -/
theorem two_worlds : ∃ b c b' c' : Nat, b + c = b' + c' ∧ c = 0 ∧ b' = 0 ∧ c' ≠ 0 := ⟨1, 0, 0, 1, by decide, rfl, rfl, by decide⟩

#print axioms alike_never_six_or_seven
#print axioms climb
#print axioms only_falls
#print axioms reserve_stays
