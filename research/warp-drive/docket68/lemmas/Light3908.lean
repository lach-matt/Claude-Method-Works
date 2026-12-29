/- LIGHT3-908: the algebra of the light with three marks.  Lean 4, core only.  Weights and pushes in halves of the field's own square. -/

/-- A field of k legs in d directions: legs push +1, the others -1 (with the sign of time's row): the sum is k - (d - k).
    It is nought just when d = 2k. -/
theorem no_trace (k d : Int) : k - (d - k) = 0 ↔ 2 * k = d := by omega

/-- In eight that is four legs, three marks, and no other number. -/
theorem in_eight (k : Int) (h : k - (8 - k) = 0) : k = 4 := by omega

/-- All lists of n entries out of l, in order. -/
def pick : Nat → List Int → List (List Int)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | n + 1, x :: l => (pick n l).map (x :: ·) ++ pick (n + 1) l

def prod (l : List Int) : Int := l.foldl (· * ·) 1
def total (l : List Int) : Int := l.foldl (· + ·) 0

/-- Half a turn in one plane of the six ways across a wave. -/
def half : List Int := [-1, -1, 1, 1, 1, 1]

/-- Signs of this light's 20 ways under it, and of gravity's: pairs, the six squares, less the trace. -/
def light : List Int := (pick 3 half).map prod
def grav : List Int := (pick 2 half).map prod ++ [1, 1, 1, 1, 1]

theorem twenty : light.length = 20 ∧ grav.length = 20 := by decide

theorem sums : total light = -4 ∧ total grav = 4 := by decide

def ups (l : List Int) : Nat := (l.filter (· == 1)).length
def downs (l : List Int) : Nat := (l.filter (· == -1)).length

/-- Ways that keep their sign, and ways that turn it: 12 and 8 for gravity, 8 and 12 for this light. A map that keeps with the
    turn would have to carry like onto like, so there is none, one to one. -/
theorem grav_split : (ups grav, downs grav) = (12, 8) := by decide
theorem light_split : (ups light, downs light) = (8, 12) := by decide

/-- One table: 8 + 8 squared, its whole-turn half. -/
theorem table : 20 + 20 + 3 * 15 + 6 * 6 + 7 = 128 ∧ 2 * 128 = (8 + 8) * (8 + 8) := by decide

/-- The field's numbers by legs in our four. -/
theorem seventy : 1 * 1 + 4 * 4 + 6 * 6 + 4 * 4 + 1 * 1 = 70 := by decide

/-- Its sheets miss our place, the one-mark light's magnets meet it at points (seven directions of space). -/
theorem miss : 2 + 3 < 7 ∧ 4 + 3 = 7 := by decide

/-- N steps weigh w/V: a wider room b > a weighs less (written across). -/
theorem runs_off (w a b : Int) (hw : 0 < w) (h : a < b) : w * a < w * b := Int.mul_lt_mul_of_pos_left h hw

/-- A lump of weight r, trace nought, pull r along ours: the outside pushes add to 4 r, so nothing stands by itself. -/
theorem lump (r p : Int) (h : -r + 3 * (-r) + p = 0) : p = 4 * r := by omega

/-- With no trace and no push above the weight, the six pushes along a sheet never add up to a pull. -/
theorem no_sheet (w pn s : Int) (h : -w + s + pn = 0) (d : pn ≤ w) : 0 ≤ s := by omega
