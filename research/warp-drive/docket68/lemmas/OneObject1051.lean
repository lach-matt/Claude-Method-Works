/- OneObject1051.lean (item 1051, K3): the logic of the test. Lean core only.
   A telling has states, and answers each question Q that all observers agree on. -/
structure Telling (Q V : Type) where
  St : Type
  says : St → Q → V

/-- A rule there and back that keeps every agreed answer, and takes this state to that one. -/
structure OneObject {Q V : Type} (A B : Telling Q V) (a : A.St) (b : B.St) where
  to : A.St → B.St
  back : B.St → A.St
  to_back : ∀ y, to (back y) = y
  back_to : ∀ x, back (to x) = x
  agree : ∀ x q, B.says (to x) q = A.says x q
  here : to a = b

/-- Alike in some questions S only. -/
def AlikeOn {Q V : Type} (S : Q → Prop) (f g : Q → V) : Prop := ∀ q, S q → f q = g q

variable {Q V : Type} {A B D : Telling Q V} {a : A.St} {b : B.St} {d : D.St}

def same_self (A : Telling Q V) (a : A.St) : OneObject A A a a :=
  ⟨id, id, fun _ => rfl, fun _ => rfl, fun _ _ => rfl, rfl⟩

def same_back (h : OneObject A B a b) : OneObject B A b a :=
  ⟨h.back, h.to, h.back_to, h.to_back,
   fun y q => by have := h.agree (h.back y) q; rw [h.to_back] at this; exact this.symm,
   by have e := congrArg h.back h.here; rw [h.back_to] at e; exact e.symm⟩

def same_on (h : OneObject A B a b) (k : OneObject B D b d) : OneObject A D a d :=
  ⟨fun x => k.to (h.to x), fun z => h.back (k.back z),
   fun z => by show k.to (h.to (h.back (k.back z))) = z; rw [h.to_back, k.to_back],
   fun x => by show h.back (k.back (k.to (h.to x))) = x; rw [k.back_to, h.back_to],
   fun x q => by show D.says (k.to (h.to x)) q = A.says x q; rw [k.agree, h.agree],
   by show k.to (h.to a) = d; rw [h.here, k.here]⟩

/-- One object gives the same answer to every question. -/
theorem same_answers (h : OneObject A B a b) (q : Q) : A.says a q = B.says b q := by
  have := h.agree a q; rw [h.here] at this; exact this.symm

/-- One agreed amount that differs, and they are two objects. -/
theorem one_amount_parts (q : Q) (hq : A.says a q ≠ B.says b q) : OneObject A B a b → False :=
  fun h => hq (same_answers h q)

/-- Lending: what is true of one telling, said in agreed amounts, is true of the other. -/
theorem lend (P : (Q → V) → Prop) (h : OneObject A B a b) (hp : P (A.says a)) : P (B.says b) := by
  have e : A.says a = B.says b := funext (same_answers h)
  rw [← e]; exact hp

/-- Alike in S only: lending is good for what asks about S alone. -/
theorem lend_within (S : Q → Prop) (P : (Q → V) → Prop) (only : ∀ f g, AlikeOn S f g → P f → P g)
    {f g : Q → V} (h : AlikeOn S f g) (hp : P f) : P g := only f g h hp

/-- Same outside, unlike inside: alike outside, and a claim on the inside isn't lent. -/
theorem outside_doesnt_lend_inside : ∃ f g : Bool → Nat, AlikeOn (fun q => q = true) f g ∧ f false = 1 ∧ ¬ g false = 1 :=
  ⟨fun _ => 1, fun q => if q then 1 else 0, by intro q h; subst h; rfl, rfl, by decide⟩

/-- Nearly alike isn't passed on: each step one apart, the ends two. -/
def Near (x y : Nat) : Prop := x ≤ y + 1 ∧ y ≤ x + 1
theorem near_isnt_passed_on : ∃ x y z : Nat, Near x y ∧ Near y z ∧ ¬ Near x z :=
  ⟨0, 1, 2, ⟨by decide, by decide⟩, ⟨by decide, by decide⟩, fun h => by have := h.2; exact absurd this (by decide)⟩

/-- A side closed by itself: what is done on ours never shows at n, tied beforehand or not. -/
theorem closed_side_tells_n_nothing {U N R : Type} (w : R → U × N → U × N) (step : R → U → U) (own : N → N)
    (e : ∀ r p, w r p = (step r p.1, own p.2)) (start : U × N) (s s' : R) : (w s start).2 = (w s' start).2 := by rw [e, e]

/-- So if n ends unlike for two READMEs, the whole isn't two closed sides. -/
theorem n_tells_so_not_closed {U N R : Type} (w : R → U × N → U × N) (start : U × N) (s s' : R)
    (h : (w s start).2 ≠ (w s' start).2) : ¬ ∃ (step : R → U → U) (own : N → N), ∀ r p, w r p = (step r p.1, own p.2) :=
  fun ⟨step, own, e⟩ => h (closed_side_tells_n_nothing w step own e start s s')

/-- The test on our case: the order of the two faces differs, so bridge and trip are two objects, however alike outside. -/
inductive Ask | outside | order
theorem bridge_isnt_trip (A B : Telling Ask Nat) (a : A.St) (b : B.St) (_ : A.says a .outside = B.says b .outside)
    (w : A.says a .order = 0) (k : B.says b .order = 1) : OneObject A B a b → False :=
  one_amount_parts .order (by rw [w, k]; decide)

/-- Pairs and the turn each name a place; that it is the same place is a third claim. -/
theorem same_n_is_a_third_claim : ∃ (Pairs Turn : Bool → Prop), (∃ n, Pairs n) ∧ (∃ n, Turn n) ∧ ¬ ∃ n, Pairs n ∧ Turn n :=
  ⟨fun n => n = true, fun n => n = false, ⟨true, rfl⟩, ⟨false, rfl⟩, fun ⟨n, h, k⟩ => by rw [h] at k; exact absurd k (by decide)⟩
#print axioms lend
