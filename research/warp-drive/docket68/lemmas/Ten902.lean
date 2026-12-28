/-
Ten902.lean: the theorem at ten, and what of it holds in a bulk of any size (item 902).  Lean 4, core only.
Section 1: two pairs of place and push have ten moves, a bent bulk of four has ten, and they are one set.  Every sum
  holds in
every commutative ring, the real numbers among them.  Section 2 needs an order.  Section 3 holds in every ring of tables
that has the way across a sheet (n) and the two spots of a fall, so for the bulk's 36 as well as for the ten.
Written out by the generator in try/gen.py from the tables of ten_902.py; the proofs are checked by Lean itself.
-/
open Lean.Grind
set_option linter.unusedSimpArgs false
namespace Ten902

/-! ## 1. The ten, as moves of two pairs and as moves of a bulk of four -/
section Ten
variable {R : Type} [CommRing R]


/-- a table on the four letters x1 x2 p1 p2 -/
@[ext] structure T4 (R : Type) where
  (m00 m01 m02 m03 : R)
  (m10 m11 m12 m13 : R)
  (m20 m21 m22 m23 : R)
  (m30 m31 m32 m33 : R)

/-- five numbers: two like time (t, s), two along the sheet (x, y), one across it (n) -/
@[ext] structure V5 (R : Type) where
  (t s x y n : R)

/-- a move: ten numbers, one for each couple of the five directions -/
@[ext] structure Ten (R : Type) where
  (cts ctx cty ctn csx csy csn cxy cxn cyn : R)

def mul (A B : T4 R) : T4 R :=
  ⟨A.m00 * B.m00 + A.m01 * B.m10 + A.m02 * B.m20 + A.m03 * B.m30, A.m00 * B.m01 + A.m01 * B.m11 + A.m02 * B.m21 +
    A.m03 * B.m31, A.m00 * B.m02 + A.m01 * B.m12 + A.m02 * B.m22 + A.m03 * B.m32, A.m00 * B.m03 + A.m01 * B.m13 +
    A.m02 * B.m23 + A.m03 * B.m33, A.m10 * B.m00 + A.m11 * B.m10 + A.m12 * B.m20 + A.m13 * B.m30, A.m10 * B.m01 +
    A.m11 * B.m11 + A.m12 * B.m21 + A.m13 * B.m31, A.m10 * B.m02 + A.m11 * B.m12 + A.m12 * B.m22 + A.m13 * B.m32,
    A.m10 * B.m03 + A.m11 * B.m13 + A.m12 * B.m23 + A.m13 * B.m33, A.m20 * B.m00 + A.m21 * B.m10 + A.m22 * B.m20 +
    A.m23 * B.m30, A.m20 * B.m01 + A.m21 * B.m11 + A.m22 * B.m21 + A.m23 * B.m31, A.m20 * B.m02 + A.m21 * B.m12 +
    A.m22 * B.m22 + A.m23 * B.m32, A.m20 * B.m03 + A.m21 * B.m13 + A.m22 * B.m23 + A.m23 * B.m33, A.m30 * B.m00 +
    A.m31 * B.m10 + A.m32 * B.m20 + A.m33 * B.m30, A.m30 * B.m01 + A.m31 * B.m11 + A.m32 * B.m21 + A.m33 * B.m31,
    A.m30 * B.m02 + A.m31 * B.m12 + A.m32 * B.m22 + A.m33 * B.m32, A.m30 * B.m03 + A.m31 * B.m13 + A.m32 * B.m23 +
    A.m33 * B.m33⟩

def add (A B : T4 R) : T4 R := ⟨A.m00 + B.m00, A.m01 + B.m01, A.m02 + B.m02, A.m03 + B.m03, A.m10 + B.m10, A.m11 +
  B.m11, A.m12 + B.m12, A.m13 + B.m13, A.m20 + B.m20, A.m21 + B.m21, A.m22 + B.m22, A.m23 + B.m23, A.m30 + B.m30,
  A.m31 + B.m31, A.m32 + B.m32, A.m33 + B.m33⟩

def sub (A B : T4 R) : T4 R := ⟨A.m00 - B.m00, A.m01 - B.m01, A.m02 - B.m02, A.m03 - B.m03, A.m10 - B.m10, A.m11 -
  B.m11, A.m12 - B.m12, A.m13 - B.m13, A.m20 - B.m20, A.m21 - B.m21, A.m22 - B.m22, A.m23 - B.m23, A.m30 - B.m30,
  A.m31 - B.m31, A.m32 - B.m32, A.m33 - B.m33⟩

def tr (A : T4 R) : T4 R := ⟨A.m00, A.m10, A.m20, A.m30, A.m01, A.m11, A.m21, A.m31, A.m02, A.m12, A.m22, A.m32,
  A.m03, A.m13, A.m23, A.m33⟩

def nought : T4 R := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0⟩

def one : T4 R := ⟨1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1⟩

/-- the pairing of place with push -/
def W : T4 R := ⟨0, 0, 1, 0, 0, 0, 0, 1, -1, 0, 0, 0, 0, -1, 0, 0⟩

/-- a spot of the bulk, as a table on the letters -/
def spot (y : V5 R) : T4 R :=
  ⟨y.n, y.s + y.x, 0, y.t + y.y, -y.s + y.x, -y.n, -y.t - y.y, 0, 0, y.t - y.y, y.n, -y.s + y.x, -y.t + y.y, 0,
    y.s + y.x, -y.n⟩

/-- a move on the letters -/
def X (c : Ten R) : T4 R :=
  ⟨c.cty + c.csx, -c.csn - c.cxn, c.cts + c.ctx - c.csy - c.cxy, -c.ctn - c.cyn, -c.csn + c.cxn, c.cty - c.csx,
    -c.ctn - c.cyn, c.cts - c.ctx - c.csy + c.cxy, -c.cts + c.ctx - c.csy + c.cxy, -c.ctn + c.cyn, -c.cty - c.csx,
    c.csn - c.cxn, -c.ctn + c.cyn, -c.cts - c.ctx - c.csy - c.cxy, c.csn + c.cxn, -c.cty + c.csx⟩

/-- the same move on the bulk -/
def B (c : Ten R) (y : V5 R) : V5 R :=
  ⟨-2 * c.cts * y.s + 2 * c.ctx * y.x + 2 * c.cty * y.y + 2 * c.ctn * y.n, 2 * c.cts * y.t + 2 * c.csx * y.x + 2 *
    c.csy * y.y + 2 * c.csn * y.n, 2 * c.ctx * y.t + 2 * c.csx * y.s + 2 * c.cxy * y.y + 2 * c.cxn * y.n, 2 * c.cty
    * y.t + 2 * c.csy * y.s - 2 * c.cxy * y.x + 2 * c.cyn * y.n, 2 * c.ctn * y.t + 2 * c.csn * y.s - 2 * c.cxn * y.x
    - 2 * c.cyn * y.y⟩

/-- the ruler of the bulk -/
def dot (y z : V5 R) : R := -y.t * z.t - y.s * z.s + y.x * z.x + y.y * z.y + y.n * z.n

def bracket (c d : Ten R) : Ten R :=
  ⟨-2 * c.ctx * d.csx - 2 * c.cty * d.csy - 2 * c.ctn * d.csn + 2 * c.csx * d.ctx + 2 * c.csy * d.cty + 2 * c.csn
    * d.ctn,
   -2 * c.cts * d.csx - 2 * c.cty * d.cxy - 2 * c.ctn * d.cxn + 2 * c.csx * d.cts + 2 * c.cxy * d.cty + 2 * c.cxn
     * d.ctn,
   -2 * c.cts * d.csy + 2 * c.ctx * d.cxy - 2 * c.ctn * d.cyn + 2 * c.csy * d.cts - 2 * c.cxy * d.ctx + 2 * c.cyn
     * d.ctn,
   -2 * c.cts * d.csn + 2 * c.ctx * d.cxn + 2 * c.cty * d.cyn + 2 * c.csn * d.cts - 2 * c.cxn * d.ctx - 2 * c.cyn
     * d.cty,
   2 * c.cts * d.ctx - 2 * c.ctx * d.cts - 2 * c.csy * d.cxy - 2 * c.csn * d.cxn + 2 * c.cxy * d.csy + 2 * c.cxn * d.csn,
   2 * c.cts * d.cty - 2 * c.cty * d.cts + 2 * c.csx * d.cxy - 2 * c.csn * d.cyn - 2 * c.cxy * d.csx + 2 * c.cyn * d.csn,
   2 * c.cts * d.ctn - 2 * c.ctn * d.cts + 2 * c.csx * d.cxn + 2 * c.csy * d.cyn - 2 * c.cxn * d.csx - 2 * c.cyn * d.csy,
   2 * c.ctx * d.cty - 2 * c.cty * d.ctx + 2 * c.csx * d.csy - 2 * c.csy * d.csx - 2 * c.cxn * d.cyn + 2 * c.cyn * d.cxn,
   2 * c.ctx * d.ctn - 2 * c.ctn * d.ctx + 2 * c.csx * d.csn - 2 * c.csn * d.csx + 2 * c.cxy * d.cyn - 2 * c.cyn * d.cxy,
   2 * c.cty * d.ctn - 2 * c.ctn * d.cty + 2 * c.csy * d.csn - 2 * c.csn * d.csy - 2 * c.cxy * d.cxn + 2 * c.cxn * d.cxy⟩

/-- One and the same ten: turn the letters by a move, and the spot is turned by the same move of the bulk. -/
theorem same_ten (c : Ten R) (y : V5 R) :
    sub (mul (X c) (spot y)) (mul (spot y) (X c)) = spot (B c y) := by
  ext <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, dot, bracket] <;> grind

/-- Two moves after one another differ alike on both sides (letters). -/
theorem same_brackets (c d : Ten R) :
    sub (mul (X c) (X d)) (mul (X d) (X c)) = X (bracket c d) := by
  ext <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, dot, bracket] <;> grind

/-- The same in the bulk. -/
theorem same_brackets_bulk (c d : Ten R) (y : V5 R) :
    B (bracket c d) y = ⟨(B c (B d y)).t - (B d (B c y)).t, (B c (B d y)).s - (B d (B c y)).s,
      (B c (B d y)).x - (B d (B c y)).x, (B c (B d y)).y - (B d (B c y)).y, (B c (B d y)).n - (B d (B c y)).n⟩ := by
  ext <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, dot, bracket] <;> grind

/-- Each of the ten keeps the ruler of the bulk. -/
theorem ruler_kept (c : Ten R) (y z : V5 R) : dot (B c y) z + dot y (B c z) = 0 := by
  simp only [mul, sub, add, tr, nought, one, W, X, B, spot, dot, bracket]; grind

/-- Each of the ten keeps the pairing of place with push. -/
theorem pairing_kept (c : Ten R) : add (mul (tr (X c)) W) (mul W (X c)) = nought := by
  ext <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, dot, bracket] <;> grind

def read (M : T4 R) : Ten R :=
  ⟨M.m02 + M.m13 - M.m20 - M.m31,
   M.m02 - M.m13 + M.m20 - M.m31,
   M.m00 + M.m11 - M.m22 - M.m33,
   -M.m03 - M.m12 - M.m21 - M.m30,
   M.m00 - M.m11 - M.m22 + M.m33,
   -M.m02 - M.m13 - M.m20 - M.m31,
   -M.m01 - M.m10 + M.m23 + M.m32,
   -M.m02 + M.m13 + M.m20 - M.m31,
   -M.m01 + M.m10 - M.m23 + M.m32,
   -M.m03 - M.m12 + M.m21 + M.m30⟩

/-- And there are no more: whatever keeps the pairing is one of the ten (four times it, so nothing is divided). -/
theorem all_of_them (M : T4 R) (h : add (mul (tr M) W) (mul W M) = nought) :
    X (read M) = add (add M M) (add M M) := by
  have h0 := congrArg T4.m00 h
  have h1 := congrArg T4.m01 h
  have h2 := congrArg T4.m02 h
  have h3 := congrArg T4.m03 h
  have h4 := congrArg T4.m10 h
  have h5 := congrArg T4.m11 h
  have h6 := congrArg T4.m12 h
  have h7 := congrArg T4.m13 h
  have h8 := congrArg T4.m20 h
  have h9 := congrArg T4.m21 h
  have h10 := congrArg T4.m22 h
  have h11 := congrArg T4.m23 h
  have h12 := congrArg T4.m30 h
  have h13 := congrArg T4.m31 h
  have h14 := congrArg T4.m32 h
  have h15 := congrArg T4.m33 h
  simp only [mul, add, tr, nought, W] at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11 h12 h13 h14 h15
  ext <;> simp only [X, read, add] <;> grind

/-- pair one less pair two: the sheet, as a table -/
def parting : T4 R := spot ⟨0, 0, 0, 0, 1⟩

/-- A move leaves the two pairs apart if and only if it leaves the way across the sheet alone. -/
theorem pair_cut_is_a_sheet (half : ∀ r : R, r + r = 0 → r = 0) (c : Ten R) :
    sub (mul (X c) parting) (mul parting (X c)) = nought ↔ B c ⟨0, 0, 0, 0, 1⟩ = ⟨0, 0, 0, 0, 0⟩ := by
  have key : sub (mul (X c) parting) (mul parting (X c)) = spot (B c ⟨0, 0, 0, 0, 1⟩) := same_ten c _
  rw [key]
  constructor
  · intro h
    have h1 := congrArg T4.m00 h; have h2 := congrArg T4.m01 h; have h3 := congrArg T4.m02 h; have h4 := congrArg
      T4.m03 h
    have h5 := congrArg T4.m10 h; have h6 := congrArg T4.m12 h; have h7 := congrArg T4.m11 h; have h8 := congrArg
      T4.m21 h
    have h9 := congrArg T4.m30 h; have h10 := congrArg T4.m31 h; have h11 := congrArg T4.m22 h; have h12 :=
      congrArg T4.m33 h
    simp only [B, spot, nought] at *
    ext <;> simp only [B] <;> apply half <;> grind
  · intro h; rw [h]; ext <;> simp only [spot, nought] <;> grind

/-- a quiet state's own turn: the product of the two spots that span its fall -/
def own (u v : V5 R) : T4 R := mul (spot u) (spot v)

/-- Pair one of the state alone, letters x1 and p1: no trace, and its disorder squared is one and the height squared. -/
theorem share_is_height (u v : V5 R) (hu : dot u u = -1) (hv : dot v v = -1) (huv : dot u v = 0) :
    (own u v).m00 + (own u v).m22 = 0 ∧
    (own u v).m00 * (own u v).m22 - (own u v).m02 * (own u v).m20 = 1 + u.n * u.n + v.n * v.n := by
  simp only [dot] at hu hv huv
  constructor <;> simp only [own, mul, spot] <;> grind

/-- the move of the three directions that the fall and the way across the sheet span -/
def ruler (u v : V5 R) : Ten R :=
  ⟨-(u.x * v.y - u.y * v.x), -(u.s * v.y - u.y * v.s), (u.s * v.x - u.x * v.s), 0, (u.t * v.y - u.y * v.t), -(u.t
    * v.x - u.x * v.t), 0, -(u.t * v.s - u.s * v.t), 0, 0⟩

/-- What rules the share is one of the ten: it keeps the state, it keeps the two pairs apart, -/
theorem ruler_keeps (u v : V5 R) :
    sub (mul (X (ruler u v)) (own u v)) (mul (own u v) (X (ruler u v))) = nought ∧
    sub (mul (X (ruler u v)) parting) (mul parting (X (ruler u v))) = nought := by
  constructor <;> ext <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, own, parting, ruler, dot,
    bracket] <;> grind

/-- and on pair one it is the very turn of the state as pair one sees it, on pair two the same turned back. -/
theorem ruler_is_the_state_seen (u v : V5 R) (huv : dot u v = 0) :
    (X (ruler u v)).m02 = (own u v).m02 ∧ (X (ruler u v)).m20 = (own u v).m20 ∧ (X (ruler u v)).m00 = (own u v).m00 ∧
    (X (ruler u v)).m13 = -(own u v).m13 ∧ (X (ruler u v)).m31 = -(own u v).m31 ∧ (X (ruler u v)).m11 = -(own u
      v).m11 := by
  simp only [dot] at huv
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> simp only [mul, sub, add, tr, nought, one, W, X, B, spot, own, parting,
    ruler, dot, bracket] <;> grind

/-- A cut by light parts the letters otherwise: any two letters z, w that its boost stretches alike leave one another
  alone. -/
theorem halves_of_a_cut (half : ∀ r : R, r + r = 0 → r = 0) (c : Ten R) (z0 z1 z2 z3 w0 w1 w2 w3 : R)
    (hz0 : z0 = (X c).m00 * z0 + (X c).m01 * z1 + (X c).m02 * z2 + (X c).m03 * z3) (hz1 : z1 = (X c).m10 * z0 + (X
      c).m11 * z1 + (X c).m12 * z2 + (X c).m13 * z3)
    (hz2 : z2 = (X c).m20 * z0 + (X c).m21 * z1 + (X c).m22 * z2 + (X c).m23 * z3) (hz3 : z3 = (X c).m30 * z0 + (X
      c).m31 * z1 + (X c).m32 * z2 + (X c).m33 * z3)
    (hw0 : w0 = (X c).m00 * w0 + (X c).m01 * w1 + (X c).m02 * w2 + (X c).m03 * w3) (hw1 : w1 = (X c).m10 * w0 + (X
      c).m11 * w1 + (X c).m12 * w2 + (X c).m13 * w3)
    (hw2 : w2 = (X c).m20 * w0 + (X c).m21 * w1 + (X c).m22 * w2 + (X c).m23 * w3) (hw3 : w3 = (X c).m30 * w0 + (X
      c).m31 * w1 + (X c).m32 * w2 + (X c).m33 * w3)
    :
    z0 * w2 + z1 * w3 - z2 * w0 - z3 * w1 = 0 := by
  have key : ((X c).m00 * z0 + (X c).m01 * z1 + (X c).m02 * z2 + (X c).m03 * z3) * w2 + ((X c).m10 * z0 + (X
    c).m11 * z1 + (X c).m12 * z2 + (X c).m13 * z3) * w3 + (-((X c).m20 * z0 + (X c).m21 * z1 + (X c).m22 * z2 + (X
    c).m23 * z3)) * w0 + (-((X c).m30 * z0 + (X c).m31 * z1 + (X c).m32 * z2 + (X c).m33 * z3)) * w1
      + z0 * ((X c).m20 * w0 + (X c).m21 * w1 + (X c).m22 * w2 + (X c).m23 * w3) + z1 * ((X c).m30 * w0 + (X
        c).m31 * w1 + (X c).m32 * w2 + (X c).m33 * w3) + (-z2) * ((X c).m00 * w0 + (X c).m01 * w1 + (X c).m02 * w2 +
        (X c).m03 * w3) + (-z3) * ((X c).m10 * w0 + (X c).m11 * w1 + (X c).m12 * w2 + (X c).m13 * w3) = 0 := by
    simp only [X]; grind
  rw [← hz0, ← hz1, ← hz2, ← hz3, ← hw0, ← hw1, ← hw2, ← hw3] at key
  clear hz0 hz1 hz2 hz3 hw0 hw1 hw2 hw3
  apply half; grind

end Ten


/-! ## 2. Order: nothing shared only in the sheet; no fall of the sheet is nearer than the height -/
section Order
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

/-- Nothing is shared if and only if the fall stays in the sheet. -/
theorem no_share_iff_in_sheet (nz : ∀ r : R, r * r = 0 → r = 0) (a b : R) : 1 + a * a + b * b = 1 ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    have x := OrderedRing.sq_nonneg (R := R) (a := a); have y := OrderedRing.sq_nonneg (R := R) (a := b)
    exact ⟨nz a (by grind), nz b (by grind)⟩
  · rintro ⟨rfl, rfl⟩; grind

/-- Against the still fall (t, s), which lies in the sheet: the first of the two boosts to any fall is no less than
  its height. -/
theorem nearest (u : V5 R) (hu : dot u u = -1) : 1 + u.n * u.n ≤ u.t * u.t + u.s * u.s := by
  have x := OrderedRing.sq_nonneg (R := R) (a := u.x); have y := OrderedRing.sq_nonneg (R := R) (a := u.y)
  simp only [dot] at hu; grind
end Order


/-! ## 3. A bulk of any number of directions, 36 moves among them.
A is any ring of tables: u and v are the parts along the sheet of the two spots that span a fall, n is the way across it,
a and b are the heights.  n n = 1, n turns u and v round, u u = -1 - a a, v v = -1 - b b, and u.v = -a b. -/
section Any
variable {A : Type} [Ring A]
theorem past (w a b : A) (h1 : a*w = w*a) (h2 : b*w = w*b) : w*(a*b) = a*b*w := by
  rw [← Semiring.mul_assoc, ← h1, Semiring.mul_assoc, ← h2, ← Semiring.mul_assoc]
theorem j_square (u v a b : A) (hu : u*u = -1 - a*a) (hv : v*v = -1 - b*b) (huv : v*u = -(a*b) - a*b - u*v)
  (h1 : a*u = u*a) (h2 : a*v = v*a) (h3 : b*u = u*b) (h4 : b*v = v*b) (h5 : a*b = b*a) :
  (u*v + a*b)*(u*v + a*b) = -(1 + a*a + b*b) := by
  have qu := past u a b h1 h3
  have qv := past v a b h2 h4
  have e0 : (u*v + a*b)*(u*v + a*b) = u*(v*u)*v + u*(v*(a*b)) + a*b*(u*v) + a*(b*a)*b := by grind
  have e1 : u*(-(a*b) - a*b - u*v)*v = -(u*(a*b)*v) - u*(a*b)*v - (u*u)*(v*v) := by grind
  have e2 : u*(a*b*v) = u*(a*b)*v := by grind
  rw [e0, huv, e1, qv, e2, qu, hu, hv, ← h5]; grind
theorem cross (w n : A) (hn : n*n = 1) (hw : n*w = -(w*n)) : (1+n)*w*(1+n) = 0 := by
  have e : (1+n)*w*(1+n) = w + w*n + n*w + (n*w)*n := by grind
  have f : -(w*n)*n = -(w*(n*n)) := by grind
  rw [e, hw, f, hn]; grind
/-- between the halves: q = 1 + n, n n = 1, n turns u and v round -/
theorem half (u v n a b : A) (hn : n*n = 1) (hu : n*u = -(u*n)) (hv : n*v = -(v*n)) (hb : b*n = n*b)
  (ha : a*n = n*a) (h3 : b*u = u*b) :
  (1+n)*((u + a*n)*(v + b*n))*(1+n) = (1+n)*(u*v + a*b)*(1+n) := by
  have e : (1+n)*((u + a*n)*(v + b*n))*(1+n) = (1+n)*(u*v)*(1+n) + ((1+n)*(u*b)*n)*(1+n) + (1+n)*a*(n*v)*(1+n)
      + (1+n)*(a*(n*b)*n)*(1+n) := by grind
  have p : (1+n)*(u*b)*n = b*((1+n)*u*n) := by
    rw [← h3]
    have : (1+n)*(b*u) = (1+n)*b*u := by grind
    have t : (1+n)*b = b*(1+n) := by
      have : (1+n)*b = b + n*b := by grind
      rw [this, ← hb]; grind
    rw [this, t]; grind
  have p2 : b*((1+n)*u*n)*(1+n) = b*((1+n)*u*(1+n)) := by
    have g : b*((1+n)*u*n)*(1+n) = b*((1+n)*u*n) + b*((1+n)*u*(n*n)) := by grind
    rw [g, hn]; grind
  have q : (1+n)*a = a*(1+n) := by
    have : (1+n)*a = a + n*a := by grind
    rw [this, ← ha]; grind
  have q2 : a*(1+n)*(n*v)*(1+n) = a*((1+n)*v*(1+n)) := by
    have g : a*(1+n)*(n*v)*(1+n) = a*(n*v)*(1+n) + a*((n*n)*v)*(1+n) := by grind
    rw [g, hn]; grind
  have r : a*(n*b)*n = a*b := by
    rw [← hb]; have : a*(b*n)*n = a*b*(n*n) := by grind
    rw [this, hn]; grind
  rw [e, p, p2, q, q2, r, cross u n hn hu, cross v n hn hv]; grind

/-- the state's own turn, seen from one half -/
theorem any_share_is_height (u v n a b : A) (hu : u*u = -1 - a*a) (hv : v*v = -1 - b*b) (huv : v*u = -(a*b) - a*b - u*v)
    (h1 : a*u = u*a) (h2 : a*v = v*a) (h3 : b*u = u*b) (h4 : b*v = v*b) (h5 : a*b = b*a) (hn : n*n = 1)
    (nu : n*u = -(u*n)) (nv : n*v = -(v*n)) (ha : a*n = n*a) (hb : b*n = n*b) :
    (1+n)*((u + a*n)*(v + b*n))*(1+n) = (1+n)*(u*v + a*b)*(1+n) ∧ (u*v + a*b)*(u*v + a*b) = -(1 + a*a + b*b) :=
  ⟨half u v n a b hn nu nv hb ha h3, j_square u v a b hu hv huv h1 h2 h3 h4 h5⟩

/-- what rules the share, k n with k = u v + a b, goes along with the state and with the parting, in every bulk -/
theorem any_ruler (u v n a b : A) (huv : v*u = -(a*b) - a*b - u*v) (h1 : a*u = u*a) (h2 : a*v = v*a) (h3 : b*u = u*b)
    (h4 : b*v = v*b) (h5 : a*b = b*a) (hn : n*n = 1) (nu : n*u = -(u*n)) (nv : n*v = -(v*n)) (ha : a*n = n*a)
    (hb : b*n = n*b) :
    n*((u*v + a*b)*n) = ((u*v + a*b)*n)*n ∧
    ((u*v + a*b)*n)*((u + a*n)*(v + b*n)) = ((u + a*n)*(v + b*n))*((u*v + a*b)*n) := by
  have nk : n*(u*v + a*b) = (u*v + a*b)*n := by
    have e : n*(u*v + a*b) = (n*u)*v + (n*a)*b := by grind
    have f : -(u*n)*v = -(u*(n*v)) := by grind
    have g : a*n*b = a*(n*b) := by grind
    rw [e, nu, f, nv, ← ha, g, ← hb]; grind
  have ku : (u*v + a*b)*u = -(u*(u*v + a*b)) := by
    have e : (u*v + a*b)*u = u*(v*u) + a*(b*u) := by grind
    have f : a*(u*b) = (a*u)*b := by grind
    have g : u*(-(a*b) - a*b - u*v) = -(u*(a*b)) - u*(a*b) - u*(u*v) := by grind
    have h : u*a*b = u*(a*b) := by grind
    rw [e, huv, h3, f, h1, g, h]; grind
  have kv : (u*v + a*b)*v = -(v*(u*v + a*b)) := by
    have e : v*(u*v + a*b) = (v*u)*v + (v*a)*b := by grind
    have f : a*v*b = a*(v*b) := by grind
    rw [e, huv, ← h2, f, ← h4]; grind
  have J : (u + a*n)*(v + b*n) = (u*v + a*b) + (b*u - a*v)*n := by
    have e : (u + a*n)*(v + b*n) = u*v + (u*b)*n + a*(n*v) + a*(n*b)*n := by grind
    have f : a*(b*n)*n = a*b*(n*n) := by grind
    rw [e, ← h3, nv, ← hb, f, hn]; grind
  have ka : (u*v + a*b)*a = a*(u*v + a*b) := by
    have e : (u*v + a*b)*a = u*(v*a) + a*(b*a) := by grind
    have f : u*(a*v) = (u*a)*v := by grind
    rw [e, ← h2, f, ← h1, ← h5]; grind
  have kb : (u*v + a*b)*b = b*(u*v + a*b) := by
    have e : (u*v + a*b)*b = u*(v*b) + (a*b)*b := by grind
    have f : u*(b*v) = (u*b)*v := by grind
    have g : b*(a*b) = (a*b)*b := by
      have : b*(a*b) = (b*a)*b := by grind
      rw [this, ← h5]
    have g2 : b*(u*v + a*b) = b*u*v + b*(a*b) := by grind
    rw [e, ← h4, f, ← h3, g2, g]
  generalize hk : u*v + a*b = k at *
  have kw : k*(b*u - a*v) = -((b*u - a*v)*k) := by
    have e : k*(b*u - a*v) = (k*b)*u - (k*a)*v := by grind
    have f : b*k*u - a*k*v = b*(k*u) - a*(k*v) := by grind
    rw [e, kb, ka, f, ku, kv]; grind
  have nw : n*(b*u - a*v) = -((b*u - a*v)*n) := by
    have e : n*(b*u - a*v) = (n*b)*u - (n*a)*v := by grind
    have f : b*n*u - a*n*v = b*(n*u) - a*(n*v) := by grind
    rw [e, ← hb, ← ha, f, nu, nv]; grind
  constructor
  · rw [← Semiring.mul_assoc, nk]
  · rw [J]
    generalize b*u - a*v = w at *
    have e1 : k*n*(k + w*n) = k*(n*k) + k*(n*w)*n := by grind
    have e2 : k*(-(w*n))*n = -(k*w*(n*n)) := by grind
    have e3 : (k + w*n)*(k*n) = k*k*n + w*(n*k)*n := by grind
    have e4 : w*(k*n)*n = w*k*(n*n) := by grind
    rw [e1, nk, nw, e2, e3, nk, e4, hn, kw]; grind

/-- a move that touches only directions of the sheet leaves the parting alone; one across it turns the parting round -/
theorem any_moves (g h n : A) (hg : n*g = -(g*n)) (hh : n*h = -(h*n)) : n*(g*h) = (g*h)*n ∧ n*(g*n) = -((g*n)*n) := by
  constructor
  · have e : n*(g*h) = (n*g)*h := by grind
    have f : -(g*n)*h = -(g*(n*h)) := by grind
    rw [e, hg, f, hh]; grind
  · have e : n*(g*n) = (n*g)*n := by grind
    rw [e, hg]; grind
end Any

#print axioms same_ten
#print axioms all_of_them
#print axioms share_is_height
#print axioms ruler_is_the_state_seen
#print axioms no_share_iff_in_sheet
#print axioms any_share_is_height
#print axioms any_ruler
end Ten902
