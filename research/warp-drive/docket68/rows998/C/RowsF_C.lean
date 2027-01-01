/- RowsF_C: the short, discrete claims of 33 rows (part C), premises as hypotheses. Lean 4, core only.
   A README is a name of any sort; weights, bits and lines are whole numbers. -/
namespace RowsF_C

/-! R1, R2, RECON, ENCODE: the README as the name of a geometry. -/

/-- Any kind of whole number that there is at all has a least one. -/
theorem least (P : Nat → Prop) (n : Nat) (h : P n) : ∃ k, P k ∧ ∀ m, P m → k ≤ m := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases g : ∃ m, m < n ∧ P m
    · obtain ⟨m, l, pm⟩ := g; exact ih m l pm
    · exact ⟨n, h, fun m pm => Nat.le_of_not_lt fun l => g ⟨m, l, pm⟩⟩

/-- ENCODE. `same` is "one can be led into the other with every wall of the table kept"; `reads` says which drawing a
    string tells. Strict walls give every thing a drawing that some string tells (`play`). Then one fixed code names
    every thing: its string gives the thing back, and two strings are alike just when the table tells nothing apart. -/
theorem encode {D : Type} (same : D → D → Prop) (eqv : Equivalence same) (reads : Nat → Option D)
    (play : ∀ d, ∃ n e, reads n = some e ∧ same e d) :
    ∃ name : D → Nat, (∀ d, ∃ e, reads (name d) = some e ∧ same e d) ∧ ∀ a b, name a = name b ↔ same a b := by
  have h : ∀ d, ∃ k, (∃ e, reads k = some e ∧ same e d) ∧
      ∀ m, (∃ e, reads m = some e ∧ same e d) → k ≤ m := fun d => by
    obtain ⟨n, e, r⟩ := play d; exact least _ n ⟨e, r⟩
  refine ⟨fun d => Classical.choose (h d), fun d => (Classical.choose_spec (h d)).1, fun a b => ⟨fun q => ?_, fun s => ?_⟩⟩
  · obtain ⟨e, r, s⟩ := (Classical.choose_spec (h a)).1
    obtain ⟨f, r', s'⟩ := (Classical.choose_spec (h b)).1
    have q' : Classical.choose (h a) = Classical.choose (h b) := q
    rw [q', r'] at r
    cases r
    exact eqv.trans (eqv.symm s) s'
  · apply Nat.le_antisymm
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h b)).1
      exact (Classical.choose_spec (h a)).2 _ ⟨e, r, eqv.trans s' (eqv.symm s)⟩
    · obtain ⟨e, r, s'⟩ := (Classical.choose_spec (h a)).1
      exact (Classical.choose_spec (h b)).2 _ ⟨e, r, eqv.trans s' s⟩

/-- R1 and R2 are one definition told twice: a body at n is an exact copy of the object just when it is a
    reconstruction of the object's README. -/
theorem copy_iff_reconstruction {Obj : Type} (same : Obj → Obj → Prop) (name : Obj → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (o body : Obj) : same body o ↔ name body = name o := (code body o).symm

/-- R1, "only one" (M's 145): whatever two reconstructions of one README there are, they have one geometry. -/
theorem one_reconstruction {Obj : Type} (same : Obj → Obj → Prop) (name : Obj → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (readme : Nat) (b b' : Obj) (h : name b = readme) (h' : name b' = readme) :
    same b b' := (code b b').1 (h.trans h'.symm)

/-! R3: a count that never falls keeps its value on an unbroken stretch, ours in it. -/
theorem window (levels : Nat → Nat) (rises : ∀ m m', m ≤ m' → levels m ≤ levels m') (lo ours hi m : Nat)
    (a : levels lo = levels ours) (b : levels hi = levels ours) (h : lo ≤ m) (h' : m ≤ hi) : levels m = levels ours := by
  have := rises lo m h; have := rises m hi h'; omega

/-! R5. -/

/-- The general sentence. At one and the same place (`blank`) where every README's light turns into its own body
    (`taker`): each body comes; no two lights are alike; and whatever is made of what is there beforehand is the same
    for every README, so nothing that tells one body from another has begun. -/
theorem row_R5 {I L M B X : Type} (light : I → L) (before : I → M) (blank : ∀ i j, before i = before j) (own : I → B)
    (unlike : ∀ i j, own i = own j → i = j) (turn : L → M → B) (taker : ∀ i, turn (light i) (before i) = own i) :
    (∀ i, turn (light i) (before i) = own i) ∧ (∀ i j, light i = light j → i = j) ∧
    ∀ early : M → X, ∀ i j, early (before i) = early (before j) :=
  ⟨taker, fun i j h => unlike i j (by rw [← taker i, ← taker j, h, blank i j]), fun early i j => by rw [blank i j]⟩

/-! M1P2xs, M1P2x: what doesn't hang on time is its own run backward. -/
theorem run_backward {X : Type} (shape : Int → X) (still : ∀ t t', shape t = shape t') :
    (fun t => shape (-t)) = shape := funext fun t => still (-t) t

/-! FARs, FAR. -/

/-- Outside the face of a round empty hole, in five directions: R^2 - r^2 is above nought; four directions: R - r. -/
theorem lets_out_hole (r R : Nat) (h : r < R) : 0 < R * R - r * r ∧ 0 < R - r := by
  have : r * r < R * R := Nat.mul_self_lt_mul_self h
  omega

/-- On an even bend the plane's push and the bend's pull leave just what flat space has: 3 (l + w) - 3 w = 3 l. -/
theorem lets_out_bend (l w : Int) (h : 0 < l) : 3 * (l + w) - 3 * w = 3 * l ∧ 0 < 3 * (l + w) - 3 * w := by omega

/-- In a growing sky: with the two edges a < b, r L^2 f(r) = (r - a)(b - r)(r + a + b), above nought between them. -/
theorem lets_out_sky (a b r : Int) (ha : 0 < a) (h : a < r) (h' : r < b) : 0 < (r - a) * (b - r) * (r + a + b) :=
  Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)

theorem sky_factors (a b r : Int) :
    (r - a) * (b - r) * (r + a + b) = (a * a + a * b + b * b) * r - a * b * (a + b) - r * r * r := by grind

/-! WRITEs, WRITE, CLOSEs, CLOSE. -/

/-- The face's bits and the bits outside never fall together (`law`). If the face keeps its size, as many go out as come
    in; and what goes out is bounded by the glow's rate, so the time is at least bits over rate. -/
theorem as_many_out (face face' inn out rate time : Nat) (law : face + inn ≤ face' + out) (keeps : face' = face)
    (glow : out ≤ rate * time) : inn ≤ out ∧ inn ≤ rate * time := by omega

/-- Lines: no pole goes through the far skin, so lines on the hole and poles outside it add up to the same. When the hole
    is gone as many poles are left; and a hole born where there were none has none while no pole has gone in or out. -/
theorem closing_leaves_poles (net hole poles : Int) (kept : hole + poles = net) (gone : hole = 0) : poles = net := by omega
theorem born_with_none (hole poles : Int) (kept : hole + poles = 0) (no_pole : poles = 0) : hole = 0 := by omega

/-! RL. -/

/-- If nothing is lost (`noloss`) and nothing of the hole is left over (`over`: its last state is one and the same), then
    all of the README is out: the outside alone tells every README from every other. -/
theorem out_in_the_end {I H O : Type} (last : I → H × O) (noloss : ∀ i j, last i = last j → i = j)
    (over : ∀ i j, (last i).1 = (last j).1) : ∀ i j, (last i).2 = (last j).2 → i = j :=
  fun i j h => noloss i j (Prod.ext (over i j) h)

/-- The outside is n's sky and ours. By itself n's may tell nothing, and the row doesn't say that it does. -/
theorem out_isnt_all_at_n : ∃ last : Bool → Unit × (Bool × Bool),
    (∀ i j, last i = last j → i = j) ∧ ∀ i j, (last i).2.1 = (last j).2.1 :=
  ⟨fun i => ((), (true, i)), by decide, by decide⟩

/-! SOURCE: two labels are told apart without fail just when their records have nothing in common. -/
theorem told_apart_iff {X : Type} (p q : X → Prop) :
    (∃ test : X → Prop, (∀ x, p x → test x) ∧ ∀ x, q x → ¬ test x) ↔ ∀ x, ¬ (p x ∧ q x) :=
  ⟨fun ⟨_, a, b⟩ x h => b x h.2 (a x h.1), fun h => ⟨p, fun _ k => k, fun x k k' => h x ⟨k', k⟩⟩⟩

/-! The theorem's own statement: its discrete core, each premise a hypothesis. -/

/-- `gather`: the README's light gets within the hole's width (the open step). `arrival`: then there is a hole with room
    for it (LAW, ROOM). `turns`: what has gone in gets a white face at n (TURN). `blank`, `taker`: R5's two. `walls`: the
    body can stand at n. Then the object stands at n, its README the same, its geometry the same; and whatever was made
    at n beforehand was the same for every README. -/
theorem the_statement {Obj Light Stock X : Type} (same : Obj → Obj → Prop) (name : Obj → Nat)
    (code : ∀ a b, name a = name b ↔ same a b)
    (stands : Nat → Prop) (light : Nat → Light) (before : Nat → Stock) (gathered hole white : Nat → Prop)
    (gather : ∀ s, gathered s) (arrival : ∀ s, gathered s → hole s) (turns : ∀ s, hole s → white s)
    (blank : ∀ s s', before s = before s') (turn : Light → Stock → Obj)
    (taker : ∀ s, white s → stands s → name (turn (light s) (before s)) = s)
    (o : Obj) (walls : stands (name o)) :
    (∃ body, body = turn (light (name o)) (before (name o)) ∧ name body = name o ∧ same body o) ∧
      ∀ early : Stock → X, ∀ s s', early (before s) = early (before s') := by
  have t := taker (name o) (turns _ (arrival _ (gather _))) walls
  exact ⟨⟨_, rfl, t, (code _ _).1 t⟩, fun early s s' => by rw [blank s s']⟩

/-- TAKER can't be left out: a world where n is blank and no two lights are alike, and no README's own body ever comes. -/
theorem taker_is_needed : ∃ (light : Bool → Bool) (before : Bool → Unit) (turn : Bool → Unit → Bool),
    (∀ s s', before s = before s') ∧ (∀ s s', light s = light s' → s = s') ∧ ∀ s, turn (light s) (before s) ≠ s :=
  ⟨id, fun _ => (), fun l _ => !l, by decide, by decide, by decide⟩

/-- GATHER can't be left out: a world with all the rest where no light is ever gathered, and there is no hole. -/
theorem gather_is_needed : ∃ gathered hole white : Nat → Prop,
    (∀ s, gathered s → hole s) ∧ (∀ s, hole s → white s) ∧ ∀ s, ¬ hole s :=
  ⟨fun _ => False, fun _ => False, fun _ => False, fun _ h => h, fun _ h => h, fun _ h => h⟩

end RowsF_C
