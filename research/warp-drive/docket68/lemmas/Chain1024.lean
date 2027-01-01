/- Chain1024: what of item 1024 has a short proof.  Lean 4, core only.
   Bits and energies are whole numbers of some small unit; `T` is the hole's own heat in that unit. -/
namespace Chain1024

/-- At least as many bits glow out as come in, WHATEVER brings them.  `law`: on the way by which something comes in, its
    bits less those of the hole's glow on that way are at most the energy left over, over T (heat's law for one way).
    `kept`: the hole keeps its size, so energy in is energy out.  `rest`: the other ways carry their energy off with at
    least one bit for each T. -/
theorem any_carrier (T bitsIn glowSame glowRest eIn eSame eRest : Nat) (hT : 0 < T)
    (law : T * bitsIn + eSame ≤ T * glowSame + eIn) (kept : eIn = eSame + eRest) (rest : eRest ≤ T * glowRest) :
    bitsIn ≤ glowSame + glowRest := by
  have h : T * bitsIn ≤ T * (glowSame + glowRest) := by rw [Nat.mul_add]; omega
  exact Nat.le_of_mul_le_mul_left h hT

/-- The statement's clause on the write needs no name for what brings the README: any way that brings all its bits will
    do.  `Way` is the kind of bringer (light, charge on lines, anything). -/
theorem no_bringer_named {Way : Type} (size inn out : Nat → Nat) (brings : Way → Nat → Prop)
    (sent : ∀ s, ∃ w, brings w s) (full : ∀ w s, brings w s → inn s = size s) (glow : ∀ s, inn s ≤ out s) :
    ∀ s, inn s = size s ∧ size s ≤ out s := fun s =>
  let ⟨w, h⟩ := sent s
  ⟨full w s h, full w s h ▸ glow s⟩

/-- Light can be left out: there is a bringer that isn't light and brings every README. -/
theorem light_isnt_needed : ∃ (brings : Bool → Nat → Prop), (∀ s, brings false s) ∧ ∀ s, ¬ brings true s :=
  ⟨fun w _ => w = false, fun _ => rfl, fun _ h => by cases h⟩

/-- A chain of poles told by its first pole and its joins (`true`: unlike). -/
def poles : Bool → List Bool → List Bool
  | p, [] => [p]
  | p, j :: js => p :: poles (p ^^ j) js

def joins : List Bool → List Bool
  | a :: b :: r => (a ^^ b) :: joins (b :: r)
  | _ => []

theorem poles_cons (p : Bool) (js : List Bool) : ∃ r, poles p js = p :: r := by
  cases js with
  | nil => exact ⟨[], rfl⟩
  | cons j js => exact ⟨_, rfl⟩

/-- The joins are the list: from the chain they come back whole, whichever way the first pole points. -/
theorem joins_are_the_list (js : List Bool) : ∀ p, joins (poles p js) = js := by
  induction js with
  | nil => intro p; rfl
  | cons j js ih =>
    intro p
    obtain ⟨r, hr⟩ := poles_cons (p ^^ j) js
    have h := ih (p ^^ j)
    rw [hr] at h
    show joins (p :: poles (p ^^ j) js) = j :: js
    rw [hr]
    show (p ^^ (p ^^ j)) :: joins ((p ^^ j) :: r) = j :: js
    rw [h]
    cases p <;> cases j <;> rfl

/-- One pole sets all the rest: turn the first over and every pole turns over, and no join does (877). -/
theorem one_pole_sets_all (js : List Bool) : ∀ p, poles (!p) js = (poles p js).map (!·) := by
  induction js with
  | nil => intro p; rfl
  | cons j js ih =>
    intro p
    show (!p) :: poles ((!p) ^^ j) js = (!p) :: (poles (p ^^ j) js).map (!·)
    have e : ((!p) ^^ j) = !(p ^^ j) := by cases p <;> cases j <;> rfl
    rw [e, ih]

/-- THE LAW: a universe's geometry is its own ruler put to the chain's one shape.  Then which shape it is hangs on the
    chain alone: what two chains share or don't is the same in every universe. -/
theorem the_chain_says_which {Chain Shape Place Uni : Type} (F : Chain → Shape) (ruler : Uni → Shape → Place)
    (true_ruler : ∀ u a b, ruler u a = ruler u b → a = b) (u v : Uni) (s t : Chain) :
    ruler u (F s) = ruler u (F t) ↔ ruler v (F s) = ruler v (F t) :=
  ⟨fun h => by rw [true_ruler u _ _ h], fun h => by rw [true_ruler v _ _ h]⟩

/-- Two lists of whole numbers, one shape: the lines between two poles of the straight chain (k j / q j - k i / q i, told
    here over q i * q j) don't see it when c times the q's is added to the k's. -/
theorem two_lists_one_shape (ki kj qi qj c : Int) :
    (kj + c * qj) * qi - (ki + c * qi) * qj = kj * qi - ki * qj := by
  rw [Int.add_mul, Int.add_mul, Int.mul_assoc c qj qi, Int.mul_assoc c qi qj, Int.mul_comm qj qi]
  omega

end Chain1024
