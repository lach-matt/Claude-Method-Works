/- CheckNext948.lean -- second reader of NEXT36-947, POP-948, HOLES-948, STEP-943.  Lean 4 core only.
   Rooms are slopes (depth, wall 1, wall 2, wall 3) with a height at our place; the bulk's stretch at a spot is the
largest of them. -/
namespace CheckNext948

/-! ### 1. One constant: a single stray room is never steeper than ours in all four ways, a crowd fills all four -/

abbrev Room := Int × Int × Int × Int × Int                 -- height at our place, and four slopes
def at_ (r : Room) (x : Int × Int × Int × Int) : Int := r.1 + r.2.1 * x.1 + r.2.2.1 * x.2.1 + r.2.2.2.1 * x.2.2.1
    + r.2.2.2.2 * x.2.2.2
def steep (r : Room) : Int := r.2.1 * r.2.1 + r.2.2.1 * r.2.2.1 + r.2.2.2.1 * r.2.2.2.1 + r.2.2.2.2 * r.2.2.2.2
def sg : List Int := [1, -1]
def ours : List Room := (sg.flatMap fun a => sg.flatMap fun b => sg.flatMap fun c => sg.map fun d =>
    (4, a, 2 * b, 2 * c, 2 * d))
def theirs : List Room := [(3, 2, -1, 2, 2), (1, 2, 1, 2, 2), (3, 2, 2, -1, 2), (3, 2, 2, 2, -1)]
def spot : Int × Int × Int × Int := (4, 1, 1, 1)
def det3 (a b c d e f g h i : Int) : Int := a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)

/-- all twenty rooms are alike steep, and the four new ones lie under ours at our own place -/
theorem one_constant : (∀ r ∈ ours ++ theirs, steep r = 13) ∧ (∀ r ∈ theirs, at_ r (0, 0, 0, 0) < 4) := by decide
/-- **off us in all four ways our room and the four new ones are level, and all others lie lower: a place** -/
theorem five_rooms_meet : (∀ r ∈ theirs, at_ r spot = 14) ∧ at_ (4, 1, 2, 2, 2) spot = 14 ∧
    (∀ r ∈ ours, r ≠ (4, 1, 2, 2, 2) → at_ r spot < 14) := by decide
/-- the four differences from ours, (1,-3,0,0), (1,-1,0,0), (1,0,-3,0), (1,0,0,-3), don't lie in one plane: a point,
not a line -/
theorem a_point : 1 * det3 (-1) 0 0 0 (-3) 0 0 0 (-3) - (-3) * det3 1 0 0 1 (-3) 0 1 0 (-3) ≠ 0 := by decide

/-! ### 2. That all others are weaker needs outward pushes, and no one constant -/

theorem outward_is_weaker (f : Nat → Int) (start : f 0 ≤ f 1) (out : ∀ n, f (n + 1) - f n ≤ f (n + 1 + 1) - f (n + 1)) :
    ∀ n, f 0 ≤ f n := by
  have up : ∀ n, 0 ≤ f (n + 1) - f n := by
    intro n
    induction n with
    | zero => show 0 ≤ f 1 - f 0; omega
    | succ n ih => have := out n; omega
  intro n
  induction n with
  | zero => exact Int.le_refl _
  | succ n ih => have := up n; omega

/-- with one sheet that pulls inward one constant is kept, and a place beyond is as strong as we again -/
theorem inward_breaks_it : ∃ f : Nat → Int, f 0 = 1 ∧ (∀ n, (f (n + 1) - f n) * (f (n + 1) - f n) = 1) ∧ f 2 = f 0 :=
  ⟨fun n => if n % 2 = 0 then 1 else 2, by decide, by intro n; simp only; split <;> split <;> omega, by decide⟩

/-! ### 3. The four ways add, they don't multiply: a place on the slant is stronger than the product rule has it -/

theorem ways_add (a b : Nat) : 1 + a + b ≤ (1 + a) * (1 + b) := by
  have : (1 + a) * (1 + b) = 1 + a + b + a * b := by grind
  omega
theorem and_strictly (a b : Nat) (ha : 0 < a) (hb : 0 < b) : 1 + a + b < (1 + a) * (1 + b) := by
  have h : (1 + a) * (1 + b) = 1 + a + b + a * b := by grind
  have := Nat.mul_pos ha hb; omega

/-! ### 4. "A drop is a plane" holds for kinds that only open; one that closes when its parts come free can make a
drop too -/

def openAt (ks : List (Nat × Nat)) (T : Nat) : Nat := (ks.filter fun k => decide (k.1 ≤ T) && decide (T < k.2)).length
theorem a_drop_without_a_plane : ∃ ks : List (Nat × Nat), ∃ T T', T < T' ∧ openAt ks T' < openAt ks T :=
  ⟨[(1, 5), (1, 5), (1, 5), (5, 99), (5, 99)], 2, 6, by decide⟩

/-! ### 5. Three alike or none: what a further wall takes along one line is taken from two pairs of three -/

theorem never_alone (x : Int) (h : 2 * (6 : Int) - ((6 - x) + (6 - x)) = 0) : x = 0 := by omega

end CheckNext948
--BAD theorem b1 : (∀ r ∈ CheckNext948.theirs, CheckNext948.at_ r (4, 1, 1, 1) = 13) := by decide
--BAD theorem b2 : (∀ r ∈ CheckNext948.ours, CheckNext948.at_ r (4, 1, 1, 1) < 14) := by decide
--BAD theorem b3 (f : Nat → Int) (out : ∀ n, f (n + 1) - f n ≤ f (n + 2) - f (n + 1)) : ∀ n, f 0 ≤ f n := by intro n;
--+ induction n with | zero => exact Int.le_refl _ | succ n ih => have := out n; omega
--BAD theorem b4 (a b : Nat) : (1 + a) * (1 + b) ≤ 1 + a + b := by have h : (1 + a) * (1 + b) = 1 + a + b + a * b :=
--+ (by grind); omega
--BAD theorem b5 (a b : Nat) : 1 + a + b < (1 + a) * (1 + b) := by have h : (1 + a) * (1 + b) = 1 + a + b + a * b :=
--+ (by grind); omega
--BAD theorem b6 : CheckNext948.openAt [(1, 99), (1, 99), (5, 99)] 6 < CheckNext948.openAt [(1, 99), (1, 99), (5,
--+ 99)] 2 := by decide
--BAD theorem b7 (x : Int) (h : 2 * (6 : Int) - ((6 - x) + (6 + x)) = 0) : x = 0 := by omega
--BAD theorem b8 : (∀ r ∈ CheckNext948.theirs, CheckNext948.steep r = 12) := by decide
