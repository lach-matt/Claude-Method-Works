/-! Item 968, second reader over B and N. Lean 4 core only.
  1 third_room        : with a room at the end where something may stay, nothing is lost, all has fallen, nothing rises
  2 with_no_room      : B's `all_of_it_turns` with that premise written out
  3 no_mirror         : no joint that loses nothing turns a one-way shift into its reverse, if the reverse empties all
  4 light_come_back_heavy : nothing lost, alike run backward, the count rising: and all the light ones come back heavier
  5 mirror_weight     : length turned below nought turns the sign with which the watch weighs
  6 pull_is_null      : "pulls harder than it weighs" and "null energy below nought along the pull" are one statement
  7 no_likelier       : what gives a law can't hold in more worlds than the law does -/
namespace Check968BN

theorem third_room : ∃ (fall rise stay : Nat → Nat) (whole t : Nat), 0 < whole ∧
    (∀ s, fall s + rise s + stay s = whole) ∧ fall t = 0 ∧ (∀ s, rise s = 0) :=
  ⟨fun s => if s = 0 then 1 else 0, fun _ => 0, fun s => if s = 0 then 0 else 1, 1, 1,
    by decide, by intro s; by_cases h : s = 0 <;> simp [h], by decide, by intro _; rfl⟩

theorem with_no_room (fall rise stay : Nat → Nat) (whole t : Nat)
    (kept : ∀ s, fall s + rise s + stay s = whole) (gone : fall t = 0) (empty : ∀ s, stay s = 0) :
    rise t = whole := by
  have := kept t; have := empty t; omega

def times {V : Type} (f : V → V) : Nat → V → V
  | 0, v => v
  | n+1, v => f (times f n v)

/-- S: a longer stretch (loses nothing). B: its reverse, which empties every state in the end.
    A joint U that loses nothing and carries S into B exists for the empty state alone. -/
theorem no_mirror {V : Type} (size : V → Nat) (U S B : V → V)
    (keepU : ∀ v, size (U v) = size v) (keepS : ∀ v, size (S v) = size v)
    (carry : ∀ v, U (S v) = B (U v)) (empties : ∀ v, ∃ n, size (times B n v) = 0) :
    ∀ v, size v = 0 := by
  have h1 : ∀ n v, size (times S n v) = size v := by
    intro n; induction n with
    | zero => intro v; rfl
    | succ n ih => intro v; show size (S (times S n v)) = size v; rw [keepS, ih]
  have h2 : ∀ n v, U (times S n v) = times B n (U v) := by
    intro n; induction n with
    | zero => intro v; rfl
    | succ n ih => intro v; show U (S (times S n v)) = B (times B n (U v)); rw [carry, ih]
  intro v
  obtain ⟨n, hn⟩ := empties (U v)
  rw [← h2, keepU, h1] at hn
  exact hn

/-- 0 to 2 are the light hole's states, 3 to 11 the heavier one's -/
def weight (i : Fin 12) : Nat := if i.val < 3 then 1 else 2
def turn (i : Fin 12) : Fin 12 :=
  if h : i.val < 3 then ⟨i.val + 3, by omega⟩ else if h2 : i.val < 6 then ⟨i.val - 3, by omega⟩ else i

theorem light_come_back_heavy :
    (∀ i, turn (turn i) = i) ∧ (∀ i, weight i = 1 → weight (turn i) = 2) ∧
    ((List.finRange 12).filter (fun i => weight i = 1)).length <
      ((List.finRange 12).filter (fun i => weight i = 2)).length := by decide

theorem mirror_weight (du dY u : Int) : 3 * ((-du) * dY) + 6 * (-u) = -(3 * (du * dY) + 6 * u) := by
  rw [Int.neg_mul]; omega

theorem pull_is_null (weight push : Int) : weight < -push ↔ weight + push < 0 := by omega

theorem no_likelier {W : Type} (worlds : List W) (premise law : W → Bool)
    (gives : ∀ w, premise w = true → law w = true) :
    worlds.countP premise ≤ worlds.countP law := by
  induction worlds with
  | nil => simp
  | cons w ws ih =>
      simp only [List.countP_cons]
      have := gives w
      cases hp : premise w <;> cases hl : law w <;> simp_all <;> omega

#print axioms no_mirror
#print axioms light_come_back_heavy
end Check968BN
