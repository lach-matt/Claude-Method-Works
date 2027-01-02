/- CHECK-CHAINRUN-1043: the counts that carry the second reading (item 1043, the chain). Lean 4 core only. Amounts in whole bits or joules.
   N: the README's bits; M: the hole's room; P: halves that come in, whose partners n keeps; G: all that glows out on our side;
   told: what n tells of a settled list in the end. ledger: told + G <= M + P (CANSHARE-1030, the_ledger). -/
namespace CheckChainrun1043

/-- Halves beside the README: N + P come in, as many or more glow out. They drop out of the sum (the page is right there). -/
theorem beside_adds_nothing (N M P G told : Nat) (ledger : told + G ≤ M + P) (out : N + P ≤ G) : told + N ≤ M := by omega

/-- README borne by the halves, one for one, at its own size: the ledger leaves all of it. So PAIRS is no seam. -/
theorem borne_leaves_all (N : Nat) : ∃ M P G told : Nat, M = N ∧ P = N ∧ G = P ∧ told = N ∧ told + G ≤ M + P := ⟨N, N, N, N, rfl, rfl, rfl, rfl, by omega⟩

/-- If more glows out than comes in, `more` bits over what the halves bring, that much is lost to n at the README's own size, however many halves come. -/
theorem more_glow_costs (N P G more told : Nat) (ledger : told + G ≤ N + P) (out : P + more ≤ G) : told + more ≤ N := by omega

/-- So all of it at n asks room for the README and for what glows out beyond the halves. -/
theorem room_for_the_rest (N M P G more : Nat) (ledger : N + G ≤ M + P) (out : P + more ≤ G) : N + more ≤ M := by omega

/-- One total, three ways. E: weight beside the hole; k times as much by n's far clocks (k = 1/x). Standing beside n's plane it weighs E there and what
    let it down has the rest; with our plane, or let go, n's sky reads k E. If what let it down is n's, n gets the same each way. -/
theorem one_total (E k hole rest : Nat) (stand : hole = E) (left : rest + E = k * E) : hole + rest = k * E := by omega

/-- If the rest lands with us instead, n gets E and no more; the two differ as soon as k > 1. -/
theorem who_holds_the_rope (E k : Nat) (h : 0 < E) (hk : 1 < k) : E ≠ k * E := by
  intro h'
  have : 1 * E < k * E := Nat.mul_lt_mul_of_pos_right hk h
  omega

/-- The two rows don't clash: what weighs w by our far clocks reads k w by n's; if it stands beside n's plane w is a k-th of E, and k w is E. -/
theorem rows_agree (E w k : Nat) (beside : k * w = E) : k * w = E ∧ (k = 1 → w = E) := ⟨beside, fun h => by subst h; omega⟩

/-- Staying together and our side's end are two claims: neither gives the other. -/
theorem two_claims : ∃ world : Fin 3 → Bool × Bool, (world 0).1 = true ∧ (world 0).2 = false ∧ (world 1).1 = false ∧ (world 1).2 = true :=
  ⟨fun i => if i = 0 then (true, false) else (false, true), rfl, rfl, rfl, rfl⟩

end CheckChainrun1043
