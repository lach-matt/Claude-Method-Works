/- CheckQuestions1042: one debt or two, and what two counts leave out (second reading of 1042, A, B and D). Lean 4, core only.
   Time goes in whole beats; T: how long the leaving lasts; W: how long the face is white. `onUs t`, `onN t`: at beat t the hole
   stands on our plane, on n's. Put in by hand: what comes out of a hole comes out in the sky of each plane it stands on (GLOW). -/
namespace CheckQuestions1042

/-- PAIRS' second half (1030's LANDS): all along the leaving what comes out comes out at n and not here. -/
def Lands (T : Nat) (onUs onN : Nat → Prop) : Prop := ∀ t, t < T → onN t ∧ ¬ onUs t
def OursEnds (T : Nat) (onUs : Nat → Prop) : Prop := ∀ t, t < T → ¬ onUs t
def StaysAtN (T : Nat) (onN : Nat → Prop) : Prop := ∀ t, t < T → onN t
/-- TURN, as far as it goes: the hole stands white at n, for as long as that face lasts. -/
def OpensAtN (W : Nat) (onN : Nat → Prop) : Prop := ∀ t, t < W → onN t

/-- ONE DEBT, TWO HALVES: our side ends, and the hole stays at n. -/
theorem lands_is_two (T : Nat) (onUs onN : Nat → Prop) : Lands T onUs onN ↔ OursEnds T onUs ∧ StaysAtN T onN :=
  ⟨fun h => ⟨fun t l => (h t l).2, fun t l => (h t l).1⟩, fun h t l => ⟨h.2 t l, h.1 t l⟩⟩

/-- So whoever has LANDS has «what stops the hole at n» (D), and «it goes there and not back» (A). -/
theorem lands_gives_both (T : Nat) (onUs onN : Nat → Prop) (h : Lands T onUs onN) : StaysAtN T onN ∧ OursEnds T onUs :=
  ⟨((lands_is_two T onUs onN).1 h).2, ((lands_is_two T onUs onN).1 h).1⟩

/-- TURN doesn't carry it: the hole opens white at n, our side has ended, and still it doesn't stay. -/
theorem turn_isnt_enough : ∃ (T W : Nat) (onUs onN : Nat → Prop), 0 < W ∧ OpensAtN W onN ∧ OursEnds T onUs ∧ ¬ StaysAtN T onN :=
  ⟨2, 1, fun _ => False, fun t => t < 1, by decide, fun _ h => h, fun _ _ h => h, fun h => absurd (h 1 (by decide)) (by decide)⟩

/-- But for a README that is out while the face is white it does: the roomy hole of 1000. -/
theorem turn_does_for_a_quick_one (T W : Nat) (onN : Nat → Prop) (quick : T ≤ W) (h : OpensAtN W onN) : StaysAtN T onN :=
  fun t l => h t (Nat.lt_of_lt_of_le l quick)

/-- And staying at n isn't enough either: one hole on both planes, all along. -/
theorem staying_isnt_enough : ∃ (T : Nat) (onUs onN : Nat → Prop), StaysAtN T onN ∧ ¬ Lands T onUs onN :=
  ⟨1, fun _ => True, fun _ => True, fun _ _ => trivial, fun h => (h 0 (by decide)).2 trivial⟩

/-- ONE RELATION, TOLD FOR TWO SPANS (1046). «Together» is said of the hole and a plane, never of the bulk. The write lasts w beats, then the
    leaving T. NEAR: through the write our plane and n's are both on the hole. The half of LANDS: n's stays on it through the leaving. -/
def Near (w : Nat) (onUs onN : Nat → Prop) : Prop := ∀ t, t < w → onUs t ∧ onN t
def StaysAfter (w T : Nat) (onN : Nat → Prop) : Prop := ∀ t, w ≤ t → t < w + T → onN t
theorem one_law_would_do_both (w T : Nat) (onUs onN : Nat → Prop) (ours : ∀ t, t < w → onUs t) :
    (∀ t, t < w + T → onN t) ↔ Near w onUs onN ∧ StaysAfter w T onN := by
  constructor
  · intro h; exact ⟨fun t l => ⟨ours t l, h t (Nat.lt_of_lt_of_le l (Nat.le_add_right w T))⟩, fun t _ l => h t l⟩
  · intro h t l
    cases Nat.lt_or_ge t w with
    | inl a => exact (h.1 t a).2
    | inr b => exact h.2 t b l
/-- And neither span gives the other. -/
theorem neither_gives_the_other : (∃ (w T : Nat) (onUs onN : Nat → Prop), Near w onUs onN ∧ ¬ StaysAfter w T onN) ∧
    (∃ (w T : Nat) (onUs onN : Nat → Prop), StaysAfter w T onN ∧ ¬ Near w onUs onN) :=
  ⟨⟨1, 1, fun _ => True, fun t => t < 1, fun _ l => ⟨trivial, l⟩, fun h => absurd (h 1 (by decide) (by decide)) (by decide)⟩,
   ⟨1, 1, fun _ => True, fun t => 1 ≤ t, fun _ a _ => a, fun h => absurd (h 0 (by decide)).2 (by decide)⟩⟩

/-- THREE WAYS TO MAKE ROOM. The ledger of 1030. A hole of just the README's size that glows here needs pairs, or glow at n (so n's plane
    on the hole); with neither it needs the more room. -/
theorem pairs_near_or_room (N here room pairs atN : Nat) (ledger : N + here ≤ room + pairs + atN) (glows : 0 < here) :
    0 < pairs ∨ 0 < atN ∨ N < room := by omega

/-- A's count says nothing of position n: a lone hole that tells all by itself gives «all of it in the corridor» with any bystander,
    one that holds nothing. (tn tu tnh tuh as in Realized1042; counted in halves.) -/
def corridor (tn tu tnh tuh : Int) : Int := (tnh - tn) + (tuh - tu)
def atN (N tn tuh : Int) : Int := N + tn - tuh
theorem any_bystander (N : Int) : corridor 0 0 N N = 2 * N := by unfold corridor; omega

/-- And without NOLOSS the count misleads: nobody anywhere tells a bit, and n's part still reads a half. -/
theorem lost_reads_a_half (N : Int) : atN N 0 0 = N ∧ corridor 0 0 0 0 = 0 := by unfold atN corridor; omega

/-- «The same for every README» isn't «keeps nothing»: what is left (k) and what came out (s xor k) each look alike for both READMEs,
    and the two together tell them apart. So END has to speak of what is left together with what came out. -/
def out (s k : Bool) : Bool := xor s k
theorem alike_isnt_nothing : (∀ s s' o, (∃ k, out s k = o) ↔ (∃ k, out s' k = o)) ∧
    (∀ k k', (out true k, k) ≠ (out false k', k')) := by
  constructor
  · intro s s' o; constructor <;> intro _
    · exact ⟨xor s' o, by cases s' <;> cases o <;> rfl⟩
    · exact ⟨xor s o, by cases s <;> cases o <;> rfl⟩
  · intro k k'; cases k <;> cases k' <;> decide

/-- A's `all_but_sure_is_pairs` is true of a README that is nowhere as well; told with «here or there» it says what the page says. -/
def found (isHere isThere : Prop) (s : Nat) : Option Nat → Prop
  | none => isHere
  | some r => isThere ∧ r = s
theorem sure_is_pairs_if_somewhere (isHere isThere : Prop) (somewhere : isHere ∨ isThere) :
    (∀ s s', s ≠ s' → ∀ o, ¬ (found isHere isThere s o ∧ found isHere isThere s' o)) ↔ (¬ isHere ∧ isThere) := by
  constructor
  · intro h
    have no : ¬ isHere := fun x => h 0 1 (by decide) none ⟨x, x⟩
    exact ⟨no, somewhere.resolve_left no⟩
  · intro h s s' ne o; cases o with
    | none => exact fun x => h.1 x.1
    | some r => exact fun x => ne (x.1.2.symm.trans x.2.2)

/-- A chain in which one pole sets all the rest tells one bit: no three such chains are unlike. -/
theorem one_pole_one_bit {Chain : Type} (pole : Chain → Bool) (sets : ∀ a b, pole a = pole b → a = b) (a b c : Chain) :
    a = b ∨ b = c ∨ a = c := by
  cases ha : pole a <;> cases hb : pole b <;> cases hc : pole c
  all_goals first
    | exact Or.inl (sets a b (ha.trans hb.symm))
    | exact Or.inr (Or.inl (sets b c (hb.trans hc.symm)))
    | exact Or.inr (Or.inr (sets a c (ha.trans hc.symm)))

end CheckQuestions1042
