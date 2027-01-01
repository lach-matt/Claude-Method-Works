/-  Readings1047: which rules turn one universe's reading into another's, and what is the same for everybody (item 1047).
    Lean 4 core only, no axiom added.  Numbers are rational.  f i j: what one amount reads at i, told by its reading at j.
    The record has the easy half already (Seen945: turned_over, by_way_of); new is that nothing else will do. -/
namespace Readings1047

/-! ### 1. the law of translation -/

/-- a quotient of one number a place goes on to a third -/
theorem quotient_goes_on (u : Nat → Rat) (i j k : Nat) (hj : u j ≠ 0) : u i / u j * (u j / u k) = u i / u k := by grind

/-- **and nothing else does: a rule that goes on to every third, and leaves one's own reading alone, is such a quotient** -/
theorem only_quotients {I : Type} (f : I → I → Rat) (o : I) (own : ∀ i, f i i = 1)
    (third : ∀ i j k, f i j * f j k = f i k) : ∃ u : I → Rat, (∀ i, u i ≠ 0) ∧ ∀ i j, f i j = u i / u j := by
  have nz : ∀ i j, f i j ≠ 0 := by
    intro i j h
    have h1 := third i j i
    rw [own i, h] at h1
    grind
  refine ⟨fun i => f i o, fun i => nz i o, fun i j => ?_⟩
  have h2 := third i j o
  have h3 := nz j o
  show f i j = f i o / f j o
  grind

/-- «each finds the other slow by as much» is no translation, unless nobody is slow -/
theorem each_sees_the_other_slow {I : Type} (f : I → I → Rat) (own : ∀ i, f i i = 1)
    (third : ∀ i j k, f i j * f j k = f i k) (alike : ∀ i j, f i j = f j i) (i j : I) : f i j * f i j = 1 := by
  have h := third i j i
  rw [own i, ← alike i j] at h
  exact h

/-- motion is no number but a turn; told as turns it goes on to a third, in any order of ways -/
theorem turns_go_on {G I : Type} (mul : G → G → G) (one : G) (inv : G → G) (as : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (l1 : ∀ a, mul one a = a) (ri : ∀ a, mul a (inv a) = one) (g : I → G) (i j k : I) :
    mul (mul (inv (g i)) (g j)) (mul (inv (g j)) (g k)) = mul (inv (g i)) (g k) := by
  rw [as, ← as (g j), ri, l1]

/-- products of rules are rules; a sum isn't one: «E/x less E», the motion's part alone, doesn't come back -/
theorem product_is_a_rule (u v : Nat → Rat) (i j k : Nat) (hu : u j ≠ 0) (hv : v j ≠ 0) :
    (u i / u j * (v i / v j)) * (u j / u k * (v j / v k)) = u i / u k * (v i / v k) := by grind
theorem a_part_isnt : ((2 : Rat) - 1) * (1 - 1 / 2) ≠ 1 := by grind

/-- **the two x's.** By the spot the hole reads E, by n's sky E/x.  Go by the one and come back by the other: x, not 1 -/
theorem two_paces_dont_mix (E x : Rat) (hE : E ≠ 0) : (E / 1) * x = E ↔ x = 1 := by grind
/-- with both places named they are one rule: p P is the pace at the place P -/
theorem one_pace_two_places (E : Rat) (p : Nat → Rat) (us spot sky : Nat) (h : p spot ≠ 0) :
    E * (p us / p spot) * (p spot / p sky) = E * (p us / p sky) := by grind

/-- flash down, flash back (al: pace there over pace here, e: the stretch by motion): the product knows no pace -/
theorem echo (al e : Rat) (h : al ≠ 0) : al * e * (e / al) = e * e := by grind
theorem echo_quotient (al e : Rat) (h : al ≠ 0) (he : e ≠ 0) : al * e / (e / al) = al * al := by grind

/-- a second wave of gravity (each own = v·v, across = v·w) misses the third place as well -/
theorem second_wave_misses : ((1*(9/10) + 0*(1/2) : Rat) / (1*1 + 0*0)) * (((9/10)*(7/10) + (1/2)*(-3/5)) / ((9/10)*(9/10) + (1/2)*(1/2)))
    ≠ (1*(7/10) + 0*(-3/5)) / (1*1 + 0*0) := by grind

/-! ### 2. what is the same for everybody -/

/-- **a demand means the same to all observers just if it can be told in what they agree on** -/
theorem told_in_invariants {A C : Type} (sees : A → A → Prop) (inv : A → C) (whole : ∀ a b, inv a = inv b ↔ sees a b)
    (P : A → Prop) : (∀ a b, sees a b → (P a ↔ P b)) ↔ ∃ Q : C → Prop, ∀ a, P a ↔ Q (inv a) := by
  constructor
  · intro h
    exact ⟨fun c => ∃ a, inv a = c ∧ P a, fun a => ⟨fun p => ⟨a, rfl, p⟩, fun ⟨b, hb, p⟩ => (h b a ((whole b a).1 hb)).1 p⟩⟩
  · rintro ⟨Q, hQ⟩ a b hab
    rw [hQ a, hQ b, (whole a b).2 hab]

/-- so «n shares the README», its definition told in invariants, is one yes or no for everybody -/
theorem sharing_is_for_all {Y C : Type} (inv : Y → C) (stands : Y → Prop) (asks : C → Prop) (units : Y → Y)
    (keeps : ∀ y, inv (units y) = inv y) :
    (∃ y, stands y ∧ asks (inv y)) ↔ ∃ y', (∃ y, stands y ∧ y' = units y) ∧ asks (inv y') := by
  constructor
  · rintro ⟨y, h, a⟩; exact ⟨units y, ⟨y, h, rfl⟩, by rw [keeps]; exact a⟩
  · rintro ⟨_, ⟨y, h, rfl⟩, a⟩; exact ⟨y, h, by rw [keeps] at a; exact a⟩

/-- an amount with a unit left over isn't the same for a pace of a half; width times weight is, for every pace -/
theorem left_over_unit (d : Nat) (h : 2 ^ d = 1) : d = 0 := by
  cases d with
  | zero => rfl
  | succ n => have := Nat.one_le_two_pow (n := n); rw [Nat.pow_succ] at h; omega
theorem width_times_weight (r w x : Rat) (h : x ≠ 0) : (x * r) * (w / x) = r * w := by grind

/-- **order.** t: how much later, x: how far (light goes 1).  Later for everybody, however they go, just if light can join them -/
theorem order_for_all (t x : Rat) : (∀ v : Rat, -1 < v → v < 1 → 0 < t - v * x) ↔ (0 < t ∧ x ≤ t ∧ -x ≤ t) := by
  constructor
  · intro h
    have h0 := h 0 (by grind) (by grind)
    have ht : 0 < t := by grind
    refine ⟨ht, ?_, ?_⟩
    · refine Rat.not_lt.1 fun hx => ?_
      have hx0 : 0 < x := by grind
      have a : t / x < 1 := by rw [Rat.div_lt_iff hx0]; grind
      have b : 0 < t / x := by rw [Rat.lt_div_iff hx0]; grind
      have := h (t / x) (by grind) a
      rw [Rat.div_mul_cancel (by grind)] at this
      grind
    · refine Rat.not_lt.1 fun hx => ?_
      have hx0 : 0 < -x := by grind
      have a : t / (-x) < 1 := by rw [Rat.div_lt_iff hx0]; grind
      have b : 0 < t / (-x) := by rw [Rat.lt_div_iff hx0]; grind
      have := h (-(t / (-x))) (by grind) (by grind)
      have c : t / (-x) * (-x) = t := Rat.div_mul_cancel (by grind)
      have d : -(t / (-x)) * x = t / (-x) * (-x) := by grind
      rw [d, c] at this
      grind
  · rintro ⟨ht, h1, h2⟩ v hv hv'
    rcases Rat.le_total (a := 0) (b := x) with hx | hx
    · have := Rat.mul_nonneg (a := 1 - v) (b := x) (by grind) hx
      by_cases e : x = 0
      · subst e; grind
      · have : 0 < (1 - v) * x := Rat.mul_pos (by grind) (by grind)
        grind
    · by_cases e : x = 0
      · subst e; grind
      · have : 0 < (1 + v) * (-x) := Rat.mul_pos (by grind) (by grind)
        grind

/-- a hand (d: its three arms' sign) told from off the plane: w is the side one looks from -/
theorem hand_from_the_other_side (d w : Rat) : d * (-w) = -(d * w) := by grind
theorem two_hands_compared (d e w : Rat) : (d * (-w)) * (e * (-w)) = (d * w) * (e * w) := by grind

end Readings1047
