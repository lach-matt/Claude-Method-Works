/- StateBorn1051.lean (item 1051, K2). Lean core only. Counts in bits; no amount of physics is proved here. -/
namespace StateBorn1051

/-- The ledger: README and the glow that stays here fit into the hole's room and n's pairs. One bit glows out for one
that comes in. Then room and pairs together are two READMEs at the least, however the hole was made. -/
theorem room_and_pairs (N glow room pairs : Nat) (led : N + glow ≤ room + pairs) (out : N ≤ glow) :
    2 * N ≤ room + pairs := by omega

/-- Two ends of one thing: the pairs fit into the far end, so the two ends together ask what one roomy hole asks. -/
theorem two_ends_ask_the_same_room (N glow here far pairs : Nat) (led : N + glow ≤ here + pairs) (out : N ≤ glow)
    (fit : pairs ≤ far) : 2 * N ≤ here + far := by omega

/-- A flash that brings f < N bits can't make a hole of room N that is full of pairs. -/
theorem flash_isnt_full (N f pairs : Nat) (brings : pairs ≤ f) (few : f < N) : pairs ≠ N := by omega

/-- But the pairs needn't be with the hole: counted with what brings the README in, they do the same work. -/
theorem pairs_may_come_with_the_readme (N withHole withReadme : Nat) (h : withHole + withReadme = N) :
    N + N ≤ N + (withHole + withReadme) := by omega

/-- Told by itself and pairs fit into the room: a hole that is full of pairs tells nothing by itself. -/
theorem full_tells_nought (told pairs room : Nat) (fit : told + pairs ≤ room) (full : pairs = room) : told = 0 := by
  omega

/-- Lines. What goes out of a closed skin less what goes in stays as it was. A hole with net lines is never gone. -/
theorem net_lines_never_let_go (net : Nat → Int) (gone : Nat → Prop) (kept : ∀ t, net (t + 1) = net t)
    (none : ∀ t, gone t → net t = 0) (some : net 0 ≠ 0) : ∀ t, ¬ gone t := by
  intro t g
  have same : ∀ k, net k = net 0 := by
    intro k; induction k with
    | zero => rfl
    | succ k ih => rw [kept k, ih]
  exact some ((same t).symm.trans (none t g))

/-- A sky that had no line through a skin gives its one end none; two ends in one sky have N and -N. -/
theorem one_end_none (skin face : Int) (around : face = skin) (before : skin = 0) : face = 0 := by omega
theorem two_ends_any (N : Int) : N + (-N) = 0 := by omega

/-- A birth that is alike on both ends, by a law that treats them alike, gives out alike: it doesn't single out n. -/
theorem alike_gives_alike {S : Type} (swap law : S → S) (fair : ∀ s, law (swap s) = swap (law s)) (b : S)
    (alike : swap b = b) : swap (law b) = law b := by rw [← fair, alike]

/-- The pairs are not yet the landing: n may hold all its pairs and get none of what the hole holds. -/
theorem pairs_arent_landing : ∃ (N pairsAtN landed : Nat), 0 < N ∧ pairsAtN = N ∧ landed = 0 :=
  ⟨1, 1, 0, by decide⟩

/-- The givens, counted. -/
def now : List String := ["WORLD", "LAW", "ROOM", "GATHER", "LOADED", "SIDES", "THIN", "HEAVY", "GLOW", "TURN", "EDGE",
  "NOLOSS", "END", "PAIRS", "TAKER"]
def ends : List String :=
  now.filter (fun g => !(["GATHER", "LOADED", "PAIRS"].contains g)) ++ ["TWOENDS", "SENT", "LANDS"]
def roomy : List String := now.filter (fun g => g != "PAIRS") ++ ["LANDS"]
theorem counts : now.length = 15 ∧ ends.length = 15 ∧ roomy.length = 15 := by decide

end StateBorn1051
#print axioms StateBorn1051.net_lines_never_let_go
#print axioms StateBorn1051.two_ends_ask_the_same_room
#print axioms StateBorn1051.counts
