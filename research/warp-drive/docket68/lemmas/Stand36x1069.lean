/- Lean core only. What of STAND36-1069 is finite or a matter of plain reasoning. -/
namespace S36

/-- gravity's parts with m further ways: ours, between, the further ways' own -/
def ours : Nat := 10
def between (m : Nat) : Nat := 4 * m
def own (m : Nat) : Nat := m * (m + 1) / 2

theorem with_one_way : ours + between 1 + own 1 = 15 ∧ between 1 = 4 := by decide
theorem with_four_ways : ours + between 4 + own 4 = 36 ∧ between 4 = 16 ∧ own 4 = 10 := by decide
theorem each_way_brings_four (m : Nat) : between (m + 1) = between m + 4 := by unfold between; omega

/-- a part between two different directions has two mirrors; one broken mirror breaks at most one of them -/
theorem one_mirror_is_not_enough : ∀ i j k : Fin 8, i ≠ j → ¬ (i = k ∧ j = k) := by decide

/-- moves of a three-way room that keep the pace: a path of o ways, and turns about a spot of it -/
def spotTurns : List (Nat × Nat) := [(0,0), (1,0), (2,0), (2,1), (3,0), (3,1), (3,3)]
theorem never_fifteen : ∀ p ∈ spotTurns, 10 + (p.1 + p.2) ≠ 15 ∧ 10 + (p.1 + p.2) ≤ 16 := by decide
theorem fourteen_is_there : ∃ p ∈ spotTurns, 10 + (p.1 + p.2) = 14 := by decide

/-- lines have an even rank; in five directions they join ten of a charge's moves at the most, in eight 36 -/
theorem five_never_over_ten : ∀ r : Fin 6, r.val % 2 = 0 → r.val * (r.val + 1) / 2 ≤ 10 := by decide
theorem eight_join_all : 8 * (8 + 1) / 2 = 36 := by decide

/-- the chart: seats whose kind outruns the shell. A seat is (shell, kind, place, spin); helium's is set aside -/
def seats (n l : Nat) : Nat := if l < n then 0 else 2 * (2 * l + 1)
theorem twenty_five_shut : (seats 1 1 - 1) + seats 1 2 + seats 2 2 = 25 := by decide

/-- *if* each move keeps every amount (hypothesis h), whatever hangs on amounts alone is the same at both ends of any row -/
def walk {P : Type} (ms : List (P → P)) (p : P) : P := ms.foldl (fun q m => m q) p
theorem amounts_stay {P A : Type} (amount : P → A) (ms : List (P → P))
    (h : ∀ m ∈ ms, ∀ p, amount (m p) = amount p) (p : P) : amount (walk ms p) = amount p := by
  induction ms generalizing p with
  | nil => rfl
  | cons m t ih =>
    have h1 := ih (fun k hk q => h k (List.mem_cons_of_mem _ hk) q) (m p)
    have h2 := h m (List.mem_cons_self ..) p
    show amount (walk t (m p)) = amount p
    rw [h1, h2]
theorem can_is_the_same {P A : Type} (amount : P → A) (Ok : A → Prop) (ms : List (P → P))
    (h : ∀ m ∈ ms, ∀ p, amount (m p) = amount p) (p : P) : Ok (amount (walk ms p)) ↔ Ok (amount p) := by
  rw [amounts_stay amount ms h p]
theorem no_move_to_another_strength {P A : Type} (strength : P → A) (ms : List (P → P))
    (h : ∀ m ∈ ms, ∀ p, strength (m p) = strength p) (here n : P) (hne : strength n ≠ strength here) :
    walk ms here ≠ n := by
  intro e; exact hne (by rw [← e]; exact amounts_stay strength ms h here)

end S36
