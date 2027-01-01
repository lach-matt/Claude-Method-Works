/- CHECK-GEOMSHARE-1010: second reader's short proofs. Lean 4, core only. Counts and maps; nothing on how a share is found, sorted, read or used. -/

/-- M's (3), as worded: if what a README comes to hangs only on the relations between a universe's own conditions, then two universes
    with the same relations give one geometry, for every README at once, whatever the conditions are. -/
theorem relations_do {U R S Geo : Type} (rel : U → R) (F : R → S → Option Geo) (G : U → S → Option Geo)
    (only : ∀ u s, G u s = F (rel u) s) {u v : U} (e : rel u = rel v) : ∀ s, G u s = G v s := by
  intro s; rw [only, only, e]

/-- The conditions may all differ while the relation stays: 1 to 2 as 3 to 6. -/
theorem conditions_may_all_differ : ∃ a b c d : Nat, a * d = b * c ∧ a ≠ c ∧ b ≠ d := ⟨1, 2, 3, 6, by decide⟩

/-- The other way round doesn't hold: one string in common asks for no relation in common (walls). -/
theorem one_string_asks_less : ∃ (rel : Nat → Nat) (F : Nat → Bool → Option Nat) (u v : Nat),
    rel u ≠ rel v ∧ F (rel u) true = F (rel v) true ∧ F (rel u) true ≠ none ∧ F (rel u) false ≠ F (rel v) false :=
  ⟨id, fun r s => if s then some 0 else some r, 0, 1, by decide⟩

/- One bit by hand. A look at one thing: (turns it, signs it). The hole keeps one of two; its looks, told as looks at list and filling. -/
abbrev Look := Bool × Bool
def holeLooks : List (Look × Look) := [((false, true), (true, false)), ((true, false), (true, false)), ((true, true), (false, false))]
/-- The list's own look, and the filling's part is nought or known at n. -/
def tells (known : List Look) : Bool := holeLooks.any fun p => p.1 == (false, true) && (p.2 == (false, false) || known.contains p.2)
theorem by_hand : tells [] = false ∧ tells [(false, true)] = false ∧ tells [(true, false)] = true
    ∧ tells [(false, true), (true, false), (true, true)] = true := by decide

/-- Glow goes with what is written. So in a hole with room to spare a list needs no more ties than in a hole cut for it. -/
theorem room_helps (list room glow : Nat) (h : list ≤ room) : list + glow - room ≤ list + glow - list := by omega
/-- The numbers, in units of 1e26, glow 1.41 for 1: own hole 197, the long code's hole 87, none from 338 of room. -/
theorem short_string : 140 + 197 - 140 = 197 ∧ 140 + 197 - 250 = 87 ∧ 140 + 197 - 337 = 0 := by decide

/-- "Each within its own wall" isn't "all together": two amounts under 2 each, their product not under 3. -/
theorem each_isnt_together : ∃ a b : Nat, a < 20 ∧ b < 20 ∧ ¬ a * b < 300 := ⟨19, 19, by decide⟩

/-- Where a README's list can't stand there is no geometry to share, whatever the rest. -/
theorem none_shares_none {U S Geo : Type} (G : U → S → Option Geo) (s : S) (u v : U) (n : G v s = none) :
    ¬ ∃ g, G u s = some g ∧ G v s = some g := by
  rintro ⟨g, _, h⟩; rw [n] at h; cases h
