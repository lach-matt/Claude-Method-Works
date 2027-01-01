/- RowsF_A.lean: the rows of part A whose claim is short enough for a proof by machine (items 998, 1003, 1004).
   Lean 4, core only.  Each premise of a row is a hypothesis with the premise's own name; a hypothesis with a small name
   is a property that the row's sentence names of its object.  Weights, rooms and areas are counted in small steps. -/

namespace RowsF_A

structure Hole where
  room : Nat
  weight : Nat

/-- G1.  `least m` is what the empty round hole with room for just m bits weighs.  By the law no hole with that room
weighs less, and `least` grows with the room; THERE: that hole is there.  Then `least N` is the weight of the lightest
hole with room for N bits. -/
theorem G1_lightest (IsHole : Hole → Prop) (least : Nat → Nat) (N : Nat)
    (LAW_least : ∀ h, IsHole h → least h.room ≤ h.weight) (LAW_grows : ∀ m m', m < m' → least m < least m')
    (THERE : ∀ m, ∃ h, IsHole h ∧ h.room = m ∧ h.weight = least m) :
    (∃ h, IsHole h ∧ N ≤ h.room ∧ h.weight = least N) ∧ ∀ h, IsHole h → N ≤ h.room → least N ≤ h.weight := by
  refine ⟨?_, fun h hh hr => ?_⟩
  · obtain ⟨h, a, b, c⟩ := THERE N
    exact ⟨h, a, by omega, c⟩
  · rcases Nat.lt_or_ge N h.room with l | l
    · exact Nat.le_trans (Nat.le_of_lt (LAW_grows _ _ l)) (LAW_least h hh)
    · have e : h.room = N := by omega
      exact e ▸ LAW_least h hh

/-- G1.  A roomier hole weighs more. -/
theorem G1_roomier (IsHole : Hole → Prop) (least : Nat → Nat) (N : Nat)
    (LAW_least : ∀ h, IsHole h → least h.room ≤ h.weight) (LAW_grows : ∀ m m', m < m' → least m < least m')
    (h : Hole) (hh : IsHole h) (roomier : N < h.room) : least N < h.weight :=
  Nat.lt_of_lt_of_le (LAW_grows _ _ roomier) (LAW_least h hh)

/-- G3.  So the lightest hole with room for N bits has room for just N ... -/
theorem G3_just_N (IsHole : Hole → Prop) (least : Nat → Nat) (N : Nat)
    (LAW_least : ∀ h, IsHole h → least h.room ≤ h.weight) (LAW_grows : ∀ m m', m < m' → least m < least m')
    (h : Hole) (hh : IsHole h) (fits : N ≤ h.room) (lightest : h.weight = least N) : h.room = N := by
  rcases Nat.lt_or_ge N h.room with l | l
  · have := G1_roomier IsHole least N LAW_least LAW_grows h hh l
    omega
  · omega

/-- G3.  ... and its room fixes its radius, in any number of directions (k + 1 round ways). -/
theorem G3_one_radius (d g N r r' k : Nat) (hd : 0 < d) (a : N * g = d * r ^ (k + 1)) (b : N * g = d * r' ^ (k + 1)) :
    r = r' := by
  have e : r ^ (k + 1) = r' ^ (k + 1) := Nat.eq_of_mul_eq_mul_left hd (a.symm.trans b)
  rcases Nat.lt_trichotomy r r' with l | l | l
  · exact absurd e (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by omega)))
  · exact l
  · exact absurd e.symm (Nat.ne_of_lt (Nat.pow_lt_pow_left l (by omega)))

/-- H1.  ROOM: one bit on every `unit` of least areas (4 ln 2 of them), and no more.  Then N bits fit just when the face
counts N units or more. -/
theorem H1_room (fits : Nat → Nat → Prop) (unit : Nat) (hu : 0 < unit)
    (ROOM : ∀ N face, fits N face ↔ N ≤ face / unit) (N face : Nat) : fits N face ↔ N * unit ≤ face := by
  rw [ROOM, Nat.le_div_iff_mul_le hu]

inductive Colour where
  | black
  | white
deriving DecidableEq

def Colour.other : Colour → Colour
  | .black => .white
  | .white => .black

/-- a face, each number told in the least lengths of its own place -/
structure Face where
  colour : Colour
  width : Nat
  weight : Nat
  pull : Nat
  areas : Nat

/-- run backward in time: the colour turns, nothing else does -/
def Face.back (f : Face) : Face := { f with colour := f.colour.other }

/-- H2, first half: a black face run backward is a white one, as wide, as heavy, pulling as hard; its room is as large
whatever rule gives room for areas; and twice backward is the face again. -/
theorem H2_backward (f : Face) (room : Nat → Nat) (b : f.colour = .black) :
    f.back.colour = .white ∧ f.back.width = f.width ∧ f.back.weight = f.weight ∧ f.back.pull = f.pull ∧
      room f.back.areas = room f.areas ∧ f.back.back = f := by
  obtain ⟨c, _, _, _, _⟩ := f
  subst b
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- H2, second half: TURN gives a white face at n, WEIGHT as much weight, LAW one shape for one weight.  Then the face at
n is ours run backward. -/
theorem H2_far_face (ours far : Face) (black_here : ours.colour = .black) (TURN : far.colour = .white)
    (WEIGHT : far.weight = ours.weight)
    (LAW : ∀ f g : Face, f.weight = g.weight → f.width = g.width ∧ f.pull = g.pull ∧ f.areas = g.areas) :
    far = ours.back := by
  obtain ⟨h1, h2, h3⟩ := LAW far ours WEIGHT
  obtain ⟨c, _, _, _, _⟩ := far
  obtain ⟨c', _, _, _, _⟩ := ours
  simp only at *
  subst black_here TURN WEIGHT h1 h2 h3
  rfl

/-- H2tu: the edge is the ball's skin in four ways of space; what a flat plane through the middle (u = 0) cuts out of it
is the skin of a ball of the same radius in three. -/
theorem H2tu_rim (x y z u r : Int) (plane : u = 0) :
    x * x + y * y + z * z + u * u = r * r ↔ x * x + y * y + z * z = r * r := by
  subst plane
  simp

/-- H2txs, H2tx: weight times gravity goes as r^k (LAW), room times gravity as r^(k+1) (ROOM with the face's area): then
radius times weight is set by N, and gravity is gone. -/
theorem H2tx_product (N w r g k a d : Nat) (hg : 0 < g) (LAW : w * g = a * r ^ k) (ROOM : N * g = d * r ^ (k + 1)) :
    d * (r * w) = a * N := by
  apply Nat.eq_of_mul_eq_mul_right hg
  have e : d * (r * w) * g = d * r * (w * g) := by grind
  rw [e, LAW, Nat.mul_assoc a N g, ROOM, Nat.pow_succ]
  grind

/-- H2txs: one gravity for both, as in one bulk: then the small hole is as wide and as heavy at n as here. -/
theorem H2txs_same (N w w' r r' g k a d : Nat) (hg : 0 < g) (hd : 0 < d)
    (LAW : w * g = a * r ^ k) (LAW' : w' * g = a * r' ^ k)
    (ROOM : N * g = d * r ^ (k + 1)) (ROOM' : N * g = d * r' ^ (k + 1)) : r = r' ∧ w = w' := by
  have h := G3_one_radius d g N r r' k hd ROOM ROOM'
  subst h
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right hg (LAW.trans LAW'.symm)⟩

/-- H2tx: a least length x times ours makes gravity x^(k+1) times ours, by n's own ruler.  The hole with the same room
is then x times as wide and x times as light. -/
theorem H2tx_ruler (N w w' r r' g x k a d : Nat) (hg : 0 < g) (hx : 0 < x) (hd : 0 < d)
    (LAW : w * g = a * r ^ k) (LAW' : w' * (x ^ (k + 1) * g) = a * r' ^ k)
    (ROOM : N * g = d * r ^ (k + 1)) (ROOM' : N * (x ^ (k + 1) * g) = d * r' ^ (k + 1)) :
    r' = x * r ∧ x * w' = w := by
  have h : r' = x * r := by
    refine G3_one_radius d (x ^ (k + 1) * g) N r' (x * r) k hd ROOM' ?_
    rw [Nat.mul_pow, Nat.mul_left_comm N, ROOM]
    exact Nat.mul_left_comm _ _ _
  refine ⟨h, ?_⟩
  subst h
  have hp : 0 < x ^ k * g := Nat.mul_pos (Nat.pow_pos hx) hg
  apply Nat.eq_of_mul_eq_mul_right hp
  have e1 : x * w' * (x ^ k * g) = w' * (x ^ (k + 1) * g) := by rw [Nat.pow_succ]; grind
  have e2 : w * (x ^ k * g) = x ^ k * (w * g) := by grind
  rw [e1, LAW', e2, LAW, Nat.mul_pow]
  grind

inductive Side where
  | outside
  | inside
deriving DecidableEq

/-- one crossing of a hole's edge -/
structure Crossing where
  by_face : Colour
  start : Side
  stop : Side

/-- O1a.  Nothing comes out by a black face, nothing gets in by a white one.  Then whatever passes, goes in by a black
one and comes out by a white one ... -/
theorem O1a_one_way (black_in : ∀ c : Crossing, c.by_face = .black → ¬ (c.start = .inside ∧ c.stop = .outside))
    (white_out : ∀ c : Crossing, c.by_face = .white → ¬ (c.start = .outside ∧ c.stop = .inside))
    (a b : Crossing) (goes_in : a.start = .outside ∧ a.stop = .inside)
    (comes_out : b.start = .inside ∧ b.stop = .outside) : a.by_face = .black ∧ b.by_face = .white := by
  constructor
  · cases h : a.by_face with
    | black => rfl
    | white => exact absurd goes_in (white_out a h)
  · cases h : b.by_face with
    | white => rfl
    | black => exact absurd comes_out (black_in b h)

/-- O1a.  ... and no way runs the other way round: in by the white face at n and out by the black one here. -/
theorem O1a_not_back (black_in : ∀ c : Crossing, c.by_face = .black → ¬ (c.start = .inside ∧ c.stop = .outside))
    (white_out : ∀ c : Crossing, c.by_face = .white → ¬ (c.start = .outside ∧ c.stop = .inside)) :
    ¬ ∃ a b : Crossing, (a.start = .outside ∧ a.stop = .inside) ∧ (b.start = .inside ∧ b.stop = .outside) ∧
      (a.by_face = .white ∨ b.by_face = .black) := by
  rintro ⟨a, b, i, o, h⟩
  obtain ⟨p, q⟩ := O1a_one_way black_in white_out a b i o
  rcases h with h | h
  · rw [p] at h; cases h
  · rw [q] at h; cases h

/-- O2.  In D directions, four or more, the pull at the edge times twice the radius is D - 3, in c²: never nought. -/
theorem O2_never_nought (D r pull : Nat) (four : 4 ≤ D) (law : pull * (2 * r) = D - 3) : 0 < pull := by
  rcases Nat.eq_zero_or_pos pull with h | h
  · subst h; omega
  · exact h

/-- Z1q.  Along a ray in a like-sided thin plane: t, tt what its matter and its matter twice over bring, T its matter's
trace, lam the plane's push, s five-way gravity (8 pi G5/c^4).  Israel's rule gives the plane's bend: along the ray Kv,
its trace K, twice over KKv; Gauss gives the last line.  Then the row's sum comes out, and no fit is used. -/
theorem Z1q_sum (s lam t tt T Kv K KKv R4 R5 tide : Rat)
    (rule_v : Kv = -(s / 2) * t) (rule : K = (s / 6) * (T - 4 * lam))
    (rule_vv : KKv = (s * s / 4) * (tt + 2 * (lam - T) / 3 * t))
    (gauss : R4 = R5 - tide + K * Kv - KKv) (empty : R5 = 0) :
    s * s * (lam / 6) * t + s * s * (-(tt / 4) + T * t / 12) = R4 + tide := by
  subst rule_v rule rule_vv gauss empty
  grind

/-- Z1ts, Z1t.  Where a room is empty but for a constant, its bend is the constant times the measure; on a ray of light
the measure is nought, so the bend is. -/
theorem Z1t_nought {V : Type} (bend measure : V → Int) (constant : Int) (empty : ∀ v, bend v = constant * measure v)
    (v : V) (light : measure v = 0) : bend v = 0 := by rw [empty, light, Int.mul_zero]

/-- Z2rs, Z2r.  Nought at each step adds up to nought along the whole way. -/
theorem Z2r_whole_way {V : Type} (bend measure : V → Int) (constant : Int)
    (empty : ∀ v, bend v = constant * measure v) (way : List V) (light : ∀ v ∈ way, measure v = 0) :
    (way.map bend).sum = 0 := by
  induction way with
  | nil => rfl
  | cons v rest ih =>
    have h1 := Z1t_nought bend measure constant empty v (light v (by simp))
    have h2 := ih (fun u hu => light u (by simp [hu]))
    simp only [List.map_cons, List.sum_cons, h1, h2, Int.add_zero]

/-- Z3bs, Z3b.  What a ray meets is its spread going in, less its spread coming out, less a sum of squares (Raychaudhuri's
sum).  In closing, out opening: less than nought in all.  And if it meets nought or more outside the quantum part, all
that is lacking lies in that part. -/
theorem Z3b_lack (met outer inner spread_in spread_out squares : Int) (sum : met = spread_in - spread_out - squares)
    (sq : 0 ≤ squares) (closing : spread_in < 0) (opening : 0 < spread_out)
    (parts : met = outer + inner) (before_quanta : 0 ≤ outer) : met < 0 ∧ inner < 0 := by omega

/-- Z3c.  A plain field: weight is half its pace squared and its hill, push is half its pace squared less its hill.  So
weight plus push is never under nought, and neither is push over minus the weight. -/
theorem Z3c_plain (pace hill weight push : Rat) (w : weight = pace * pace / 2 + hill) (p : push = pace * pace / 2 - hill) :
    0 ≤ weight + push ∧ -weight ≤ push := by
  have h : 0 ≤ pace * pace := by
    rcases @Rat.le_total 0 pace with a | a
    · exact Rat.mul_nonneg a a
    · have := Rat.mul_nonneg (show 0 ≤ -pace by grind) (show 0 ≤ -pace by grind)
      grind
  constructor <;> grind

/-- Z3d.  dark, push: the fitted dark energy; cold: the fitted cold dark matter.  A vacuum of weight -push that trades
with cold matter of weight cold + dark + push has the same weight and push in all; the vacuum's weight plus push is
nought, the matter's is its weight, and that is over nought if the fit keeps cold + dark + push so. -/
theorem Z3d_trade (dark push cold vac vac_push cold' : Int) (v : vac = -push) (vp : vac_push = -vac)
    (c : cold' = cold + (dark + push)) (fit : 0 < cold + (dark + push)) :
    vac + cold' = dark + cold ∧ vac_push = push ∧ vac + vac_push = 0 ∧ 0 < cold' := by omega

end RowsF_A
