/- Item 1027: the fitting of many clocks, as a small theorem (core Lean, no library).
   X: the states of the whole. F: grain 1 goes one beat on. G: grain 2 goes one beat on. -/

def iter {X : Type} (F : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => F (iter F n x)

/-- A wave with two clocks, from the start x. -/
def TwoClockWave {X : Type} (F G : X → X) (x : X) (φ : Nat → Nat → X) : Prop :=
  φ 0 0 = x ∧ (∀ m n, φ (m+1) n = F (φ m n)) ∧ (∀ m n, φ m (n+1) = G (φ m n))

theorem past_one {X : Type} (F G : X → X) (h : ∀ x, F (G x) = G (F x)) :
    ∀ m x, G (iter F m x) = iter F m (G x)
  | 0, _ => rfl
  | m+1, x => by simp only [iter]; rw [← h, past_one F G h m x]

/-- Every start has a wave with two clocks just if the order of the two beats doesn't count. -/
theorem fit_iff {X : Type} (F G : X → X) :
    (∀ x, ∃ φ, TwoClockWave F G x φ) ↔ ∀ x, F (G x) = G (F x) := by
  constructor
  · intro h x
    obtain ⟨φ, h0, h1, h2⟩ := h x
    have a : φ 1 1 = F (G x) := by rw [h1 0 1, h2 0 0, h0]
    have b : φ 1 1 = G (F x) := by rw [h2 1 0, h1 0 0, h0]
    rw [← a, b]
  · intro h x
    refine ⟨fun m n => iter F m (iter G n x), rfl, fun _ _ => rfl, fun m n => ?_⟩
    show iter F m (G (iter G n x)) = G (iter F m (iter G n x))
    rw [past_one F G h]

/-- The wave is the only one. -/
theorem one_wave {X : Type} (F G : X → X) (x : X) (φ ψ : Nat → Nat → X)
    (a : TwoClockWave F G x φ) (b : TwoClockWave F G x ψ) : ∀ m n, φ m n = ψ m n := by
  intro m n
  induction m with
  | zero =>
    induction n with
    | zero => rw [a.1, b.1]
    | succ n ih => rw [a.2.2, b.2.2, ih]
  | succ m ih => rw [a.2.1, b.2.1, ih]

/-- Run a list of beats: true is a beat of grain 1, false one of grain 2. -/
def run {X : Type} (F G : X → X) : List Bool → X → X
  | [], x => x
  | true :: w, x => F (run F G w x)
  | false :: w, x => G (run F G w x)

def ones : List Bool → Nat
  | [] => 0
  | true :: w => ones w + 1
  | false :: w => ones w

def noughts : List Bool → Nat
  | [] => 0
  | true :: w => noughts w
  | false :: w => noughts w + 1

/-- However the beats are dealt out, only how many each grain has had counts. -/
theorem any_order {X : Type} (F G : X → X) (h : ∀ x, F (G x) = G (F x)) :
    ∀ w x, run F G w x = iter F (ones w) (iter G (noughts w) x)
  | [], _ => rfl
  | true :: w, x => by simp only [run, ones, noughts, iter]; rw [any_order F G h w x]
  | false :: w, x => by
      simp only [run, ones, noughts, iter]; rw [any_order F G h w x, past_one F G h]

/-- Beats that each touch their own grain only always fit. -/
theorem own_beats_fit {A B : Type} (f : A → A) (g : B → B) (p : A × B) :
    (fun q : A × B => (f q.1, q.2)) ((fun q : A × B => (q.1, g q.2)) p)
      = (fun q : A × B => (q.1, g q.2)) ((fun q : A × B => (f q.1, q.2)) p) := rfl

/-- Moments of two grains, earlier in both. -/
def before (p q : Nat × Nat) : Prop := p.1 ≤ q.1 ∧ p.2 ≤ q.2

/-- Each grain's own moments lie in a row. -/
theorem own_moments_in_a_row (k : Nat) (a b : Nat) : before (a, k) (b, k) ∨ before (b, k) (a, k) := by
  rcases Nat.le_total a b with h | h
  · exact Or.inl ⟨h, Nat.le_refl k⟩
  · exact Or.inr ⟨h, Nat.le_refl k⟩

/-- Pairs of moments, one of each, don't: of (1, 0) and (0, 1) neither is earlier in both. It says nothing of which of
    two far things comes first. -/
theorem no_row_for_both : ¬ before (1, 0) (0, 1) ∧ ¬ before (0, 1) (1, 0) := by
  constructor
  · intro h; exact absurd h.1 (by decide)
  · intro h; exact absurd h.2 (by decide)

/-- A world with one now for all in which two grains' beats can be swapped all the same (second reader): that they fit
    shows that no common now is needed, and not that there is none. -/
theorem fits_with_a_now_for_all : ∃ (now : Nat × Bool → Nat) (f g : Nat × Bool → Nat × Bool),
    (∀ d e, now d ≤ now e ∨ now e ≤ now d) ∧
    (∀ e, now (f e) = now e + 1 ∧ now (g e) = now e + 1 ∧ f (g e) = g (f e)) :=
  ⟨fun e => e.1, fun e => (e.1 + 1, e.2), fun e => (e.1 + 1, e.2), fun d e => Nat.le_total d.1 e.1,
    fun _ => ⟨rfl, rfl, rfl⟩⟩

#print axioms fit_iff
#print axioms any_order
