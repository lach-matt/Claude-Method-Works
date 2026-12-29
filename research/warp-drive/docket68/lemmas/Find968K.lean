/- Find968K.lean -- item 968, list K. Lean 4 core, nothing left open. Numbers are whole numbers; where a page speaks of
   halves or quarters the unit is named. -/

/-- L042. One new uncharged kind can't close the sums of a light of the count: x = 3 and x³ = 3 -/
theorem one_kind_never (x : Int) (h : x = 3) : x * x * x ≠ 3 := by subst h; decide

/-- L042. Two can't either -/
theorem two_kinds_never (x y : Int) (h : x + y = 3) : x * x * x + y * y * y ≠ 3 := by
  intro c
  have e : y = 3 - x := by omega
  subst e
  have i : x * x * x + (3 - x) * (3 - x) * (3 - x) = 9 * (x * x) - 27 * x + 27 := by grind
  rw [i] at c
  generalize x * x = t at c
  omega

/-- L042. Of three, as soon as one is a hand (1, in the turned count), all three are -/
theorem one_hand_forces_three (y z : Int) (h : 1 + y + z = 3) (c : 1 + y * y * y + z * z * z = 3) :
    y = 1 ∧ z = 1 := by
  have e : z = 2 - y := by omega
  subst e
  have i : 1 + y * y * y + (2 - y) * (2 - y) * (2 - y) = 6 * ((y - 1) * (y - 1)) + 3 := by grind
  rw [i] at c
  have s : (y - 1) * (y - 1) = 0 := by omega
  have t : y - 1 = 0 := by rcases Int.mul_eq_zero.mp s with a | a <;> exact a
  omega

/-- L042. With two hands and three further kinds, two of the three undo each other: the last one is the third hand -/
theorem two_hands_and_three (a b c : Int) (h : a + b + c = 1) (k : a * a * a + b * b * b + c * c * c = 1) :
    (a = -b ∧ c = 1) ∨ (b = -c ∧ a = 1) ∨ (c = -a ∧ b = 1) := by
  have e : c = 1 - a - b := by omega
  subst e
  have i : a * a * a + b * b * b + (1 - a - b) * (1 - a - b) * (1 - a - b)
      = 1 - 3 * ((a + b) * ((1 - a) * (1 - b))) := by grind
  rw [i] at k
  have s : (a + b) * ((1 - a) * (1 - b)) = 0 := by omega
  rcases Int.mul_eq_zero.mp s with u | u
  · left; omega
  · rcases Int.mul_eq_zero.mp u with v | v
    · right; left; omega
    · right; right; omega

/-- L042. Two like sides pay twice the same whole number; our plane is short by three -/
theorem like_sides_cannot_pay (k : Int) : k + k ≠ 3 := by omega

/-- L138. A count left over in steps of n lets our neutrinos be their own opposites just when n goes into two -/
theorem steps_that_bar (n : Nat) (h : 3 ≤ n) : 2 % n ≠ 0 := by
  rw [Nat.mod_eq_of_lt (by omega)]; decide

/-- L141, in halves. The electron's kind takes +1; if the muon's neutrino keeps no charge, the tau's has −1 -/
theorem who_pays_is_fixed (e m t : Int) (he : e = 1) (s : e + m + t = 0) (free : m = 0) : t = -1 := by omega

/-- A thing: charge in quarters, how many half-turn kinds it is made of, how many heavies -/
structure Thing where
  q : Int
  f : Int
  b : Int

/-- L044, L140. The sign that charge, spin and heavies make by themselves, in quarters: 4Q + 2F + 2B, modulo 4 -/
def mark (x : Thing) : Int := x.q + 2 * x.f + 2 * x.b

def total : List Thing → Int
  | [] => 0
  | x :: r => mark x + total r

/-- What is light at a(n): electron −½, its neutrino +½ and their opposites, light itself; proton and neutron -/
abbrev plain (x : Thing) : Prop := mark x % 4 = 0

example : plain ⟨-2, 1, 0⟩ := by decide      -- the electron there
example : plain ⟨2, -1, 0⟩ := by decide      -- its opposite
example : plain ⟨2, 1, 0⟩ := by decide       -- its neutrino
example : plain ⟨0, 0, 0⟩ := by decide       -- light
example : plain ⟨4, 1, 1⟩ := by decide       -- the proton
example : plain ⟨0, 1, 1⟩ := by decide       -- the neutron
example : plain ⟨-2, 1, 0⟩ := by decide      -- the half of −½: not told apart from an electron
example : plain ⟨-6, 1, 0⟩ := by decide      -- a piece of −3/2: nor that
example : ¬ plain ⟨-1, 1, 0⟩ := by decide    -- a piece of −¼: marked

theorem plain_adds (l : List Thing) (h : ∀ x ∈ l, plain x) : total l % 4 = 0 := by
  induction l with
  | nil => rfl
  | cons x r ih =>
    have a : mark x % 4 = 0 := h x (by simp)
    have b := ih (fun y hy => h y (by simp [hy]))
    show (mark x + total r) % 4 = 0
    omega

/-- One or two pieces of −¼, beside any nucleus, never become plain things only -/
theorem quarters_stay (k : Int) (nuc out : List Thing) (hk : k = 1 ∨ k = 2)
    (hn : ∀ x ∈ nuc, plain x) (ho : ∀ x ∈ out, plain x) :
    k * mark ⟨-1, 1, 0⟩ + total nuc ≠ total out := by
  have a := plain_adds nuc hn
  have b := plain_adds out ho
  have m : mark ⟨-1, 1, 0⟩ = 1 := by decide
  rw [m]
  rcases hk with r | r <;> subst r <;> omega

/-- In general: a single piece that leaves a half has a half-odd charge q = (2n+1)/2, and then it bears no mark -/
theorem one_piece_is_never_marked (n : Int) : (2 * (2 * n + 1) + 2 * 1 + 2 * 0) % 4 = 0 := by omega

/-- L040. A hole of k states can't keep k + 1 counts apart -/
theorem holes_forget : ∀ (k : Nat) (f : Nat → Nat), (∀ i, i ≤ k → f i < k) → ∃ i j, i < j ∧ j ≤ k ∧ f i = f j := by
  intro k
  induction k with
  | zero => intro f h; exact absurd (h 0 (Nat.le_refl 0)) (Nat.not_lt_zero _)
  | succ k ih =>
    intro f h
    by_cases c : ∃ i, i ≤ k ∧ f i = f (k + 1)
    · obtain ⟨i, hi, e⟩ := c
      exact ⟨i, k + 1, by omega, Nat.le_refl _, e⟩
    · have d : ∀ i, i ≤ k → f i ≠ f (k + 1) := fun i hi e => c ⟨i, hi, e⟩
      -- take the last value out of the list
      let g : Nat → Nat := fun i => if f i < f (k + 1) then f i else f i - 1
      have last := h (k + 1) (Nat.le_refl _)
      have hg : ∀ i, i ≤ k → g i < k := by
        intro i hi
        have a := h i (by omega)
        have b := d i hi
        show (if f i < f (k + 1) then f i else f i - 1) < k
        split <;> omega
      obtain ⟨i, j, hij, hj, e⟩ := ih g hg
      refine ⟨i, j, hij, by omega, ?_⟩
      have a := d i (by omega)
      have b := d j hj
      have e' : (if f i < f (k + 1) then f i else f i - 1) = (if f j < f (k + 1) then f j else f j - 1) := e
      split at e' <;> split at e' <;> omega

#print axioms two_hands_and_three
#print axioms quarters_stay
#print axioms holes_forget
