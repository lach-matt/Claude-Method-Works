/- CHECK-KEEPER-1042: second reader's few lines (item 1042).  Core Lean, no library.  Whole numbers stand for amounts in any small unit. -/

def push (e H : Int → Int) (B : Int) : Int := B * H B - e B

/-- A weight of lines with a sudden step: plain light up to 1, and from there on every further line costs the same. -/
def stepE (B : Int) : Int := if B ≤ 1 then B * B else 2 * B - 1
def stepH (B : Int) : Int := if B ≤ 1 then 2 * B else 2
def step_push (B : Int) : Int := push stepE stepH B

/-- It bends upward everywhere, so it is a least state's law as KEEPER-1042 asks for. -/
theorem step_is_a_law (A B : Int) : stepE B + stepH B * (A - B) ≤ stepE A := by
  have sq : ∀ x y : Int, 2 * (x * y) ≤ x * x + y * y := by
    intro x y
    have k : 0 ≤ (x - y) * (x - y) := by
      rcases Int.le_total 0 (x - y) with p | n
      · exact Int.mul_nonneg p p
      · exact Int.mul_nonneg_of_nonpos_of_nonpos n n
    have d : (x - y) * (x - y) = x * x - y * x - (x * y - y * y) := by rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
    have c := Int.mul_comm x y
    omega
  have s := sq A B
  have a1 := sq A 1
  have m : 2 * B * (A - B) = 2 * (A * B) - 2 * (B * B) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc, Int.mul_comm B A]
  unfold stepE stepH
  by_cases hb : B ≤ 1 <;> by_cases ha : A ≤ 1 <;> simp only [hb, ha, if_true, if_false] <;> try omega
  -- B at most 1, A beyond it: (1 - B)(A - 1) and (1 - B)(1 - B) aren't below nought
  have p : 0 ≤ (1 - B) * (A - 1) := Int.mul_nonneg (by omega) (by omega)
  have q : (1 - B) * (A - 1) = A - 1 - (A * B - B) := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub B, Int.mul_one, Int.mul_comm B A]
  have r := sq B 1
  omega

/-- Yet denser lines don't push harder there: «never less hard» is exact, «the denser the harder» isn't. -/
theorem flat_past_the_step : step_push 1 = step_push 5 ∧ 0 < step_push 5 := by decide

/-- No net line, no current put in: the sum over space is the far end's share.  Only if that is nought, too, is there no field. -/
theorem no_field_if_far_is_quiet (l : List Nat) (far : Nat) (sum : l.sum = far) : far = 0 → ∀ x ∈ l, x = 0 := by
  intro z; rw [z] at sum
  induction l with
  | nil => intro x hx; cases hx
  | cons a t ih =>
    intro x hx; rw [List.sum_cons] at sum
    rcases List.mem_cons.mp hx with e | m
    · omega
    · exact ih (by omega) x m

/-- And with a field from far there is one, though nothing near makes it. -/
theorem far_feeds_it : ∃ (l : List Nat) (far : Nat), l.sum = far ∧ ¬ ∀ x ∈ l, x = 0 := ⟨[1], 1, rfl, by decide⟩

/-- Our plane's push by thickness: 6/l with like sides, 9/(2l) with 671's unlike ones (here in halves of 1/l: 12 and 9), so four thirds. -/
theorem like_sides (w like unlike : Int) (a : like = 12 * w) (b : unlike = 9 * w) : 3 * like = 4 * unlike := by omega

/-- Three givens, any one of which does for clause (K); each keeps its own name. -/
theorem one_of_three (loaded heavy thin tight thread stays : Prop) (a : loaded → heavy → thin → stays) (b : tight → stays)
    (c : thread → thin → stays) : (loaded ∧ heavy ∧ thin) ∨ tight ∨ (thread ∧ thin) → stays :=
  fun h => h.elim (fun x => a x.1 x.2.1 x.2.2) (fun y => y.elim b (fun z => c z.1 z.2))
