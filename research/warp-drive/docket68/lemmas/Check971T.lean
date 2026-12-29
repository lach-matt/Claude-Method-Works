/- Item 971, second reader of T. Lean 4 core only; no gaps, no axioms of mine.
  1 four_sayings, each_three_fit : "all comes out by a white face", "that face is n's", "all is back here", "nothing
  twice"
  2 like_to_like   : a rule blind to how both end clocks are set joins like weights only; no count is used
  3 alone_gives_cone, cone_is_less : 'the shape alone, straight' gives gravity's one cone; one cone doesn't give it back
  4 parts_28       : 28 parts that push are the parts of eight directions, no others under 21
  5 each_time_gives_quantum : L293 with L294 leaves no plain gravity
  6 total_never_stops, a_lane_that_ends : a rule with a next place for each place never stops; one without does
  7 top_to_top     : heat's second law, for every start, sends the one best state to itself: so the glow -/
namespace Check971T

/-- where the content ends up: g, back here as glow; w, out white here; n, out white at n -/
structure End where (g w n : Bool)
def T (s : End) := s.w || s.n
def A (s : End) := !s.w
def K (s : End) := s.g || s.w
def D (s : End) := !(s.g && s.w) && !(s.g && s.n) && !(s.w && s.n)
theorem four_sayings (s : End) (t : T s = true) (a : A s = true) (k : K s = true) (d : D s = true) : False := by
  rcases s with ⟨g, w, n⟩; cases g <;> cases w <;> cases n <;> simp_all [T, A, K, D]
theorem each_three_fit : (∃ s, T s = true ∧ K s = true ∧ D s = true) ∧ (∃ s, T s = true ∧ A s = true ∧ D s = true) ∧
    (∃ s, T s = true ∧ A s = true ∧ K s = true) ∧ (∃ s, A s = true ∧ K s = true ∧ D s = true) :=
  ⟨⟨⟨false, true, false⟩, rfl, rfl, rfl⟩, ⟨⟨false, false, true⟩, rfl, rfl, rfl⟩, ⟨⟨true, false, true⟩, rfl, rfl, rfl⟩,
   ⟨⟨true, false, false⟩, rfl, rfl, rfl⟩⟩

theorem like_to_like (u a b : Int) (joins : u ≠ 0) (blind : u * a = u * b) : a = b := by
  have h : u * (a - b) = 0 := by rw [Int.mul_sub, blind]; omega
  cases Int.mul_eq_zero.mp h with
  | inl h => exact absurd h joins
  | inr h => omega

/-- worlds: 0 his law; 1 a further term; 2 a second light field in gravity; 3 a mark of rest with all paces set alike -/
def alone (w : Fin 4) : Bool := w == 0 || w == 1
def straight (w : Fin 4) : Bool := w != 1
def cone (w : Fin 4) : Bool := w != 1
theorem alone_gives_cone : ∀ w, alone w = true ∧ straight w = true → cone w = true := by decide
theorem cone_is_less : ¬ (∀ w, cone w = true → alone w = true ∧ straight w = true) := by decide

theorem parts_28 : ∀ d : Fin 21, d.val * (d.val - 1) / 2 = 28 ↔ d.val = 8 := by decide

theorem each_time_gives_quantum (Q J A X E : Prop) (either_or : ¬ Q → J ∨ A ∨ X) (each : E → ¬ J ∧ ¬ A ∧ ¬ X)
    (e : E) : Q := by
  by_cases q : Q
  · exact q
  · obtain ⟨j, a, x⟩ := each e
    rcases either_or q with h | h | h
    · exact absurd h j
    · exact absurd h a
    · exact absurd h x

def run {S : Type} (step : S → Option S) : Nat → Option S → Option S
  | 0, x => x
  | n+1, x => run step n (x.bind step)
theorem total_never_stops {S : Type} (step : S → S) : ∀ n (x : S), ∃ y, run (fun s => some (step s)) n (some x)
    = some y := by
  intro n; induction n with
  | zero => intro x; exact ⟨x, rfl⟩
  | succ n ih => intro x; exact ih (step x)
def lane : Fin 3 → Option (Fin 3) := fun i => match i with | 0 => some 1 | 1 => some 2 | 2 => none
theorem a_lane_that_ends : run lane 3 (some 0) = none := by decide

theorem top_to_top (h : Nat → Int) (t : Nat) (only : ∀ n, n ≠ t → h n < h t) (f : Nat → Nat) (law : ∀ n, h n ≤ h (f n)) :
    f t = t := by
  by_cases e : f t = t
  · exact e
  · have a := only _ e; have b := law t; omega

#print axioms four_sayings
#print axioms like_to_like
#print axioms each_time_gives_quantum
#print axioms total_never_stops
#print axioms top_to_top
end Check971T
