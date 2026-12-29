/-  CheckWeigh943: what the second reader of 943 to 945 adds.  Lean 4 core only, no axioms added.
    1. LINK's equation with a store in the bulk: the premise that was left unsaid.
    2. OTHER: a reach told in walls, walls told in grains: then our Planck length gives the reach (M's 932).
    3. SEEN: one amount times one beat is one number (787 with 814).
    4. The turned readings and the allowance, for any list of skies with any values (948), not for eight. -/
namespace CheckWeigh943

/-! ### 1. the bulk must keep out of it.  c g true: how hard gravity g draws a unit at n, c g false: with us; E goes
over;
    d g: what the bulk takes up of that gravity's far pull.  (K): each far pull stays. -/

/-- with every far pull kept, the ties are alike just if the bulk takes up and gives out nothing -/
theorem bulk_must_keep_out {G : Type} (c : G → Bool → Int) (d : G → Int) {E : Int} (hE : E ≠ 0)
    (keep : ∀ g, E * (c g true - c g false) + d g = 0) : (∀ g, d g = 0) ↔ ∀ g, c g true = c g false := by
  constructor
  · intro h g
    have k := keep g
    rw [h g, Int.add_zero] at k
    have := (Int.mul_eq_zero.mp k).resolve_left hE
    omega
  · intro h g
    have k := keep g
    rw [h g, Int.sub_self, Int.mul_zero] at k
    omega

/-- the use of it: E goes over, nothing comes back from anywhere: one gravity for both -/
theorem one_for_both {G : Type} (c : G → Bool → Int) (d : G → Int) {E : Int} (hE : E ≠ 0)
    (keep : ∀ g, E * (c g true - c g false) + d g = 0) (back : ∀ g, d g = 0) : ∀ g, c g true = c g false :=
  (bulk_must_keep_out c d hE keep).mp back

/-- and without it: two gravities, one a plane; E goes over, n loses nothing, every far pull stays, the ties are
unlike -/
theorem a_store_lets_it_by : ∃ (c : Bool → Bool → Int) (d : Bool → Int),
    (∀ g, 1 * (c g true - c g false) + d g = 0) ∧ ¬ ∀ g, c g true = c g false :=
  ⟨fun g p => if g = p then 1 else 0, fun g => if g then -1 else 1, by decide, by decide⟩

/-! ### 2. pixels tell.  638's tie: 2 p² l a³ = 15 g⁶; p our Planck length, l our reach, a a wall's, g the grain. -/

def Tie (p l a g : Nat) : Prop := 2 * (p * p) * (l * (a * a * a)) = 15 * (g * g * g * (g * g * g))

theorem grain_fixed (p n k g : Nat) (g0 : 0 < g) (h : Tie p (n * (k * g)) (k * g) g) :
    2 * (p * p) * (n * (k * k * (k * k))) = 15 * (g * g) := by
  unfold Tie at h
  have e : 2 * (p * p) * (n * (k * g) * (k * g * (k * g) * (k * g)))
      = (g * g * (g * g)) * (2 * (p * p) * (n * (k * k * (k * k)))) := by grind
  have f : 15 * (g * g * g * (g * g * g)) = (g * g * (g * g)) * (15 * (g * g)) := by grind
  rw [e, f] at h
  exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos (Nat.mul_pos g0 g0) (Nat.mul_pos g0 g0)) h

theorem root_one {a b : Nat} (h : a * a = b * b) : a = b := by
  rcases Nat.lt_trichotomy a b with t | t | t
  · have := Nat.mul_self_lt_mul_self t; omega
  · exact t
  · have := Nat.mul_self_lt_mul_self t; omega

/-- **a law that says how many walls (or pixels) long our reach is, and how many grains a wall is, gives the reach:
    our own Planck length is the metre** -/
theorem pixels_tell (p n k g g' : Nat) (g0 : 0 < g) (g1 : 0 < g') (h : Tie p (n * (k * g)) (k * g) g)
    (h' : Tie p (n * (k * g')) (k * g') g') : n * (k * g) = n * (k * g') := by
  have a := grain_fixed p n k g g0 h
  have b := grain_fixed p n k g' g1 h'
  have : g * g = g' * g' := by omega
  rw [root_one this]

/-- so such a law isn't one that lets the bulk be stretched: only s = 1 keeps l = n walls -/
theorem no_stretch (n a s : Nat) (n0 : 0 < n) (a0 : 0 < a) (s0 : 0 < s) (h : s * s * s * (n * a) = n * (s * a))
    : s * s = 1 := by
  have e : s * s * s * (n * a) = (s * (n * a)) * (s * s) := by grind
  have f : n * (s * a) = (s * (n * a)) * 1 := by grind
  rw [e, f] at h
  exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos s0 (Nat.mul_pos n0 a0)) h

/-! ### 3. one amount times one beat.  r: root of their strength over ours, any that isn't nought. -/

theorem amount_times_beat (r E t Eₙ tₙ : Rat) (hE : Eₙ * r = E) (ht : tₙ = r * t) : (Eₙ * tₙ) = E * t := by grind

/-! ### 4. any universes, any values -/

/-- universe i holds v i in its own cubic metre, of whatever kind; its strength is R i.  j's sky over i's, read by i's
gravity -/
def books (R v : Nat → Rat) (i j : Nat) : Rat := (R j * R j * v j) / (R i * R i * v i)

theorem any_two (R v : Nat → Rat) (i j : Nat) (hi : R i ≠ 0) (hj : R j ≠ 0) (vi : v i ≠ 0) (vj : v j ≠ 0) :
    (books R v i j) * (books R v j i) = 1 := by
  unfold books; grind

/-- a crowd has one allowance: if all together stay under the cap, each does -/
theorem one_allowance (rest w total cap : Nat) (h : total = rest + w) : total ≤ cap → w ≤ cap := by omega

end CheckWeigh943
