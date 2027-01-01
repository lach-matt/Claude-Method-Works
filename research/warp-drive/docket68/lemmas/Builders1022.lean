/- Item 1022: what builds the body at position n, beside light? Lean 4, core only.
   I: READMEs (lists); L: lights; P: the list as matter; M: what n has; B: bodies. -/
namespace Builders1022

/-- TAKER out of three parts: WRITES (the light leaves its list in matter), GROWS (one and the same stock grows by that
    list into the list's own body), GENTLE (what is left of the light leaves the body as it is). -/
theorem parts_make_taker {I L P M B : Type} (name : B → I) (light : I → L) (stock : M)
    (list : I → P) (write : L → P) (grow : P → M → B) (rest : L → B → B)
    (writes : ∀ s, write (light s) = list s) (grows : ∀ s, name (grow (list s) stock) = s)
    (gentle : ∀ s b, rest (light s) b = b) :
    ∀ s, name (rest (light s) (grow (write (light s)) stock)) = s :=
  fun s => by rw [gentle, writes, grows]

/-- None of the three can be left out: in each world two hold, one fails, and some README doesn't come out. -/
theorem writes_is_needed : ∃ (write : Bool → Bool) (grow : Bool → Bool) (rest : Bool → Bool → Bool),
    (∀ s, grow s = s) ∧ (∀ s b, rest s b = b) ∧ ∃ s, rest s (grow (write s)) ≠ s :=
  ⟨fun _ => true, fun p => p, fun _ b => b, by decide, by decide, false, by decide⟩

theorem grows_is_needed : ∃ (write : Bool → Bool) (grow : Bool → Bool) (rest : Bool → Bool → Bool),
    (∀ s, write s = s) ∧ (∀ s b, rest s b = b) ∧ ∃ s, rest s (grow (write s)) ≠ s :=
  ⟨fun l => l, fun _ => true, fun _ b => b, by decide, by decide, false, by decide⟩

theorem gentle_is_needed : ∃ (write : Bool → Bool) (grow : Bool → Bool) (rest : Bool → Bool → Bool),
    (∀ s, write s = s) ∧ (∀ s, grow s = s) ∧ ∃ s, rest s (grow (write s)) ≠ s :=
  ⟨fun l => l, fun p => p, fun _ _ => true, by decide, by decide, false, by decide⟩

/-- But TAKER doesn't give the three: here each README comes out as its own body with nothing written in matter (second
    reader). -/
theorem taker_without_writes : ∃ (turn : Bool → Bool) (write : Bool → Bool), (∀ s, turn s = s) ∧
    (∀ s s', write s = write s') ∧ ¬ (∀ s, write s = s) :=
  ⟨fun l => l, fun _ => true, by decide, by decide, by decide⟩

/-- A push that is the same for two READMEs, on a stock that is the same for both, ends alike for both, whatever it
    does. (A push on the Higgs field that is alike all over the room; a fall into the lowest shape; a "go".) -/
theorem alike_in_alike_out {I A M B : Type} (push : I → A) (stock : I → M) (law : A → M → B) (s s' : I)
    (hp : push s = push s') (hm : stock s = stock s') : law (push s) (stock s) = law (push s') (stock s') := by
  rw [hp, hm]

/-- So where each README comes out as its own body, the push or the stock has to differ for any two of them. -/
theorem something_differs {I A M B : Type} (name : B → I) (push : I → A) (stock : I → M) (law : A → M → B)
    (own : ∀ s, name (law (push s) (stock s)) = s) (s s' : I) (ne : s ≠ s') :
    push s ≠ push s' ∨ stock s ≠ stock s' := by
  refine Classical.byContradiction fun h => ne ?_
  have h1 : push s = push s' := Classical.byContradiction fun c => h (Or.inl c)
  have h2 : stock s = stock s' := Classical.byContradiction fun c => h (Or.inr c)
  have e := own s
  rw [h1, h2, own s'] at e
  exact e.symm

/-- Quanta that each end with as many of our kind as of the opposite: so does any number of them. -/
theorem quanta_end_even (ends : List (Nat × Nat)) (each : ∀ e ∈ ends, e.1 = e.2) :
    (ends.map (·.1)).sum = (ends.map (·.2)).sum := by
  induction ends with
  | nil => rfl
  | cons e t ih =>
    have h1 := each e (by simp)
    have h2 := ih (fun x hx => each x (by simp [hx]))
    simp only [List.map_cons, List.sum_cons]; omega

/-- Where the Higgs field is off the weak force turns the count by threes: k turns make 3k protons and neutrons and 3k
    electrons and neutrinos. A body of b protons and neutrons with z electrons then leaves b - z neutrinos over, one
    for each of its neutrons, and no opposite body. -/
theorem turned_by_threes (k b z nu : Int) (heavy : 3 * k = b) (light : 3 * k = z + nu) : nu = b - z := by omega

/-- A list grown row by row, each place set by the two beneath it: one rule, one stock, no builder. -/
def step : List Bool → List Bool
  | a :: b :: t => (a != b) :: step (b :: t)
  | _ => []
def grown : Nat → List Bool → List (List Bool)
  | 0, l => [l]
  | n + 1, l => l :: grown n (step l)

/-- Any two lists grow into unlike bodies, however long they are. -/
theorem each_list_its_own (n : Nat) (l l' : List Bool) (h : grown n l = grown n l') : l = l' := by
  cases n with
  | zero => simpa [grown] using h
  | succ n => simp only [grown, List.cons.injEq] at h; exact h.1

/-- What a push of energy E can make in quanta of m apiece is E/m of them at the most. -/
theorem no_more_quanta (E m k : Nat) (hm : 0 < m) (paid : k * m ≤ E) : k ≤ E / m :=
  (Nat.le_div_iff_mul_le hm).2 paid

end Builders1022
