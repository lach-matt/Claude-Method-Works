/- Tops1059.lean (item 1059, T). Core only. A wave is a pair (w, s): strength, and what one unit of its strength does to
   a weighing, both whole numbers in some small unit. total = all strength together; felt = what the weighing shows. -/
def total : List (Nat × Nat) → Nat
  | [] => 0
  | p :: l => p.1 + total l

def felt : List (Nat × Nat) → Nat
  | [] => 0
  | p :: l => p.1 * p.2 + felt l

/-- If each wave does at least s for each unit of strength, and all of them show no more than B, then s times all their
    strength together is no more than B. -/
theorem together (s B : Nat) : ∀ l : List (Nat × Nat), (∀ p ∈ l, s ≤ p.2) → felt l ≤ B → s * total l ≤ B := by
  intro l h hb
  refine Nat.le_trans ?_ hb
  clear hb
  induction l with
  | nil => simp [total, felt]
  | cons p l ih =>
    have h1 : s ≤ p.2 := h p (List.mem_cons_self ..)
    have h2 := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    have h3 : s * p.1 ≤ p.1 * p.2 := by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ h1
    simp only [total, felt, Nat.mul_add]
    exact Nat.add_le_add h3 h2

/-- Leaving waves out never makes the rest look stronger: a wave that no curve covers may be dropped. -/
theorem drop_one (p : Nat × Nat) (l : List (Nat × Nat)) (B : Nat) (h : felt (p :: l) ≤ B) : felt l ≤ B :=
  Nat.le_trans (Nat.le_add_left _ _) h

/-- Two weighings: felt is additive in what a unit does, so tops a and b weighted by y and z bound the mixture. -/
def mix (y z : Nat) : List (Nat × Nat × Nat) → List (Nat × Nat)
  | [] => []
  | p :: l => (p.1, y * p.2.1 + z * p.2.2) :: mix y z l
def first : List (Nat × Nat × Nat) → List (Nat × Nat)
  | [] => []
  | p :: l => (p.1, p.2.1) :: first l
def second : List (Nat × Nat × Nat) → List (Nat × Nat)
  | [] => []
  | p :: l => (p.1, p.2.2) :: second l

theorem mix_felt (y z : Nat) : ∀ l, felt (mix y z l) = y * felt (first l) + z * felt (second l) := by
  intro l
  induction l with
  | nil => simp [mix, first, second, felt]
  | cons p l ih =>
    simp only [mix, first, second, felt, ih, Nat.mul_add, Nat.mul_left_comm p.1]
    omega

/-- The dual of the programme, for two weighings. -/
theorem two_weighings (y z s A B : Nat) (l : List (Nat × Nat × Nat)) (ha : felt (first l) ≤ A) (hb : felt (second l) ≤ B)
    (h : ∀ p ∈ mix y z l, s ≤ p.2) : s * total (mix y z l) ≤ y * A + z * B := by
  apply together s _ _ h
  rw [mix_felt]
  exact Nat.add_le_add (Nat.mul_le_mul_left _ ha) (Nat.mul_le_mul_left _ hb)
