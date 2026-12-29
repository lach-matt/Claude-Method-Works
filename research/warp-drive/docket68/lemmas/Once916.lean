/-
Once916.lean -- item 916, ONCE: what a law that runs both ways says of rest.  Lean 4 core only.
Nothing here knows gravity; each step says what it takes.
-/
namespace Once916
universe u v

/-! ### 1. Rest once, rest always -/
section Once
variable {S : Type u}

/-- the law, n moments on -/
def run (step : S → S) : Nat → S → S
  | 0, x => x
  | n + 1, x => run step n (step x)

theorem run_out (step : S → S) (n : Nat) (x : S) : run step (n + 1) x = step (run step n x) := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih => exact ih (step x)

/-- at rest: the law leaves it as it is -/
def Rest (step : S → S) (x : S) : Prop := step x = x

/-- forward: at rest now, the same for ever.  Any law that leaves no choice. -/
theorem rest_stays (step : S → S) (x : S) (h : Rest step x) (n : Nat) : run step n x = x := by
  induction n with
  | zero => rfl
  | succ n ih => rw [run_out, ih]; exact h

/-- backward: at rest at some later moment, then at rest already now.  It takes a law that keeps the past:
two unlike moments never lead on into one. -/
theorem rest_before (step : S → S) (keeps : ∀ a b, step a = step b → a = b) (n : Nat) (x : S)
    (h : Rest step (run step n x)) : Rest step x := by
  induction n generalizing x with
  | zero => exact h
  | succ n ih => exact keeps _ _ (ih (step x) h)

/-- ours: what moves now is never at rest later, and never was. -/
theorem never_later (step : S → S) (keeps : ∀ a b, step a = step b → a = b) (x : S) (moves : ¬ Rest step x)
    (n : Nat) : ¬ Rest step (run step n x) := fun h => moves (rest_before step keeps n x h)

theorem never_before (step : S → S) (x y : S) (moves : ¬ Rest step x) (n : Nat) (was : run step n y = x) :
    ¬ Rest step y := fun h => moves (by rw [← was, rest_stays step y h n]; exact h)

/-- the same with time that needn't come in steps: any times that add, with a way back -/
theorem once {T : Type v} (add : T → T → T) (neg : T → T) (zero : T) (go : T → S → S)
    (go0 : ∀ x, go zero x = x) (goadd : ∀ s t x, go (add s t) x = go s (go t x))
    (comm : ∀ s t, add s t = add t s) (back : ∀ s, add (neg s) s = zero)
    (s : T) (x : S) (h : ∀ t, go t (go s x) = go s x) : ∀ t, go t x = x := by
  intro t
  have e : go s (go t x) = go s x := by rw [← goadd, comm, goadd]; exact h t
  have b : ∀ y, go (neg s) (go s y) = y := fun y => by rw [← goadd, back, go0]
  rw [← b (go t x), e, b]

/-- a law that drops the past: all comes to rest, though it moved.  So the way back is needed. -/
theorem a_leak_ends_it : ∃ (step : Bool → Bool) (x : Bool), ¬ Rest step x ∧ Rest step (step x) :=
  ⟨fun _ => true, false, by unfold Rest; decide, by unfold Rest; decide⟩

/-- a ball at the top of its flight: height now as a moment ago, and yet not at rest -/
theorem speed_nought_is_no_rest : ∃ s : Int × Int, s.1 = s.2 ∧
    ¬ Rest (fun s : Int × Int => (s.2, 2 * s.2 - s.1 - 1)) s :=
  ⟨(5, 5), rfl, by unfold Rest; decide⟩

/-- what is kept, and isn't what rest has, keeps rest out for good; no way back is asked -/
theorem kept_keeps_out {E : Type v} (step : S → S) (e : S → E) (kept : ∀ x, e (step x) = e x) (x : S)
    (more : ∀ y, Rest step y → e y ≠ e x) (n : Nat) : ¬ Rest step (run step n x) := by
  have k : ∀ n x, e (run step n x) = e x := by
    intro n
    induction n with
    | zero => intro x; rfl
    | succ n ih => intro x; exact (ih (step x)).trans (kept x)
  exact fun h => more _ h (k n x)
end Once

/-! ### 2. Pieces -/
section Piece
variable {S : Type u}

/-- a piece at rest stays so till news has come in, one spot a moment -/
theorem piece (f : S → S → S → S) (r : S) (restful : f r r r = r) (w : Nat → Int → S)
    (law : ∀ t x, w (t + 1) x = f (w t (x - 1)) (w t x) (w t (x + 1))) (a b : Int)
    (start : ∀ x, a ≤ x → x ≤ b → w 0 x = r) :
    ∀ (t : Nat) (x : Int), a + t ≤ x → x ≤ b - t → w t x = r := by
  intro t
  induction t with
  | zero => intro x h1 h2; exact start x (by omega) (by omega)
  | succ t ih =>
    intro x h1 h2
    rw [law, ih (x - 1) (by omega) (by omega), ih x (by omega) (by omega), ih (x + 1) (by omega) (by omega), restful]

/-- waves on a line of spots, every neighbour tied (A x is not nought): two neighbour spots at height nought at all
times, then all spots beyond them are, at all times.  No piece lies at rest for good while waves run. -/
theorem for_good (w : Int → Nat → Int) (A B C : Nat → Int) (tied : ∀ x, A x ≠ 0)
    (law : ∀ t x, w (t + 1) (x + 1) + w (t - 1) (x + 1) = A x * w t (x + 2) + B x * w t x + C x * w t (x + 1))
    (h0 : ∀ t, w t 0 = 0) (h1 : ∀ t, w t 1 = 0) : ∀ x t, w t x = 0 := by
  have both : ∀ x, (∀ t, w t x = 0) ∧ (∀ t, w t (x + 1) = 0) := by
    intro x
    induction x with
    | zero => exact ⟨h0, h1⟩
    | succ x ih =>
      refine ⟨ih.2, fun t => ?_⟩
      have l := law t x
      rw [ih.2, ih.2, ih.2, ih.1] at l
      simp only [Int.mul_zero, Int.add_zero] at l
      exact (Int.mul_eq_zero.mp l.symm).resolve_left (tied x)
  exact fun x => (both x).1
end Piece

/-! ### 3. A closed whole: one sum -/
/-- N: how fast clocks run at each spot, never nought; s: weight and push there; c: minus twice the constant.  In a
closed bulk at rest the sum of N (s + c) is nought.  With s nowhere below nought and c over nought it can't be. -/
def total : List (Int × Int) → Int → Int
  | [], _ => 0
  | (n, s) :: l, c => n * (s + c) + total l c

theorem total_nonneg (l : List (Int × Int)) (c : Int) (hc : 0 < c) (h : ∀ q ∈ l, 0 < q.1 ∧ 0 ≤ q.2) :
    0 ≤ total l c := by
  induction l with
  | nil => simp [total]
  | cons q l ih =>
    have hq := h q (by simp)
    have := ih (fun r hr => h r (by simp [hr]))
    have : 0 < q.1 * (q.2 + c) := Int.mul_pos hq.1 (by omega)
    simp only [total]; omega

theorem closed_never_rests (q : Int × Int) (l : List (Int × Int)) (c : Int) (hc : 0 < c)
    (h : ∀ r ∈ q :: l, 0 < r.1 ∧ 0 ≤ r.2) : total (q :: l) c ≠ 0 := by
  have hq := h q (by simp)
  have h1 := total_nonneg l c hc (fun r hr => h r (by simp [hr]))
  have h2 : 0 < q.1 * (q.2 + c) := Int.mul_pos hq.1 (by omega)
  simp only [total]; omega

end Once916
