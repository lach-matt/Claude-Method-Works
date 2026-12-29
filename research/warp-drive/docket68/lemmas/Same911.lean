/-
Same911.lean: two tied things carry one verdict (item 911).  Lean 4, core only.
R: whatever can be asked of the two things, any numbers that add and multiply, the order of a product counting.
D: the change in time of a law WITHOUT JITTER, one and the same for every state: it takes sums to sums and goes through
products (`mul`).  Just that word, `mul`, is what jitter or a mean-only law gives up.
qa, pa: place and push of A; qb, pb: of B.  "Two things" = what is asked of the one leaves the other alone, at all times.
-/
open Lean.Grind
namespace Same911
universe u v w

/-- the order of a product: nought if the two leave one another alone -/
def br {R : Type u} [Ring R] (x y : R) : R := x * y - y * x

/-- a law without jitter -/
structure Law (R : Type u) [Ring R] (D : R → R) : Prop where
  sub : ∀ x y, D (x - y) = D x - D y
  mul : ∀ x y, D (x * y) = D x * y + x * D y

variable {R : Type u} [Ring R]

theorem law_zero {D : R → R} (l : Law R D) : D 0 = 0 := by
  have h := l.sub 0 0
  have e : (0 : R) - 0 = 0 := by grind
  rw [e] at h; grind

/-- a law without jitter goes through the order of a product -/
theorem law_br {D : R → R} (l : Law R D) (x y : R) : D (br x y) = br (D x) y + br x (D y) := by
  unfold br; rw [l.sub, l.mul, l.mul]; grind

/-- THE THEOREM, any tie.  `Va`, `Vb`: the tie's slopes, what it pushes A with and B with; `Fa`, `Fb`: each thing's own
pushes.  The two push-pairs (`pb` against `pa`) leave one another alone at all times: then A's quantum times the
mixed slope
(`br Vb pa`) IS B's quantum times the mixed slope (`br Va pb`). -/
theorem one_quantum {D : R → R} (l : Law R D) (pa pb Va Vb Fa Fb : R) (two : br pb pa = 0)
    (actA : D pa = -(Va + Fa)) (actB : D pb = -(Vb + Fb)) (ownA : br Fa pb = 0) (ownB : br Fb pa = 0) :
    br Vb pa = br Va pb := by
  have h := law_br l pb pa
  rw [two, law_zero l, actA, actB] at h
  have key : br (-(Vb + Fb)) pa + br pb (-(Va + Fa)) = br Va pb - br Vb pa + br Fa pb - br Fb pa := by unfold br; grind
  rw [key, ownA, ownB] at h
  clear key ownA ownB two actA actB
  grind

/-- the slope of the n-th power: nought, 1, 2q, 3q², ... -/
def slope (q : R) : Nat → R
  | 0 => 0
  | n + 1 => slope q n * q + q ^ n

/-- a power of a place against the push: the quantum × the slope.  So for any tie built of powers. -/
theorem power (q p h : R) (pair : br q p = h) (hc : ∀ x : R, h * x = x * h) (n : Nat) :
    br (q ^ n) p = h * slope q n := by
  induction n with
  | zero =>
    have e0 : q ^ 0 = (1 : R) := by grind
    unfold br slope; rw [e0]; grind
  | succ n ih =>
    have e : q ^ (n + 1) = q ^ n * q := by grind
    have s : br (q ^ n * q) p = q ^ n * br q p + br (q ^ n) p * q := by unfold br; grind
    have hq := hc (q ^ n)
    rw [e, s, pair, ih, ← hq]
    have sl : slope q (n + 1) = slope q n * q + q ^ n := rfl
    rw [sl]
    generalize slope q n = t
    generalize q ^ n = m
    clear hq ih s e hc pair
    grind

/-- TWO SWINGS, the tie a product, and the pushes not alike: B pushes A with `g1`, A pushes B with `g2`.
Then g2 × (A's quantum) = g1 × (B's quantum). -/
theorem swings {D : R → R} (l : Law R D) (qa pa qb pb Fa Fb g1 g2 ha hb : R)
    (c1 : ∀ x : R, g1 * x = x * g1) (c2 : ∀ x : R, g2 * x = x * g2)
    (two : br pb pa = 0) (pairA : br qa pa = ha) (pairB : br qb pb = hb)
    (actA : D pa = -(g1 * qb + Fa)) (actB : D pb = -(g2 * qa + Fb)) (ownA : br Fa pb = 0) (ownB : br Fb pa = 0) :
    g2 * ha = g1 * hb := by
  have h := one_quantum l pa pb (g1 * qb) (g2 * qa) Fa Fb two actA actB ownA ownB
  have x2 := c2 pa
  have x1 := c1 pb
  have e2 : br (g2 * qa) pa = g2 * br qa pa := by
    unfold br
    have : pa * (g2 * qa) = g2 * (pa * qa) := by
      have t : pa * (g2 * qa) = pa * g2 * qa := by grind
      rw [t, ← x2]; grind
    rw [this]; grind
  have e1 : br (g1 * qb) pb = g1 * br qb pb := by
    unfold br
    have : pb * (g1 * qb) = g1 * (pb * qb) := by
      have t : pb * (g1 * qb) = pb * g1 * qb := by grind
      rw [t, ← x1]; grind
    rw [this]; grind
  rw [e2, e1, pairA, pairB] at h
  exact h

/-- SAME VERDICT: numbers without divisors of nought, the tie acting both ways: one quantum is nought just when the
other is -/
theorem same_verdict {K : Type v} [Field K] (g1 g2 ha hb : K) (n1 : g1 ≠ 0) (n2 : g2 ≠ 0) (law : g2 * ha = g1 * hb) :
    ha = 0 ↔ hb = 0 := by
  constructor <;> intro h
  · subst h
    have : g1⁻¹ * (g1 * hb) = 0 := by rw [← law]; grind
    have i := Field.mul_inv_cancel n1
    grind
  · subst h
    have : g2⁻¹ * (g2 * ha) = 0 := by rw [law]; grind
    have i := Field.mul_inv_cancel n2
    grind

/-- ACTION EQUAL TO REACTION: one and the same quantum -/
theorem same_size {K : Type v} [Field K] (g ha hb : K) (n : g ≠ 0) (law : g * ha = g * hb) : ha = hb := by
  have i := Field.mul_inv_cancel n
  have : g⁻¹ * (g * ha) = g⁻¹ * (g * hb) := by rw [law]
  grind

/-- ONE WAY ONLY: what acts and is not acted on has no quantum -/
theorem giver_is_plain {K : Type v} [Field K] (g1 ha hb : K) (n1 : g1 ≠ 0) (law : 0 * ha = g1 * hb) : hb = 0 := by
  have i := Field.mul_inv_cancel n1
  have : g1⁻¹ * (g1 * hb) = 0 := by rw [← law]; grind
  grind

/-- ELL HELD BY LINES.  `F`: how many lines run through (it never changes); `th`: its partner; `W`: how much room the
shape
gives them, `W'` its slope; the lines' energy is F² × W.  The shape then leads the partner on (`actTh`), the lines
push the
shape (`actP`).  Lines and shape are two things.  Then, slope against slope, the lines' quantum is the shape's
quantum. -/
theorem lines {D : R → R} (l : Law R D) (th F p W W' Fp hF hg : R) (two : br th p = 0) (pairF : br th F = hF)
    (pairG : br W p = hg * W') (free : F * p = p * F) (freeW : br th W' = 0) (ownP : br th Fp = 0)
    (actTh : D th = F * W + F * W) (actP : D p = -(F * F * W' + Fp)) :
    F * (hg * W') + F * (hg * W') = hF * F * W' + F * hF * W' := by
  have h := law_br l th p
  rw [two, law_zero l, actTh, actP] at h
  have k1 : br (F * W + F * W) p = F * br W p + F * br W p + (F * p - p * F) * W + (F * p - p * F) * W := by
    unfold br; grind
  have k2 : br th (-(F * F * W' + Fp)) = -(br th F * F * W' + F * br th F * W' + F * F * br th W' + br th Fp) := by
    unfold br; grind
  have z : F * p - p * F = 0 := by rw [free]; grind
  rw [k1, k2, z, pairF, pairG, freeW, ownP] at h
  clear k1 k2 z two pairF pairG free freeW ownP actTh actP
  generalize F * (hg * W') = a at *
  generalize hF * F * W' = b at *
  generalize F * hF * W' = c at *
  grind

/-- ELL READ OFF THE SHAPE: built from the shape's numbers by sums and products -/
inductive Built (S : R → Prop) : R → Prop where
  | of {x : R} : S x → Built S x
  | add {x y : R} : Built S x → Built S y → Built S (x + y)
  | mul {x y : R} : Built S x → Built S y → Built S (x * y)

/-- if the shape's numbers all leave `p` alone, so does whatever is read off them: a plain shape has a plain ell.
So, turned round: if ell doesn't leave p alone, some number of the shape doesn't. -/
theorem read_off (S : R → Prop) (p : R) (plain : ∀ x, S x → x * p = p * x) {x : R} (b : Built S x) : x * p = p * x := by
  induction b with
  | of h => exact plain _ h
  | add _ _ i j =>
    rename_i x y _ _
    have a1 : (x + y) * p = x * p + y * p := by grind
    have a2 : p * (x + y) = p * x + p * y := by grind
    rw [a1, a2, i, j]
  | mul _ _ i j =>
    rename_i x y _ _
    have a1 : x * y * p = x * (y * p) := by grind
    have a2 : x * (p * y) = x * p * y := by grind
    rw [a1, j, a2, i]; grind

/-- A CHAIN: things joined by ties, step after step -/
inductive Chain {T : Type w} (tied : T → T → Prop) : T → T → Prop where
  | here (a : T) : Chain tied a a
  | step {a b c : T} : tied a b → Chain tied b c → Chain tied a c

theorem chain_one_quantum {T : Type w} {K : Type v} (h : T → K) (tied : T → T → Prop)
    (each : ∀ a b, tied a b → h a = h b) {a b : T} (way : Chain tied a b) : h a = h b := by
  induction way with
  | here => rfl
  | step t _ ih => exact (each _ _ t).trans ih

/-- PLAIN STAYS PLAIN AND FEELS NOTHING.  A law without jitter, over any time, is a map `f` that goes through
products and
reaches everything.  What leaves all alone (a plain thing's numbers) is taken to what leaves all alone. -/
theorem plain_to_plain {S : Type v} [Ring S] (f : R → S) (mul : ∀ x y, f (x * y) = f x * f y)
    (onto : ∀ y, ∃ x, f x = y) (z : R) (plain : ∀ x, z * x = x * z) : ∀ y, f z * y = y * f z := by
  intro y; obtain ⟨x, rfl⟩ := onto y
  rw [← mul, ← mul, plain]

/-- ... and what leaves all alone, asked at each value `c` of the plain thing, leaves all of A alone there: so if in
A only
the bare numbers do that, B's later numbers know nothing of A. -/
theorem blind_to_A {C : Type w} {A : Type v} [Ring A] (z : C → A) (plain : ∀ x : C → A, (fun c => z c * x c) = fun c
    => x c * z c)
    (bare : A → Prop) (only : ∀ a : A, (∀ x, a * x = x * a) → bare a) : ∀ c, bare (z c) := by
  intro c
  apply only
  intro x
  exact congrFun (plain (fun _ => x)) c

#print axioms one_quantum
#print axioms power
#print axioms swings
#print axioms same_verdict
#print axioms same_size
#print axioms giver_is_plain
#print axioms lines
#print axioms read_off
#print axioms chain_one_quantum
#print axioms plain_to_plain
#print axioms blind_to_A
end Same911
