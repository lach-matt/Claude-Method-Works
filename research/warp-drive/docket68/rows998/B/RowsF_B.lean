/- RowsF_B: the short, discrete parts of part B's rows, as formal statements (Lean 4, core only).
   Premises stand as hypotheses; where a row stands by itself there is none. Whole numbers stand for amounts in any unit.
   What is analysis isn't here: see the "ground" column of ROWS-F-B.tsv. -/
namespace RowsF_B

/-! ## B1, B2ts: a plane in the bulk -/

/-- B1. Codazzi on each side of a plane with nothing flowing in beside it, and the jump rule (what it carries is the jump
of its bend): nothing it carries comes or goes. j1, j2: what Codazzi's equation has on the two sides; t: the spreading of
what the plane carries. -/
theorem B1_nothing_lost (j1 j2 t : Int) (side1 : j1 = 0) (side2 : j2 = 0) (jump : t = j1 - j2) : t = 0 := by omega

/-- B2ts. On the sheet that a mirror of the whole shape leaves in place the bend is its own opposite, so there is none. -/
theorem B2ts_no_bend {V : Type} (bend : V → V → Int) (mirror : ∀ x y, bend x y = -bend x y) : ∀ x y, bend x y = 0 := by
  intro x y; have := mirror x y; omega

/-! ## B4a, B7: two places whose light gets away into one sky -/

/-- which event's light gets to which, what is far out, what a hole's face shuts in -/
structure Sky (Ev : Type) where
  light : Ev → Ev → Prop
  far : Ev → Prop
  shut : Ev → Prop
  /-- what a face means: from inside no light gets far out -/
  face : ∀ x f, shut x → far f → ¬ light x f

/-- a way made of stretches of light, run either way, none of its events shut in -/
inductive FreeWay {Ev : Type} (S : Sky Ev) : Ev → Ev → Prop
  | here (x : Ev) (free : ¬ S.shut x) : FreeWay S x x
  | on {x y z : Ev} (w : FreeWay S x y) (step : S.light y z ∨ S.light z y) (free : ¬ S.shut z) : FreeWay S x z

/-- B4a. Two events whose light gets to one spot far out are joined by a way that crosses no hole's face. -/
theorem B4a_joined {Ev : Type} (S : Sky Ev) (p n f : Ev) (out : S.far f) (selfl : S.light f f)
    (a : S.light p f) (b : S.light n f) : FreeWay S p n := by
  have hp : ¬ S.shut p := fun h => S.face p f h out a
  have hn : ¬ S.shut n := fun h => S.face n f h out b
  have hf : ¬ S.shut f := fun h => S.face f f h out selfl
  exact .on (.on (.here p hp) (.inl a) hf) (.inr b) hn

/-- B7, one universe. If light goes to and fro, no room that nothing leaves holds the one place and not the other. -/
theorem B7_to_and_fro {Ev : Type} (light : Ev → Ev → Prop) (room : Ev → Prop)
    (none_leaves : ∀ x y, room x → light x y → room y) (p n p' : Ev) (to : light p n) (fro : light n p') :
    (room p → room n) ∧ (room n → room p') :=
  ⟨fun h => none_leaves p n h to, fun h => none_leaves n p' h fro⟩

/- B7, between universes. A full pair is known by its two looks at once, XX and ZZ. A look is two bits (X part, Z part) for
each side; put together they add without carrying. -/
def Look := (Bool × Bool) × (Bool × Bool)
def both (a b : (Bool × Bool) × (Bool × Bool)) : (Bool × Bool) × (Bool × Bool) :=
  ((xor a.1.1 b.1.1, xor a.1.2 b.1.2), (xor a.2.1 b.2.1, xor a.2.2 b.2.2))
def XX : (Bool × Bool) × (Bool × Bool) := ((true, false), (true, false))
def ZZ : (Bool × Bool) × (Bool × Bool) := ((false, true), (false, true))
/-- all that is fixed in a full pair: nothing, XX, ZZ, and the two together -/
def fixedLooks : List ((Bool × Bool) × (Bool × Bool)) := [((false, false), (false, false)), XX, ZZ, both XX ZZ]

/-- Nothing that is fixed is a look at one side alone: what is shared is how the two go together, no value of either. -/
theorem B7_no_value : ∀ a ∈ fixedLooks, (a.1 = (false, false) ↔ a.2 = (false, false)) := by decide
/-- Two copies of one list have one such tie (ZZ) and not the other. -/
theorem B7_a_copy_isnt_it : ZZ ∈ fixedLooks ∧ XX ∈ fixedLooks ∧ XX ∉ [((false, false), (false, false)), ZZ] := by decide

/-! ## B5: what a ray of light gathers -/

/-- squares aren't under nought -/
theorem sq (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

/-- B5a. The push of a plane is three times the two sides' slopes (unit: c⁴/8πG₅); where the bulk shrinks away on both
sides it is above nought, and a ray that crosses (v ≠ 0 across, s along) gathers more than nought from it and from
plain matter of weight rho and push p. -/
theorem B5a_crossing (k1 k2 push rho p v s : Int) (h1 : 0 < k1) (h2 : 0 < k2) (israel : push = 3 * (k1 + k2))
    (weight : 0 ≤ rho) (plain : 0 ≤ rho + p) (crosses : v ≠ 0) :
    0 < push ∧ 0 < (push + rho) * (v * v) + (rho + p) * (s * s) := by
  have hp : 0 < push := by omega
  have hv : 0 < v * v := by
    rcases Int.lt_or_gt_of_ne crosses with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  have a : 0 < (push + rho) * (v * v) := Int.mul_pos (by omega) hv
  have b : 0 ≤ (rho + p) * (s * s) := Int.mul_nonneg plain (sq s)
  exact ⟨hp, by omega⟩

/-- B5cs, B5c. At any position n: what lands only adds to what the plane alone gives; never under nought, and more than
nought if the plane has a push. -/
theorem B5c_only_adds (push rho p v s : Int) (plane : 0 ≤ push) (weight : 0 ≤ rho) (plain : 0 ≤ rho + p) :
    push * (v * v) ≤ (push + rho) * (v * v) + (rho + p) * (s * s) ∧ 0 ≤ push * (v * v) ∧
    (0 < push → v ≠ 0 → 0 < push * (v * v)) := by
  have hv := sq v
  have a : 0 ≤ rho * (v * v) := Int.mul_nonneg weight hv
  have b : 0 ≤ (rho + p) * (s * s) := Int.mul_nonneg plain (sq s)
  have e : (push + rho) * (v * v) = push * (v * v) + rho * (v * v) := Int.add_mul _ _ _
  refine ⟨by omega, Int.mul_nonneg plane hv, fun hp hne => ?_⟩
  rcases Int.lt_or_gt_of_ne hne with h | h
  · exact Int.mul_pos hp (Int.mul_pos_of_neg_of_neg h h)
  · exact Int.mul_pos hp (Int.mul_pos h h)

/-- B5pu, B5px, B5b. What a ray reads of plain matter is a sum of squares, each with a count that isn't under nought: so
many grains, or one for each field. Whatever the weights, charges and strengths, the sum isn't under nought. -/
def reads : List (Nat × Int) → Int
  | [] => 0
  | (m, q) :: l => (m : Int) * (q * q) + reads l
theorem B5_plain_never_under (l : List (Nat × Int)) : 0 ≤ reads l := by
  induction l with
  | nil => simp [reads]
  | cons a l ih =>
    have := Int.mul_nonneg (Int.natCast_nonneg a.1) (sq a.2)
    simp only [reads]; omega
/-- "Plain" is needed: one field of the wrong sign, and the sum can be under nought. -/
theorem B5_wrong_sign_breaks_it : ∃ q : Int, (-1) * (q * q) + reads [] < 0 := ⟨1, by decide⟩

/-! ## B6: one number for all positions -/

/-- B6. l: own Planck length squared (h times own gravity), room: own room; the bulk's gravity over the room is own gravity.
Then l × room is one number for all positions, and positions of unlike gravity have unlike rooms. -/
theorem B6_one_number {U : Type} (h Gb : Int) (G room l : U → Int) (own : ∀ n, G n * room n = Gb)
    (planck : ∀ n, l n = h * G n) :
    (∀ n, l n * room n = h * Gb) ∧ (Gb ≠ 0 → ∀ n m, room n = room m → G n = G m) := by
  refine ⟨fun n => by rw [planck, Int.mul_assoc, own], fun hb n m same => ?_⟩
  have hn := own n
  have hm := own m
  rw [← same] at hm
  have nz : room n ≠ 0 := by intro z; rw [z, Int.mul_zero] at hn; exact hb hn.symm
  exact Int.eq_of_mul_eq_mul_right nz (hn.trans hm.symm)

/-! ## B9, I2: two numbers -/

/-- B9. The sum over three walls, 8 × 1/(5·4·3), is 2/15. -/
theorem B9_two_fifteenths : 8 * 15 = 2 * (5 * 4 * 3) := by decide
/-- I2. In the unit π²r³c³/(4 G₅ħ ln 2) a five-way hole's bits are 2 and flat space's bound is 3; in our own four, in the
unit πr²c³/(G₄ħ ln 2), both are 1. N = A/(4 ln 2 l²) is the hypothesis, r, G, ħ, c cancel. -/
theorem I2_two_thirds (unit N bound : Int) (bits : N = 2 * unit) (flat : bound = 3 * unit) : 3 * N = 2 * bound := by omega

/-! ## I1, I3s, I3: shared bits -/

/-- From s bits shared beforehand, c passing since, each part free to do what it likes by itself. -/
inductive Since (s : Nat) : Nat → Nat → Prop
  | start : Since s s 0
  | alone {a b c : Nat} (t : Since s a c) (le : b ≤ a) : Since s b c
  | pass {a b c : Nat} (t : Since s a c) (le : b ≤ a + 1) : Since s b (c + 1)

theorem I1_count {s e c : Nat} (t : Since s e c) : e ≤ s + c := by
  induction t with
  | start => omega
  | alone _ le ih => omega
  | pass _ le ih => omega

/-- I1, general: never more than was shared beforehand and has passed, never more than the part has room for, and what it
tells by itself has to fit in beside. -/
theorem I1_general {s e c told R : Nat} (t : Since s e c) (room : told + e ≤ R) : e ≤ s + c ∧ e ≤ R ∧ told ≤ R - e := by
  have := I1_count t; omega
/-- I1, the README's hole. CUT: the run starts from what is shared beforehand and is counted bit by bit. ROOM: a face of 4N
ln 2 least areas has room for N. So the passage is up to N bits. -/
theorem I1_readme {s e glow told N : Nat} (CUT : Since s e glow) (ROOM : told + e ≤ N) : e ≤ N ∧ e ≤ s + glow :=
  ⟨(I1_general CUT ROOM).2.1, (I1_general CUT ROOM).1⟩

/-- I3s. R: a twin of the README's bits; n: position n; o: our side, glow and hole and all else. Of one whole that loses
nothing (NOLOSS) two parts have as much disorder as the third. Then what n has in common with R and what our side has come
to twice R's own count, always: in full pairs, one README. -/
theorem I3_adds_to_one (sR sn so sRn sRo : Int) (pure1 : sRn = so) (pure2 : sRo = sn) :
    (sR + sn - sRn) + (sR + so - sRo) = 2 * sR := by omega
/-- I3s, I3. ROOM: the hole holds no more than its face has room for. NOLOSS: what it took is held or outside. So what no
longer fits is outside. -/
theorem I3_rest_is_outside (took held outside room : Nat) (NOLOSS : took = held + outside) (ROOM : held ≤ room) :
    took - room ≤ outside := by omega

/-! ## E1, E2, E3: the books -/

/-- what has been given out after t steps, by a hole that weighs w t and takes in f t on the way -/
def given (w f : Nat → Int) : Nat → Int
  | 0 => 0
  | t + 1 => given w f t + (w t + f t - w (t + 1))
def fell (f : Nat → Int) : Nat → Int
  | 0 => 0
  | t + 1 => fell f t + f t

theorem E2_by_steps (w f : Nat → Int) (t : Nat) : given w f t = w 0 + fell f t - w t := by
  induction t with
  | zero => simp [given, fell]
  | succ k ih => simp only [given, fell, ih]; omega

/-- E2us, E2u, E2xs, E2x. However a hole ends: when nothing of it is left it has given out just what it weighed and what fell
in since. -/
theorem E2_however_it_ends (w f : Nat → Int) (t : Nat) (ended : w t = 0) : given w f t = w 0 + fell f t := by
  rw [E2_by_steps, ended]; omega

/-- E2xs, E2x. One amount, two readings: if every weight that we tell is x times what n's clocks tell, so is the sum. -/
theorem E2_two_readings (x : Int) (w f w' f' : Nat → Int) (hw : ∀ t, w t = x * w' t) (hf : ∀ t, f t = x * f' t) (t : Nat) :
    given w f t = x * given w' f' t := by
  induction t with
  | zero => simp [given]
  | succ k ih => simp only [given, ih, hw, hf, Int.mul_add, Int.mul_sub]

/-- E1us, E1u. END: nothing is left but what stays with lines that have no ends. What the hole took in came back into our
sky but for what left as gravity's waves and what stays so. -/
theorem E1_comes_back (w f : Nat → Int) (t : Nat) (sky waves lines : Int) (END : w t = lines)
    (ways_out : given w f t = sky + waves) : sky = (w 0 + fell f t) - waves - lines := by
  rw [E2_by_steps, END] at ways_out; omega

/-- LOADED with END asks that lines can end: a hole with q net lines round it leaves q ends behind, or it isn't gone. -/
theorem E1_end_asks_ends (q ends_left : Int) (kept : ends_left = q) (LOADED : q ≠ 0) : ends_left ≠ 0 := by omega

/-- E1xs, E1x. A sky that keeps a total neither gains nor loses: what comes out at n is taken from what weighed there. -/
theorem E1x_taken_from_there (weighed out left total : Int) (before : total = weighed) (after : total = out + left) :
    out = weighed - left := by omega
/-- E1xs, E1x. NOLOSS: unlike READMEs never end alike. END: nothing of the hole is left, so all there is lies outside. Then
what is outside is unlike for unlike READMEs: all of the README is out. -/
theorem E1x_all_out {Readme Hole Out : Type} (last : Readme → Hole × Out) (NOLOSS : ∀ s t, last s = last t → s = t)
    (gone : Hole) (END : ∀ s, (last s).1 = gone) : ∀ s t, (last s).2 = (last t).2 → s = t :=
  fun s t h => NOLOSS s t (Prod.ext ((END s).trans (END t).symm) h)
/-- Without END it needn't be: a hole that is left can keep it. -/
theorem E1x_left_over_keeps_it : ∃ last : Bool → Bool × Unit, (∀ s t, last s = last t → s = t) ∧ (last true).2 = (last false).2 :=
  ⟨fun b => (b, ()), by decide, rfl⟩

/-- E3. rest: all that n has beside; stock: the part of it that the copy is made of; gift: what the hole gives out; taken:
what the building takes up, `most` at the most. If nothing is lost (kept) the books close: no less than gift − most is left
over, and n loses nothing but what the copy is made of. -/
theorem E3_books_close (rest rest' stock gift copy over taken most : Int) (made : copy = stock + taken) (top : taken ≤ most)
    (beside : over = gift - taken) (kept : rest + stock + gift = rest' + copy + over) : gift - most ≤ over ∧ rest' = rest := by
  omega
/-- E3. And if nothing is built, all of it is left over. -/
theorem E3_nothing_built (stock gift over : Int) (kept : stock + gift = stock + over) : over = gift := by omega

/-! ## E4rs, E4r: no weight in the field -/

/-- If no shell outside a hole weighs anything, the weight inside every sphere round it is the same. -/
theorem E4_same_in_every_sphere (inside shell : Nat → Int) (add : ∀ r, inside (r + 1) = inside r + shell r)
    (empty : ∀ r, shell r = 0) : ∀ r, inside r = inside 0 := by
  intro r
  induction r with
  | zero => rfl
  | succ k ih => rw [add, empty, ih]; omega

end RowsF_B
