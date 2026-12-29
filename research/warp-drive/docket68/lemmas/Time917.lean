/-
Time917.lean: time, the rulers of sharing, and no way back (item 917).  Lean 4, core only, no gaps.
R is any ordered ring (the real numbers among them) unless a field is asked for.
-/
open Lean.Grind
namespace Time917

section Rulers
variable {R : Type} [CommRing R]
/-- the ruler of a cut that runs through the spot (t0, x0): the push about that spot, as a flow on (t, x) -/
def push (t0 x0 : R) (e : R × R) : R × R := (e.2 - x0, e.1 - t0)
/-- the ruler of a moment (t0, x0), for light: the stretch away from it -/
def stretch (t0 x0 : R) (e : R × R) : R × R := (e.1 - t0, e.2 - x0)

/-- Two cuts at one moment, d apart: ruler less ruler is d times the clock's move, wherever one looks. -/
theorem side_by_side (t0 x0 d : R) (e : R × R) :
    ((push t0 x0 e).1 - (push t0 (x0 + d) e).1, (push t0 x0 e).2 - (push t0 (x0 + d) e).2) = (d, 0) := by
  simp only [push, Prod.mk.injEq]; constructor <;> grind
/-- Two moments at one spot, d apart: ruler less ruler is d times the clock's move. -/
theorem one_after_another (t0 x0 d : R) (e : R × R) :
    ((stretch t0 x0 e).1 - (stretch (t0 + d) x0 e).1, (stretch t0 x0 e).2 - (stretch (t0 + d) x0 e).2) = (d, 0) := by
  simp only [stretch, Prod.mk.injEq]; constructor <;> grind
/-- The same by whole moves: shrink about q, then stretch as much about p: what is left is a plain step. -/
theorem two_make_a_step (a b p q x : R) (h : a * b = 1) : p + a * ((q + b * (x - q)) - p) = x + (1 - a) * (p - q) := by
  have : a * (b * (x - q)) = x - q := by rw [← Semiring.mul_assoc, h, Semiring.one_mul]
  grind
/-- Two cuts of the bent bulk, S and S' of length one, at one moment T: S - S' has length 2 - 2 S.S'. -/
theorem gap_length (ss tt st : R) (h1 : ss = 1) (h2 : tt = 1) : ss - 2 * st + tt = 2 - 2 * st := by grind
end Rulers

section Order
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]
/-- ... so it is time-like, and ruler less ruler a clock's move, just when the cuts never meet. -/
theorem clock_if_apart (st : R) (h : 1 < st) : 2 - 2 * st < 0 := by grind
/-- A ray of light: its square distance from the moment grows evenly along it, q + 2 s b.
Far enough out it is inside a cone on one side and outside on the other. -/
theorem ray_in_one (q b s : R) (h1 : q < 2 * (s * (-b))) (h2 : -q < 2 * (s * (-b))) :
    q + 2 * (s * b) < 0 ∧ 0 < q + 2 * ((-s) * b) := by constructor <;> grind
/-- A way made of steps on, any number of them, never ends where it began, by any clock that each step raises. -/
theorem no_way_back {E : Type} (clock : E → R) (way : List E) (a : E)
    (h : List.Pairwise (fun u v => clock u < clock v) (a :: way)) : ∀ z ∈ way, z ≠ a := by
  intro z hz e
  have := (List.pairwise_cons.mp h).1 z hz
  subst e; grind
/-- Out and home by one shared beat, neither leg shorter than nothing: home after the start. -/
theorem home_after (t out back : R) (h1 : 0 < out) (h2 : 0 ≤ back) : t < t + out + back := by grind
/-- A joint to d away (light's time) that comes out s earlier: with light home it makes a loop just when d < s. -/
theorem loop_iff (t s d : R) : t - s + d < t ↔ d < s := by constructor <;> intro h <;> grind
end Order

section Round
/-- In the rolled-up bulk three quarter steps on of the round clock are one quarter step back. -/
def on (p : Int × Int) : Int × Int := (-p.2, p.1)
def back (p : Int × Int) : Int × Int := (p.2, -p.1)
theorem three_on_is_one_back (p : Int × Int) : on (on (on p)) = back p := by simp [on, back]
theorem back_undoes_on (p : Int × Int) : back (on p) = p := by simp [on, back]
end Round

section Keep
variable {F : Type} [Field F]
/-- A move that keeps lengths and stretches a way by k has k k = 1: no stretch of times away from a spot it keeps. -/
theorem no_stretch (q k : F) (hq : q ≠ 0) (h : (k * k) * q = q) : k * k = 1 := by
  have : (k * k - 1) * q = 0 := by grind
  grind
end Keep
end Time917
#print axioms Time917.side_by_side
#print axioms Time917.two_make_a_step
#print axioms Time917.ray_in_one
#print axioms Time917.no_way_back
#print axioms Time917.loop_iff
#print axioms Time917.no_stretch
