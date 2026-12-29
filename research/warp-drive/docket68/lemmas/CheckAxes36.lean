/- CheckAxes36.lean -- item 983, second reader of AXES36-983 and POINTS36-983.  Lean 4 core only.
   Run: lean CheckAxes36.lean   (check_axes36_983.py --lean also runs the false copies, which have to be refused) -/
open Lean.Grind
namespace CheckAxes36

section Marks
variable {R : Type} [CommRing R]

/-- time with in/out, by any amount a (b undoes it), keeps the product of light's two marks, and so the size:
    no boost, real or not, leads from outside a face to behind it -/
theorem no_boost_leads_in (a b U V : R) (h : a * b = 1) : (a * U) * (b * V) = U * V := by grind

/-- a quarter round (i i = -1) keeps it too -/
theorem quarter_keeps_size (i U V : R) (h : i * i = -1) : (-i * U) * (i * V) = U * V := by grind

/-- behind the black face one mark has turned its sign, before the white one the other: there the product is turned -/
theorem inside_is_turned (U V : R) : (-U) * V = -(U * V) ∧ U * (-V) = -(U * V) := by constructor <;> grind

/-- half a round turns both, and keeps the size: the other side -/
theorem half_is_the_other_side (U V : R) : (-U) * (-V) = U * V := by grind
end Marks

/-- the bulk of eight as nine numbers: N and M (two rays), our four (time first), three along the shell -/
def dot9 (a b : List Int) : Int :=
  match a, b with
  | [a0, a1, a2, a3, a4, a5, a6, a7, a8], [b0, b1, b2, b3, b4, b5, b6, b7, b8] =>
      a0*b1 + a1*b0 - a2*b2 + a3*b3 + a4*b4 + a5*b5 + a6*b6 + a7*b7 + a8*b8
  | _, _ => 0

/-- two flat skies on one wave: neither the height nor the place along the shell (x1, x2, x3) is in the products -/
theorem where_not_in_products (a a' x1 x2 x3 t1 t2 t3 s1 s2 s3 : Int) :
    dot9 [a + x1*t1 + x2*t2 + x3*t3, 0, 0, 0, 0, 0, t1, t2, t3] [a', 0, 0, 0, 0, 0, s1, s2, s3]
      = dot9 [a, 0, 0, 0, 0, 0, t1, t2, t3] [a', 0, 0, 0, 0, 0, s1, s2, s3] := by
  simp [dot9]

/-- so of the 25 numbers of such a pair the products show 21; four are missing, and not the height alone -/
theorem four_are_missing : 9 + 9 + 7 = 25 ∧ 9 + 9 + 3 = 21 ∧ 25 - 21 = 4 := by decide

/-- a step by k makes k k rooms of one: a room with an end allows no step but none -/
theorem no_step_in_a_room (k R : Nat) (hR : 0 < R) (h : k * k * R = R) : k = 1 := by
  have h1 : k * k = 1 := Nat.eq_of_mul_eq_mul_right hR (by omega)
  rcases Nat.lt_trichotomy k 1 with a | a | a
  · have : k = 0 := by omega
    subst this; simp at h1
  · exact a
  · have : 2 * 2 ≤ k * k := Nat.mul_le_mul a a
    omega

/-- the fifteen at a spot, as couples of six directions: 0 1 2 ours, 3 in/out, 4 time, 5 the way to the spot -/
def couples : List (Nat × Nat) := (List.range 6).flatMap (fun b => (List.range b).map (fun a => (a, b)))
def sg (i : Nat) : Int := if i < 4 then 1 else -1
/-- the wave's arrow: in/out and the way to the spot, alike -/
def ray (i : Nat) : Int := if i = 3 ∨ i = 5 then 1 else 0
/-- what the couple (a, b) makes of an arrow -/
def turn (a b : Nat) (v : Nat → Int) (i : Nat) : Int :=
  if i = a then sg b * v b else if i = b then -(sg a) * v a else 0
def still (f : Nat → Int) : Bool := (List.range 6).all (fun i => f i == 0)
def keptAlone : List (Nat × Nat) := couples.filter (fun c => still (turn c.1 c.2 ray))

/-- our flat plane keeps six of the fifteen as they stand, none of them with a foot on in/out -/
theorem six_alone : couples.length = 15 ∧ keptAlone.length = 6 ∧ keptAlone.all (fun c => c.1 != 3 && c.2 != 3)
    = true := by
  decide

/-- each step along ours is kept only together with a tip into in/out -/
theorem four_only_with_a_tip : ([(0, 5), (1, 5), (2, 5), (4, 5)] : List (Nat × Nat)).all (fun c =>
    !(still (turn c.1 5 ray)) &&
      (still (fun i => turn c.1 5 ray i + (if c.1 < 3 then turn c.1 3 ray i else -(turn 3 4 ray i))) ||
       still (fun i => turn c.1 5 ray i + (if c.1 < 3 then -(turn c.1 3 ray i) else turn 3 4 ray i)))) = true :=
           by decide

/-- four like arrows (length squared q, products p) that add up to nought: 4 q + 12 p = 0, so the cosine is -1/3 -/
theorem four_like_arrows (p q : Int) (h : 4 * q + 12 * p = 0) : q = -3 * p := by omega

/-- equal by their measure and by ours only if the heights are alike -/
theorem equal_by_both (w E : Int) (hE : E ≠ 0) (h : w * E = E) : w = 1 :=
  Int.eq_of_mul_eq_mul_right hE (by omega)

end CheckAxes36
