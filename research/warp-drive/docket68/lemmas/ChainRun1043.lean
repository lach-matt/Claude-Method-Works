/- CHAINRUN-1043: the counts behind the trip (item 1043). Lean 4 core only. Amounts are whole numbers of bits or joules.
   N: the README's bits; M: the hole's room; M0: the room that the flash made, blank; F: pairs that came with the flash;
   P: halves fed in afterwards whose partners n keeps; G: all that glowed out on our side; told: what n tells in the end.
   ledger: what n tells and our glow fit into room and pairs (CANSHARE-1030, the_ledger).
   (Q2) P come in beside the README here. Where the halves bear the README itself all of it fits: CheckChainrun1043.lean, borne_leaves_all.
   out: at least as many bits glow out as come in, beyond what the hole grows by (row WRITEs; GLOW). -/
namespace ChainRun1043

/-- A hole that keeps its size: n tells no more than the room beyond N, and the pairs that came with the flash. P drops out. -/
theorem feeding_adds_nothing (N M F P G told : Nat) (ledger : told + G ≤ M + F + P) (out : N + P ≤ G) :
    told + N ≤ M + F := by omega

/-- At the README's own size n tells at most what the flash brought pairs for. -/
theorem own_size (N F P G told : Nat) (ledger : told + G ≤ N + F + P) (out : N + P ≤ G) : told ≤ F := by omega

/-- All of the README at n, at its own size, asks for N pairs in the flash itself. -/
theorem all_asks_the_flash (N F P G : Nat) (ledger : N + G ≤ N + F + P) (out : N + P ≤ G) : N ≤ F := by omega

/-- With room for 2 N no pair is asked: the bound leaves all of it. -/
theorem twice_the_room (N : Nat) : ∃ G told : Nat, told = N ∧ told + G ≤ 2 * N + 0 + 0 ∧ N + 0 ≤ G := ⟨N, N, rfl, by omega, by omega⟩

/-- A hole that grows from room M0 to M: each bit of blank room that it began with is a bit that n doesn't tell. -/
theorem grown (N M M0 F P G told : Nat) (ledger : told + G ≤ M + F + P) (out : N + P + M0 ≤ M + G) :
    told + N + M0 ≤ 2 * M + F := by omega

/-- One weight can't be booked twice: if all that the hole took comes back into our sky, n's hole gives out nothing of it. -/
theorem one_weight (took ours ns : Nat) (whole : ours + ns = took) (back : ours = took) : ns = 0 := by omega

/- n's four amounts as powers: light a, electron b, grains g, clocks x (logarithms, whole steps). -/
/-- Four pure numbers at n give its four amounts: light's strength, shaking, the hole's width in atoms, weight beside charge. -/
theorem four_tell (a b g x a' b' g' x' : Int) (h1 : a = a') (h2 : b = b') (h3 : a + b + g = a' + b' + g')
    (h4 : 2 * x + 2 * g - a = 2 * x' + 2 * g' - a') : a = a' ∧ b = b' ∧ g = g' ∧ x = x' := by omega

/-- The fifth, the hole's energy in joins, is then foretold: by reading (A) it holds 1/pace, by (B) none. They agree only at pace 1. -/
theorem fifth_tells (a b g x : Int) : (-(x + 2 * a + b + g) = -(2 * a + b + g)) ↔ x = 0 := by omega

/-- Without the hole's own width only clocks times grains can be told. -/
theorem only_the_product (a b g x : Int) (k : Int) :
    x + 2 * a + b + g = (x - k) + 2 * a + b + (g + k) ∧ 2 * x + 2 * g - a = 2 * (x - k) + 2 * (g + k) - a ∧ x + b + g = (x - k) + b + (g + k) := by omega

theorem two_places_one_reading : ∃ g x g' x' : Int, (g, x) ≠ (g', x') ∧ x + g = x' + g' := ⟨0, 0, 1, -1, by decide, by decide⟩

end ChainRun1043
