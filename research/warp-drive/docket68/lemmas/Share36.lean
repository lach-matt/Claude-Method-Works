/-
Share36.lean: which of the 36 make two things share (item 902), checked by Lean 4, core only.
R is any commutative ring; where it is asked, one without divisors of nought (the real numbers among them).
Letters: any number of pairs on either side.  A net move takes (a, b), a of the one side, b of the other, to
(AA a + AB b, BA a + BB b); of a block only that it adds up is used (f (x + y) = f x + f y).
-/
open Lean.Grind
namespace Share36
universe u v w

/-! ## 1. The heart of it: of two rules that never act together, one is nought -/
section Heart
variable {R : Type u} [CommRing R] {V : Type v} [Add V]

/-- if at every spot one of two additive rules is nought, then one of them is nought everywhere -/
theorem one_of_two (nz : ∀ x y : R, x * y = 0 → x = 0 ∨ y = 0) (f g : V → R)
    (hf : ∀ x y, f (x + y) = f x + f y) (hg : ∀ x y, g (x + y) = g x + g y)
    (h : ∀ x, f x * g x = 0) : (∀ x, f x = 0) ∨ (∀ x, g x = 0) := by
  apply Classical.byContradiction
  intro no
  have nf : ∃ x, f x ≠ 0 := Classical.byContradiction fun c =>
    no (Or.inl fun x => Classical.byContradiction fun e => c ⟨x, e⟩)
  have ng : ∃ y, g y ≠ 0 := Classical.byContradiction fun c =>
    no (Or.inr fun y => Classical.byContradiction fun e => c ⟨y, e⟩)
  obtain ⟨x, hx⟩ := nf
  obtain ⟨y, hy⟩ := ng
  have gx : g x = 0 := (nz _ _ (h x)).resolve_left hx
  have fy : f y = 0 := (nz _ _ (h y)).resolve_right hy
  have s := h (x + y)
  rw [hf, hg, gx, fy] at s
  have s' : f x * g y = 0 := by grind
  cases nz _ _ s' with
  | inl e => exact hx e
  | inr e => exact hy e

/-- the same for whole blocks: as many rows as one likes -/
theorem block_dies {I : Type w} {K : Type w} (nz : ∀ x y : R, x * y = 0 → x = 0 ∨ y = 0)
    (f : I → V → R) (g : K → V → R)
    (hf : ∀ i x y, f i (x + y) = f i x + f i y) (hg : ∀ k x y, g k (x + y) = g k x + g k y)
    (h : ∀ x i k, f i x * g k x = 0) : (∀ i x, f i x = 0) ∨ (∀ k x, g k x = 0) := by
  by_cases c : ∀ i x, f i x = 0
  · exact Or.inl c
  · right
    intro k
    have ⟨i, hi⟩ : ∃ i, ¬ ∀ x, f i x = 0 := Classical.byContradiction fun e =>
      c fun i => Classical.byContradiction fun q => e ⟨i, q⟩
    exact (one_of_two nz (f i) (g k) (hf i) (hg k) (fun x => h x i k)).resolve_left hi
end Heart

/-! ## 2. E1c: a net move that never shares is one-sided, or a whole trade -/
section NeverShares
variable {R : Type u} [CommRing R] {A B : Type v} [Add A] [Add B] {I K : Type w}

/-- AA, AB: what our side's letters take from ours and from the rest; BA, BB: what the rest's letters take.
    `tA`, `tB`: the test of the page (a spread u u^T laid on either side makes no mixed block).
    `rA`, `rB`: neither side is wiped out; a move that can be undone wipes none out. -/
theorem never_shares (nz : ∀ x y : R, x * y = 0 → x = 0 ∨ y = 0)
    (AA : I → A → R) (AB : I → B → R) (BA : K → A → R) (BB : K → B → R)
    (h1 : ∀ i x y, AA i (x + y) = AA i x + AA i y) (h2 : ∀ i x y, AB i (x + y) = AB i x + AB i y)
    (h3 : ∀ k x y, BA k (x + y) = BA k x + BA k y) (h4 : ∀ k x y, BB k (x + y) = BB k x + BB k y)
    (tA : ∀ x i k, AA i x * BA k x = 0) (tB : ∀ y i k, AB i y * BB k y = 0)
    (rA : ¬ ((∀ i x, AA i x = 0) ∧ (∀ i y, AB i y = 0)))
    (rB : ¬ ((∀ k x, BA k x = 0) ∧ (∀ k y, BB k y = 0))) :
    ((∀ i y, AB i y = 0) ∧ (∀ k x, BA k x = 0)) ∨ ((∀ i x, AA i x = 0) ∧ (∀ k y, BB k y = 0)) := by
  have p := block_dies nz AA BA h1 h3 tA
  have q := block_dies nz AB BB h2 h4 tB
  cases p with
  | inl a => cases q with
    | inl b => exact absurd ⟨a, b⟩ rA
    | inr b => exact Or.inr ⟨a, b⟩
  | inr a => cases q with
    | inl b => exact Or.inl ⟨b, a⟩
    | inr b => exact absurd ⟨a, b⟩ rB

omit [Add A] [Add B] in
/-- and back: either kind makes no mixed block, whatever is laid on the two sides -/
theorem both_kinds_never (AA : I → A → R) (AB : I → B → R) (BA : K → A → R) (BB : K → B → R)
    (h : ((∀ i y, AB i y = 0) ∧ (∀ k x, BA k x = 0)) ∨ ((∀ i x, AA i x = 0) ∧ (∀ k y, BB k y = 0)))
    (x x' : A) (y y' : B) (i : I) (k : K) : AA i x * BA k x' + AB i y * BB k y' = 0 := by
  cases h with
  | inl h => rw [h.1, h.2]; grind
  | inr h => rw [h.1, h.2]; grind
end NeverShares

/-! ## 3. The twenty: strings of one-sided moves stay one-sided -/
section Strings
variable {A B : Type v}
def OneSided (M : A × B → A × B) : Prop := ∃ (P : A → A) (Q : B → B), ∀ z, M z = (P z.1, Q z.2)
def Trade (M : A × A → A × A) : Prop := ∃ (P Q : A → A), ∀ z, M z = (P z.2, Q z.1)

theorem strings (l : List (A × B → A × B)) (h : ∀ M, M ∈ l → OneSided M) :
    OneSided (l.foldr (fun M N => M ∘ N) id) := by
  induction l with
  | nil => exact ⟨id, id, fun _ => rfl⟩
  | cons M l ih =>
    obtain ⟨P, Q, e⟩ := h M (List.mem_cons_self ..)
    obtain ⟨P', Q', e'⟩ := ih fun N hN => h N (List.mem_cons_of_mem _ hN)
    exact ⟨P ∘ P', Q ∘ Q', fun z => by simp only [List.foldr, Function.comp, e', e]⟩

theorem trade_twice (M N : A × A → A × A) (h : Trade M) (h' : Trade N) : OneSided (M ∘ N) := by
  obtain ⟨P, Q, e⟩ := h; obtain ⟨P', Q', e'⟩ := h'
  exact ⟨P ∘ Q', Q ∘ P', fun z => by simp only [Function.comp, e', e]⟩
end Strings

/-! ## 4. E1b: a crossing table K, laid as a phase on any unshared state -/
section Phase
variable {R : Type u} [CommRing R] {A B : Type v}

/-- what four spots of the phase say together is K at the two differences -/
theorem four_spots [Add A] [Add B] (K : A → B → R) (ka : ∀ x y b, K (x + y) b = K x b + K y b)
    (kb : ∀ a x y, K a (x + y) = K a x + K a y) (a d : A) (b e : B) :
    K (a + d) (b + e) + K a b - K (a + d) b - K a (b + e) = K d e := by
  rw [ka, kb, kb]; grind

/-- so it can't be split into one side's and the other's unless K is nought -/
theorem splits_only_if_nought [Add A] [Add B] (K : A → B → R) (ka : ∀ x y b, K (x + y) b = K x b + K y b)
    (kb : ∀ a x y, K a (x + y) = K a x + K a y) (f : A → R) (g : B → R)
    (h : ∀ a b, K a b = f a + g b) (d : A) (e : B) : K d e = 0 := by
  have := four_spots K ka kb d d e e
  rw [h (d + d), h (d + d), h d, h d] at this; grind
end Phase

/-! ## 5. How much, and how warm -/
section Size
variable {R : Type u} [CommRing R]
/-- a, b: push spreads squared (hbar/2 = 1), i = 1/a: one side's spread table has determinant 1 + theta^2 a b -/
theorem size (a b i t : R) (h : a * i = 1) : (i + t * t * b) * a = 1 + t * t * a * b := by grind
/-- the turned-about test, less its bound, is 4 q - (na^2 - 1)(nb^2 - 1) -/
theorem warm (A B q : R) : ((A + q) + (B + q) + 2 * q) - (1 + A * B) = 4 * q - (A - 1) * (B - 1) := by grind
/-- one cold side: whatever the other's warmth, q alone decides -/
theorem one_cold (B q : R) : ((1 + q) + (B + q) + 2 * q) - (1 + 1 * B) = 4 * q := by grind
end Size

/-! ## 6. The go-between: a common field, touched by each side in turn, round and back -/
section Between
variable {R : Type u} [CommRing R]
/-- letters: u and its partner U of thing one, v and V of thing two, place f and push g of the field -/
structure Six (R : Type u) where
  u : R
  U : R
  v : R
  V : R
  f : R
  g : R
/-- the flow of the energy a u f -/
def touch1 (a : R) (z : Six R) : Six R := { z with U := z.U - a * z.f, g := z.g - a * z.u }
/-- the flow of the energy b v g -/
def touch2 (b : R) (z : Six R) : Six R := { z with V := z.V - b * z.g, f := z.f + b * z.v }
/-- the flow of the energy c u v: a part of the one thing with a part of the other -/
def direct (c : R) (z : Six R) : Six R := { z with U := z.U - c * z.v, V := z.V - c * z.u }

theorem round (a b : R) (z : Six R) :
    touch2 (-b) (touch1 (-a) (touch2 b (touch1 a z))) = direct (-(a * b)) z := by
  cases z; simp only [touch1, touch2, direct, Six.mk.injEq]
  refine ⟨trivial, ?_, trivial, ?_, ?_, ?_⟩ <;> grind
end Between

/-! ## 7. Gravity between two things: no part is idle -/
/-- s a: the size part a of a thing, with the ruler's sign.  If gravity's answer to every size is nought (sixfold, so
    that no fraction is left), every size is nought.  The 28 others stand each for itself: 2 T T' with a sign. -/
theorem no_size_idle (s : Fin 8 → Int)
    (h : ∀ a, 6 * s a = s 0 + s 1 + s 2 + s 3 + s 4 + s 5 + s 6 + s 7) : ∀ a, s a = 0 := by
  have h0 := h 0; have h1 := h 1; have h2 := h 2; have h3 := h 3
  have h4 := h 4; have h5 := h 5; have h6 := h 6; have h7 := h 7
  intro a
  have ha := h a
  omega

/-! ## 8. Counts, from the spread tables themselves (whole numbers) -/
def S (a b i j : Nat) : Int := if (i = a ∧ j = b) ∨ (i = b ∧ j = a) then 1 else 0
/-- after the part (a, b) alone, from the quiet start: is place i tied to push j or to place j across the cut c? -/
def mixed (c a b : Nat) : Bool :=
  (List.range 8).any fun i => c.testBit i && (List.range 8).any fun j => !c.testBit j &&
    (S a b i j != 0 || (List.range 8).any fun k => S a b i k != 0 && S a b j k != 0)
def parts : List (Nat × Nat) := (List.range 8).flatMap fun a => ((List.range 8).filter (a ≤ ·)).map fun b => (a, b)
def ones (c : Nat) : Nat := ((List.range 8).filter c.testBit).length

theorem thirty_six : parts.length = 36 := by decide +kernel
theorem ours_outside : (parts.filter fun p => mixed 15 p.1 p.2).length = 16 := by decide +kernel
/-- each cut once: direction 7 is always on the other side -/
theorem all_cuts : ∀ c ∈ List.range 128,
    (parts.filter fun p => mixed c p.1 p.2).length = ones c * (8 - ones c) := by decide +kernel

/-! ## 9. Controls: what a broken hypothesis allows -/
/-- with divisors of nought the heart fails: whole numbers by the sixes, f = 2 x, g = 3 x -/
example : (∀ x : Fin 6, (2 * x) * (3 * x) = 0) ∧ ¬ ((∀ x : Fin 6, 2 * x = 0) ∨ (∀ x : Fin 6, 3 * x = 0)) := by decide
/-- rules that don't add up fail as well -/
example : (∀ x : Int, (if x = 0 then 1 else 0) * (if x = 0 then 0 else 1) = (0 : Int)) ∧
    ¬ ((∀ x : Int, (if x = 0 then (1 : Int) else 0) = 0) ∨ (∀ x : Int, (if x = 0 then (0 : Int) else 1) = 0)) := by
  refine ⟨fun x => by by_cases h : x = 0 <;> simp [h], ?_⟩
  intro h; cases h with
  | inl h => exact absurd (h 0) (by decide)
  | inr h => exact absurd (h 1) (by decide)
/-- a trade is not one-sided: so "shares iff not built of the twenty" can't be said of net moves -/
example : ¬ OneSided (fun z : Int × Int => (z.2, z.1)) := by
  intro ⟨P, Q, h⟩
  have a := congrArg Prod.fst (h (0, 0)); have b := congrArg Prod.fst (h (0, 1))
  simp only at a b; omega
/-- if both touches are of the same letter of the field (no partner), the way round leaves nothing -/
example (a b : Int) (z : Six Int) : touch1 (-b) (touch1 (-a) (touch1 b (touch1 a z))) = z := by
  cases z; simp only [touch1, Six.mk.injEq]
  refine ⟨trivial, ?_, trivial, trivial, trivial, ?_⟩ <;> grind

#print axioms never_shares
#print axioms strings
#print axioms splits_only_if_nought
#print axioms round
#print axioms no_size_idle
#print axioms all_cuts
end Share36
