/-! EllObserver1063.lean (item 1063).  Second reader: `CheckEllObserver.lean`; nothing here had to change.  Lean 4 core only.  Lengths are whole numbers of some tiny step; a reader turns a
    length L into L * c, c the reader's own factor.  Numbers are told as quotients, so as cross products.
  named_for_all        : l beside a named thing is one number for any two readers
  own_standard         : beside each reader's own standard it is one number for two readers just if the standards are alike
  kit_is_not_enough    : no rule on the observer's kit alone gives l in the observer's own standard (two worlds)
  bulk_is_not_enough   : no rule on l alone gives it either (two places)
  both_are_enough      : the two together do
  bend_for_any_mover   : the bend's trace is one for who stands and who moves at 3/5 or 5/13 of light's pace
  not_who_looks        : a reading that two at one place share isn't set by who of them looks
  choice_moves         : calling l one leaves the atom unknown: as many unknown worlds as before
  action_sees_size     : size^6 = 1 only at size 1: what the law doesn't see the count of quanta does
  grown_gravity_stays  : l and the walls' reach s^3 times, the grain s^2 times: our gravity's tie stays
  walls_gravity_stays  : 942's stretch: l s^3 times, walls and grain s times: the tie stays
  for_every_ell        : what holds for every l needs no given about l
  room_by_place        : own gravity times own room is the bulk's, whatever the place
-/
namespace EllObserver1063

theorem named_for_all (l b c d : Nat) : (l * c) * (b * d) = (l * d) * (b * c) := by
  rw [Nat.mul_mul_mul_comm, Nat.mul_comm c d, Nat.mul_mul_mul_comm]

/-- l over s and l over t are one number (l * t = l * s) just if s = t -/
theorem own_standard (l s t : Nat) (h : 0 < l) : l * t = l * s ↔ s = t :=
  ⟨fun e => (Nat.eq_of_mul_eq_mul_left h e).symm, fun e => by rw [e]⟩

/-- a world: l and the observer's kit (the own standard), and what the observer finds: l over it, told as the pair -/
structure World where
  ell : Nat
  kit : Nat
def finds (w : World) (n : Nat) : Prop := w.ell = n * w.kit

theorem kit_is_not_enough : ¬ ∃ rule : Nat → Nat, ∀ w : World, ∀ n, 0 < w.kit → finds w n → n = rule w.kit := by
  intro ⟨r, h⟩
  have a := h ⟨13, 1⟩ 13 (by decide) (by simp [finds])
  have b := h ⟨200000, 1⟩ 200000 (by decide) (by simp [finds])
  have e : (13 : Nat) = 200000 := a.trans b.symm
  exact absurd e (by decide)

theorem bulk_is_not_enough : ¬ ∃ rule : Nat → Nat, ∀ w : World, ∀ n, 0 < w.kit → finds w n → n = rule w.ell := by
  intro ⟨r, h⟩
  have a := h ⟨12, 1⟩ 12 (by decide) (by simp [finds])
  have b := h ⟨12, 2⟩ 6 (by decide) (by simp [finds])
  have e : (12 : Nat) = 6 := a.trans b.symm
  exact absurd e (by decide)

theorem both_are_enough (w v : World) (n k : Nat) (hk : 0 < w.kit) (e : w = v) (a : finds w n) (b : finds v k) : n = k := by
  subst e; exact Nat.eq_of_mul_eq_mul_right hk (a.symm.trans b)

/-- bend diag(p,q) along time and the way of going; the mover at 3/5 (steps 5,3 over 4) and at 5/13 (13,5 over 12) -/
theorem bend_for_any_mover (p q : Int) :
    (-(25 * p + 9 * q) + (9 * p + 25 * q) = 16 * (-p + q)) ∧ (-(169 * p + 25 * q) + (25 * p + 169 * q) = 144 * (-p + q)) := by
  constructor <;> omega

theorem not_who_looks {Place Person : Type} (reading : Place → Person → Nat) (h : ∀ P a b, reading P a = reading P b) :
    ∀ P, ∃ n, ∀ a, reading P a = n ∨ ¬ ∃ _ : Person, True := by
  intro P
  by_cases e : ∃ _ : Person, True
  · obtain ⟨a, _⟩ := e; exact ⟨reading P a, fun b => Or.inl (h P b a)⟩
  · exact ⟨0, fun _ => Or.inr e⟩

/-- worlds by (l, atom), sizes that don't count taken out by naming one of them 1: both namings have the same worlds -/
def worlds : List (Nat × Nat) := [(1, 2), (1, 3), (2, 1), (3, 1), (3, 2), (2, 3), (2, 4), (4, 2), (6, 3)]
def alike (a b : Nat × Nat) : Bool := a.1 * b.2 == b.1 * a.2
def kinds (L : List (Nat × Nat)) : Nat := (L.foldl (fun (s : List (Nat × Nat)) a => if s.any (alike a) then s else a :: s) []).length
theorem choice_moves : kinds worlds = 6 ∧ kinds (worlds.map fun w => (w.1 * 12 / w.1, w.2 * 12 / w.1)) = 6 ∧
    kinds (worlds.map fun w => (w.1 * 12 / w.2, w.2 * 12 / w.2)) = 6 := by decide

theorem action_sees_size (s : Nat) (h : s ^ 6 = 1) : s = 1 := by
  rcases s with _ | _ | n
  · simp at h
  · rfl
  · exfalso
    have : 2 ^ 6 ≤ (n + 1 + 1) ^ 6 := Nat.pow_le_pow_left (by omega) 6
    omega

/-- the tie: l8^6 = k * p2 * l * a^3, p2 our Planck length squared -/
theorem grown_gravity_stays (s g k p2 l a : Nat) (h : g ^ 6 = k * p2 * (l * a ^ 3)) :
    (s ^ 2 * g) ^ 6 = k * p2 * ((s ^ 3 * l) * (s ^ 3 * a) ^ 3) := by
  have e : (s ^ 3 * l) * (s ^ 3 * a) ^ 3 = s ^ 12 * (l * a ^ 3) := by
    rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_mul_mul_comm, ← Nat.pow_add]
  rw [Nat.mul_pow, ← Nat.pow_mul, h, e, Nat.mul_left_comm]

theorem walls_gravity_stays (s g k p2 l a : Nat) (h : g ^ 6 = k * p2 * (l * a ^ 3)) :
    (s * g) ^ 6 = k * p2 * ((s ^ 3 * l) * (s * a) ^ 3) := by
  have e : (s ^ 3 * l) * (s * a) ^ 3 = s ^ 6 * (l * a ^ 3) := by
    rw [Nat.mul_pow, Nat.mul_mul_mul_comm, ← Nat.pow_add]
  rw [Nat.mul_pow, h, e, Nat.mul_left_comm]

theorem for_every_ell (P : Nat → Prop) (row : ∀ l, 0 < l → P l) (ours : Nat) (h : 0 < ours) : P ours := row ours h

/-- own gravity: the bulk's times h (height at the place) over the whole weight w; own room: w over h -/
theorem room_by_place (G5 h w g room : Nat) (hh : 0 < h) (hw : 0 < w) (a : g * w = G5 * h) (b : room * h = w) : g * room = G5 := by
  subst b
  have : g * room * h = G5 * h := by rw [Nat.mul_assoc]; exact a
  exact Nat.eq_of_mul_eq_mul_right hh this

end EllObserver1063
#print axioms EllObserver1063.kit_is_not_enough
#print axioms EllObserver1063.grown_gravity_stays
#print axioms EllObserver1063.choice_moves
