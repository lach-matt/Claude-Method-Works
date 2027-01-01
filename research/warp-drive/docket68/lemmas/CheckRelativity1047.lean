/-  CheckRelativity1047: the second reader's short proofs on the three pages of item 1047. Lean 4 core only, no axiom added. -/
namespace CheckRelativity1047

/-- **the law of translation in full:** rules of any kind (numbers, turns, shifts) that leave one's own reading alone and go on
    to a third are «undo yours, do mine»: one change a place. The page's quotients are the case of numbers. -/
theorem only_turns {I A : Type} (f : I → I → A → A) (o : I) (own : ∀ i a, f i i a = a)
    (third : ∀ i j k a, f i j (f j k a) = f i k a) :
    ∃ u v : I → A → A, (∀ i a, u i (v i a) = a) ∧ (∀ i a, v i (u i a) = a) ∧ ∀ i j a, f i j a = u i (v j a) :=
  ⟨fun i => f i o, fun i => f o i, fun i a => by show f i o (f o i a) = a; rw [third, own],
   fun i a => by show f o i (f i o a) = a; rw [third, own], fun i j a => by show f i j a = f i o (f o j a); rw [third]⟩

/-- two flashes of one colour, head to head: who goes by at pace v finds the ratio (1+v)²/(1−v²); it is 1 only for v = 0 -/
theorem ratio_on_one_spot_isnt_for_all : ((1 : Rat) + 1/2) / (1 - 1/2) = 3 := by grind
theorem ratio_is_one_only_at_rest (v : Rat) (h : 1 - v ≠ 0) : (1 + v) / (1 - v) = 1 ↔ v = 0 := by grind

/-- **n off our top can't have like sides.** a: slope of the pace (its logarithm) just off our plane, never above nought for like sides
    here; b, c: on the near and far side of n's plane; the slope never grows on the way. Like sides there: c = −b. Then nothing bends. -/
theorem no_second_top (a b c : Int) (ours : a ≤ 0) (way : b ≤ a) (push : c ≤ b) (like : c = -b) : a = 0 ∧ b = 0 ∧ c = 0 := by omega

/-- along any chain of steps none of which goes up, the slope never comes above where it began -/
theorem never_rises (s : Nat → Int) (h : ∀ n, s (n+1) ≤ s n) (h0 : s 0 ≤ 0) : ∀ n, s n ≤ 0
  | 0 => h0
  | n+1 => Int.le_trans (h n) (never_rises s h h0 n)

/-- **what the hold by the bend asks (1053):** the slopes k on both sides agree just if the step in the fields' push makes up the step
    in the constant; one constant and no step in the push is one case of it. 6 k² = T − L on each side, both bending down -/
theorem like_bend (kp km Lp Lm Tp Tm : Rat) (hp : 0 < kp) (hm : 0 < km) (a : 6 * (kp * kp) = Tp - Lp) (b : 6 * (km * km) = Tm - Lm) :
    kp = km ↔ Tp - Tm = Lp - Lm := by
  constructor
  · rintro rfl; grind
  · intro h
    have h1 : (kp - km) * (kp + km) = 0 := by grind
    rcases Rat.mul_eq_zero.1 h1 with h2 | h2 <;> grind

/-- what comes in to a place with unlike sides, heat U and V on them: its trace is nought just if both are alike -/
theorem leftover_trace (U V : Rat) : -((U - V) * (U - V)) = 0 ↔ U = V := by
  constructor
  · intro h
    have h' : (U - V) * (U - V) = 0 := by grind
    rcases Rat.mul_eq_zero.1 h' with h1 | h1 <;> grind
  · rintro rfl; grind

/-- five for like sides; five a side for unlike ones -/
theorem counts : 10 - 1 - 4 = 5 ∧ 10 + 10 - 4 - (1 + 1 + 4) = 2 * 5 ∧ 10 - 4 = 6 := by decide

/-- strength times own constant, by own rulers, on one held wave: no pace is left in it -/
theorem one_number (G L x : Rat) (h : x ≠ 0) : (x * x * G) * (L / (x * x)) = G * L := by grind

/-- one and the same cut, in n's own least areas and in ours: alike only where clocks go alike; by the bulk's least volume always -/
theorem own_least_areas (A l x : Rat) (hA : A ≠ 0) (hl : l ≠ 0) (hx : x ≠ 0) : A / (x * x * l) = A / l ↔ x * x = 1 := by
  constructor
  · intro h
    have h1 : A / (x * x * l) * (x * x * l) = A := Rat.div_mul_cancel (by grind)
    have h2 : A / l * l = A := Rat.div_mul_cancel hl
    rw [h] at h1
    have h3 : A * (x * x) = A := by grind
    have h4 : A * (x * x - 1) = 0 := by grind
    rcases Rat.mul_eq_zero.1 h4 with h5 | h5 <;> grind
  · intro h; rw [h, Rat.one_mul]

/-- the register's row and the sentence on sharing say one thing, if a state counts as «as defined» just when it has the README's
    name and behaves alike; asked for equal ratios as well, it is stricter: `equal` may fail where both hold -/
theorem sharing_is_recon {State Name : Type} (allowed : State → Prop) (name : State → Name) (acts : State → Prop) (s : Name) :
    (∃ y, allowed y ∧ name y = s ∧ acts y) ↔ ¬ ∀ y, allowed y → name y = s → ¬ acts y := by
  constructor
  · rintro ⟨y, a, b, c⟩ h; exact h y a b c
  · intro h; exact Classical.byContradiction fun g => h fun y a b c => g ⟨y, a, b, c⟩
theorem equal_ratios_ask_more : ∃ here there wall : Rat, here < wall ∧ there < wall ∧ here ≠ there :=
  ⟨1, 101/100, 4/3, by grind, by grind, by grind⟩

end CheckRelativity1047
