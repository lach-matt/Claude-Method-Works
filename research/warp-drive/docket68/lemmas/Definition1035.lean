/- Definition1035: a README as the definition of what a geometry should look like and how it should behave (item 1035).
   Second reader: CHECK-DEFINITION-1035.md; its two theorems stand at the end.
   Lean 4, core only.  A README is a whole number.  A course tells, for each time by some clock and each list, its odds
   (whole numbers, in shares of one fixed unit).  Not in Lean: every number of nature. -/
namespace Definition1035

/-- What a thing does: at time `t`, by a clock, the odds of each list that it may have come to. -/
def Course := Nat → Nat → Nat

/-- The same behaviour by own clocks: one factor of pace each, `p` and `q`, and nothing else. -/
def Alike (K K' : Course) : Prop := ∃ p q, 0 < p ∧ 0 < q ∧ ∀ t s, K (p * t) s = K' (q * t) s

/-- A saying about a course that names no clock: it holds of a course if it holds of the same one at another pace. -/
def Clockless (P : Course → Prop) : Prop := ∀ K K', Alike K K' → (P K ↔ P K')

theorem alike_refl (K : Course) : Alike K K := ⟨1, 1, by decide, by decide, fun _ _ => rfl⟩

theorem alike_symm {K K' : Course} (h : Alike K K') : Alike K' K :=
  let ⟨p, q, hp, hq, e⟩ := h; ⟨q, p, hq, hp, fun t s => (e t s).symm⟩

theorem alike_trans {K K' K'' : Course} (h : Alike K K') (h' : Alike K' K'') : Alike K K'' := by
  obtain ⟨p, q, hp, hq, e⟩ := h
  obtain ⟨p', q', hp', hq', e'⟩ := h'
  refine ⟨p * p', q' * q, Nat.mul_pos hp hp', Nat.mul_pos hq' hq, fun t s => ?_⟩
  rw [Nat.mul_assoc, e, Nat.mul_assoc, ← e', ← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm q p']

/-- (c) gives (b): if what a thing does hangs on its list and on its place's relations, like relations give one behaviour,
    for every README at once. -/
theorem relations_fix {U R : Type} (rel : U → R) (law : R → Nat → Course) (u v : U) (h : rel u = rel v) :
    ∀ s, Alike (law (rel u) s) (law (rel v) s) := fun _ => h ▸ alike_refl _

/-- (b) gives (a) and (d): whatever can be said without a clock is the same there. -/
theorem odds_give_the_rest (holds lives : Course → Prop) (ch : Clockless holds) (cl : Clockless lives)
    {K K' : Course} (h : Alike K K') : (holds K ↔ holds K') ∧ (lives K ↔ lives K') := ⟨ch _ _ h, cl _ _ h⟩

/-- The list stopped by cold: it is what it was, at every time. -/
def still (s : Nat) : Course := fun _ x => if x = s then 1 else 0
/-- The same list, come apart (into list 0) from time 1 on. -/
def goes (s : Nat) : Course := fun t x => if t = 0 then (if x = s then 1 else 0) else (if x = 0 then 1 else 0)

/-- The form by itself doesn't fix the behaviour: both set out from list 5, to the last bit, and they aren't alike. -/
theorem form_alone_doesnt : (∀ x, still 5 0 x = goes 5 0 x) ∧ ¬ Alike (still 5) (goes 5) := by
  refine ⟨fun x => rfl, fun ⟨p, q, hp, hq, e⟩ => ?_⟩
  have h := e 1 5
  have hq' : ¬ q = 0 := by omega
  simp [still, goes, hq'] at h

/-- (d) doesn't give (b): `still` and a thing that changes to list 6 both never come apart, and aren't alike. -/
theorem whole_doesnt_give_odds : ∃ K K' : Course, (∀ t, K t 0 = 0) ∧ (∀ t, K' t 0 = 0) ∧ ¬ Alike K K' := by
  refine ⟨still 5, fun t x => if t = 0 then (if x = 5 then 1 else 0) else (if x = 6 then 1 else 0), ?_, ?_, ?_⟩
  · intro t; simp [still]
  · intro t; by_cases h : t = 0 <;> simp [h]
  · intro ⟨p, q, hp, hq, e⟩
    have h := e 1 5
    have hq' : ¬ q = 0 := by omega
    simp [still, hq'] at h

/-- (b) doesn't give (c): one and the same law of odds from unlike relations. -/
theorem odds_dont_give_law : ∃ (law : Nat → Nat → Course) (r r' : Nat), r ≠ r' ∧ ∀ s, Alike (law r s) (law r' s) :=
  ⟨fun _ s => still s, 0, 1, by decide, fun s => alike_refl _⟩

/-- Region of the look, and of look and behaviour: asking more never lets more in. -/
def Look {U : Type} (stands : U → Nat → Prop) (s : Nat) : U → Prop := fun u => stands u s
def Both {U : Type} (stands behaves : U → Nat → Prop) (s : Nat) : U → Prop := fun u => stands u s ∧ behaves u s

theorem more_asked_less_room {U : Type} (stands behaves : U → Nat → Prop) (s : Nat) (u : U) :
    Both stands behaves s u → Look stands s u := fun h => h.1

/-- So TAKER, said only of places where the body can stand and behave so, claims no more than before. Its words on
    warmth are more, and aren't here: `warm_is_needed`. -/
theorem taker_claims_less {U : Type} (stands behaves : U → Nat → Prop) (built : U → Nat → Nat)
    (taker : ∀ u s, Look stands s u → built u s = s) : ∀ u s, Both stands behaves s u → built u s = s :=
  fun u s h => taker u s h.1

/-- The statement's last clause with both parts. `law` n's law of odds for a list; `asked` what the README defines;
    `fits` is asked of n (RECON) and not of what builds: then what stands at n looks and behaves as defined. -/
theorem both_parts {Obj : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (code : ∀ a b, name a = name b ↔ same a b)
    (law : Nat → Course) (asked : Nat → Course) (o y : Obj) (taker : name y = name o) (fits : Alike (law (name o)) (asked (name o))) :
    same y o ∧ Alike (law (name y)) (asked (name o)) := ⟨(code _ _).1 taker, taker ▸ fits⟩

/-- `fits` can't be left out: the body stands there, bit for bit, and doesn't behave so. -/
theorem fits_is_needed : ∃ (law asked : Nat → Course) (s y : Nat), y = s ∧ ¬ Alike (law y) (asked s) :=
  ⟨still, goes, 5, 5, rfl, form_alone_doesnt.2⟩

/-- What makes no odds for any list needn't be told: two sets of relations with one law of odds are one for the README. -/
theorem needn't_be_told {R : Type} (law : R → Nat → Course) (r r' : R) (h : law r = law r') (asked : Nat → Course) (s : Nat) :
    Alike (law r s) (asked s) ↔ Alike (law r' s) (asked s) := by rw [h]

/-- A yes-or-no that is asked with room to spare leaves play: between two walls lies more than one place. -/
theorem walls_leave_play (lo hi x : Int) (h : 3 * lo + 3 ≤ 3 * x) (h' : 3 * x + 3 ≤ 3 * hi) :
    3 * lo < 3 * x + 1 ∧ 3 * x + 1 < 3 * hi ∧ 3 * x + 1 ≠ 3 * x := by omega

/-- "As it behaved where it was written" is no part of a list: one list, written in two places that let it act unlike,
    has no one behaviour by that rule. -/
theorem home_isnt_in_the_list {R : Type} (law : R → Nat → Course) (r r' : R) (s : Nat) (h : ¬ Alike (law r s) (law r' s)) :
    ¬ ∃ asked : Nat → Course, Alike (asked s) (law r s) ∧ Alike (asked s) (law r' s) :=
  fun ⟨_, a, b⟩ => h (alike_trans (alike_symm a) b)

/-- TAKER with the list alone isn't enough: what stands there has the list to the last bit, and the wrong warmth. -/
theorem warm_is_needed : ∃ (law : Nat → Nat → Course) (told built : Nat → Nat) (s : Nat),
    built s = s ∧ ∀ warmth, warmth ≠ told s → ¬ Alike (law warmth (built s)) (law (told s) s) := by
  refine ⟨fun r _ => if r = 1 then goes 5 else still 5, fun _ => 1, id, 5, rfl, fun w hw => ?_⟩
  have h : w ≠ 1 := hw
  simpa [h] using form_alone_doesnt.2

end Definition1035
#print axioms Definition1035.both_parts
#print axioms Definition1035.form_alone_doesnt
#print axioms Definition1035.odds_give_the_rest
#print axioms Definition1035.home_isnt_in_the_list
#print axioms Definition1035.warm_is_needed
