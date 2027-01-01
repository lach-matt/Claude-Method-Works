/- TABLE-998: any table of walls gives one string for one thing, and this table is one. Core Lean only.
   A drawing is a list of whole numbers (how many units make the atom width; then for each atom its charge and three places).
   A wall is any whole-number sum of a drawing; being on neither side of it, nought, is being right on it. -/

/-- Any kind of whole number that there is at all has a least one. -/
theorem least (P : Nat → Prop) (n : Nat) (h : P n) : ∃ k, P k ∧ ∀ m, P m → k ≤ m := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases g : ∃ m, m < n ∧ P m
    · obtain ⟨m, l, pm⟩ := g; exact ih m l pm
    · exact ⟨n, h, fun m pm => Nat.le_of_not_lt fun l => g ⟨m, l, pm⟩⟩

/-- THE GENERAL SENTENCE. Drawings that can be told apart by numbers, and any way to say "the same thing": then there is a
    code. A drawing of the same thing comes back; one string for one thing, unlike strings for unlike things; none shorter. -/
theorem one_string {D : Type} (num : D → Nat) (same : D → D → Prop) (eqv : Equivalence same)
    (inj : ∀ a b, num a = num b → a = b) :
    ∃ c : D → Nat, (∀ d, ∃ e, num e = c d ∧ same e d) ∧ (∀ a b, c a = c b ↔ same a b) ∧ ∀ d e, same e d → c d ≤ num e := by
  have h : ∀ d, ∃ k, (∃ e, num e = k ∧ same e d) ∧ ∀ m, (∃ e, num e = m ∧ same e d) → k ≤ m :=
    fun d => least _ (num d) ⟨d, rfl, eqv.refl d⟩
  refine ⟨fun d => Classical.choose (h d), fun d => (Classical.choose_spec (h d)).1, fun a b => ⟨fun q => ?_, fun s => ?_⟩,
    fun d e s => (Classical.choose_spec (h d)).2 _ ⟨e, rfl, s⟩⟩
  · obtain ⟨e, r, s⟩ := (Classical.choose_spec (h a)).1
    obtain ⟨f, r', s'⟩ := (Classical.choose_spec (h b)).1
    have g : e = f := inj e f (r.trans (Eq.trans q r'.symm))
    subst g; exact eqv.trans (eqv.symm s) s'
  · apply Nat.le_antisymm
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h b)).1
      exact (Classical.choose_spec (h a)).2 _ ⟨e, r, eqv.trans s' (eqv.symm s)⟩
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h a)).1
      exact (Classical.choose_spec (h b)).2 _ ⟨e, r, eqv.trans s' s⟩

/-! ### Every list of whole numbers is told by one whole number -/

theorem two_ways (a : Nat) : ∀ c b d : Nat, 2 ^ a * (2 * b + 1) = 2 ^ c * (2 * d + 1) → a = c ∧ b = d := by
  induction a with
  | zero =>
    intro c b d h
    cases c with
    | zero => simp at h; exact ⟨rfl, by omega⟩
    | succ c =>
      exfalso; rw [Nat.pow_succ, Nat.mul_comm (2 ^ c) 2, Nat.mul_assoc] at h
      simp only [Nat.pow_zero, Nat.one_mul] at h; omega
  | succ a ih =>
    intro c b d h
    cases c with
    | zero =>
      exfalso; rw [Nat.pow_succ, Nat.mul_comm (2 ^ a) 2, Nat.mul_assoc] at h
      simp only [Nat.pow_zero, Nat.one_mul] at h; omega
    | succ c =>
      rw [Nat.pow_succ, Nat.mul_comm (2 ^ a) 2, Nat.mul_assoc, Nat.pow_succ, Nat.mul_comm (2 ^ c) 2, Nat.mul_assoc] at h
      have := ih c b d (by omega); exact ⟨by omega, this.2⟩

def num : List Nat → Nat
  | [] => 0
  | a :: l => 2 ^ a * (2 * num l + 1)

theorem num_inj : ∀ l m : List Nat, num l = num m → l = m := by
  intro l
  induction l with
  | nil =>
    intro m h
    cases m with
    | nil => rfl
    | cons b m =>
      have : 0 < 2 ^ b * (2 * num m + 1) := Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)
      simp only [num] at h; omega
  | cons a l ih =>
    intro m h
    cases m with
    | nil =>
      have : 0 < 2 ^ a * (2 * num l + 1) := Nat.mul_pos (Nat.pow_pos (by omega)) (by omega)
      simp only [num] at h; omega
    | cons b m =>
      have q := two_ways a b (num l) (num m) h; rw [q.1, ih m q.2]

/-! ### A table, its rooms, and what its string tells -/

/-- Led from one drawing to another by steps of any kind, there and back. -/
inductive Led {X : Type} (step : X → X → Prop) : X → X → Prop
  | rest (x) : Led step x x
  | go {x y z} : Led step x y → step y z → Led step x z
  | back {x y z} : Led step x y → step z y → Led step x z

theorem Led.trans {X : Type} {step : X → X → Prop} {x y z : X} (p : Led step x y) (q : Led step y z) : Led step x z := by
  induction q with
  | rest => exact p
  | go _ s ih => exact .go ih s
  | back _ s ih => exact .back ih s

theorem Led.symm {X : Type} {step : X → X → Prop} {x y : X} (p : Led step x y) : Led step y x := by
  induction p with
  | rest => exact .rest _
  | go _ s ih => exact Led.trans (.back (.rest _) s) ih
  | back _ s ih => exact Led.trans (.go (.rest _) s) ih

/-- A table: its walls, and the steps it allows, none of which changes the side of a wall. -/
structure Table where
  walls : List (List Nat → Int)
  step : List Nat → List Nat → Prop
  keeps : ∀ a b, step a b → ∀ w ∈ walls, (w a).sign = (w b).sign

theorem side_kept (T : Table) (a b : List Nat) (h : Led T.step a b) : ∀ w ∈ T.walls, (w a).sign = (w b).sign := by
  intro w m
  induction h with
  | rest => rfl
  | go _ s ih => exact ih.trans (T.keeps _ _ s w m)
  | back _ s ih => exact ih.trans (T.keeps _ _ s w m).symm

/-- THIS TABLE IS ONE, and so is every other: one string for each thing, a drawing of it comes back, and on which side of
    each wall the thing lies can be read off its string. Nothing is assumed. -/
theorem encode (T : Table) : ∃ c : List Nat → Nat, (∀ a b, c a = c b ↔ Led T.step a b) ∧
    (∀ d, ∃ e, num e = c d ∧ Led T.step e d) ∧ ∀ w ∈ T.walls, ∃ read : Nat → Int, ∀ d, read (c d) = (w d).sign := by
  classical
  obtain ⟨c, back, one, _⟩ := one_string num (Led T.step) ⟨Led.rest, Led.symm, Led.trans⟩ num_inj
  refine ⟨c, one, back, fun w m => ?_⟩
  refine ⟨fun n => if h : ∃ d, c d = n then (w (Classical.choose h)).sign else 0, fun d => ?_⟩
  have h : ∃ e, c e = c d := ⟨d, rfl⟩
  simp only [h, dif_pos]
  exact side_kept T _ _ ((one _ _).1 (Classical.choose_spec h)) w m

/-! ### The walls of this table don't see how wide the place's atom is -/

abbrev P := Int × Int × Int
def far (p q : P) : Int := (p.1 - q.1) * (p.1 - q.1) + (p.2.1 - q.2.1) * (p.2.1 - q.2.1) + (p.2.2 - q.2.2) * (p.2.2 - q.2.2)
def vol (u v w : P) : Int :=
  u.1 * (v.2.1 * w.2.2 - v.2.2 * w.2.1) + u.2.1 * (v.2.2 * w.1 - v.1 * w.2.2) + u.2.2 * (v.1 * w.2.1 - v.2.1 * w.1)
def wider (k : Int) (p : P) : P := (k * p.1, k * p.2.1, k * p.2.2)

theorem far_wider (k : Int) (p q : P) : far (wider k p) (wider k q) = k * k * far p q := by
  simp only [far, wider, ← Int.mul_sub, Int.mul_add]
  have s : ∀ x : Int, k * x * (k * x) = k * k * (x * x) := fun x => by ac_rfl
  simp only [s]

/-- Joined or not: a wall at b hundredths of a width of n units, squared. Both sides grow alike. -/
theorem same_side (k n b : Int) (hk : 0 < k) (p q : P) :
    b * b * (k * n * (k * n)) < 10000 * far (wider k p) (wider k q) ↔ b * b * (n * n) < 10000 * far p q := by
  have e : b * b * (k * n * (k * n)) = k * k * (b * b * (n * n)) := by ac_rfl
  have f : 10000 * (k * k * far p q) = k * k * (10000 * far p q) := by ac_rfl
  rw [far_wider, e, f]
  exact Int.mul_lt_mul_left (Int.mul_pos hk hk)

theorem vol_wider (k : Int) (u v w : P) : vol (wider k u) (wider k v) (wider k w) = k * k * k * vol u v w := by
  simp only [vol, wider, Int.mul_add, Int.mul_sub]
  have s : ∀ x y z : Int, k * x * (k * y * (k * z)) = k * k * k * (x * (y * z)) := fun x y z => by ac_rfl
  simp only [s]

/-- The mirror turns the volume over, so nothing with a hand has its mirror image's hand. -/
theorem mirror (u v w : P) : vol (u.1, u.2.1, -u.2.2) (v.1, v.2.1, -v.2.2) (w.1, w.2.1, -w.2.2) = -vol u v w := by
  simp only [vol, Int.neg_mul, Int.mul_neg, Int.sub_eq_add_neg, Int.mul_add, Int.neg_neg]
  omega

/-- A corner of a ring of three, two others across: its ends don't lie in one plane with it, so the table lets it in. -/
theorem ring_of_three : vol (1, 1, 0) (1, -1, 0) (-1, 0, 1) ≠ 0 := by decide

#print axioms encode
#print axioms same_side
#print axioms vol_wider
#print axioms mirror
