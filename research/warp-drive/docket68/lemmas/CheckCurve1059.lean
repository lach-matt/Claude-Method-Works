/- CheckCurve1059.lean (second reader of item 1059). Core only. Two ways that add: the curve's early sums multiply.
   A list of whole numbers holds the strengths at weights 0, 1, 2, ... (a common size is left out). -/
def scale (c : Nat) (l : List Nat) : List Nat := l.map (c * ·)

def add : List Nat → List Nat → List Nat
  | [], m => m
  | l, [] => l
  | a :: l, b :: m => (a + b) :: add l m

/-- both ways open: weights add, strengths multiply -/
def both : List Nat → List Nat → List Nat
  | [], _ => []
  | a :: l, m => add (scale a m) (0 :: both l m)

def A := [1, 1]
def B := [2, 0, 0, 1]
def C := [1, 1, 1]
def D := [3, 0, 0, 0, 1]

/-- Two pairs of fields, each strength nought or over, one and the same curve. -/
theorem same_curve : both (both A B) (both C D) = both (both A C) (both B D) := by decide

/-- And they aren't the same two fields, in either order. -/
theorem other_fields : both A B ≠ both A C ∧ both A B ≠ both B D := by decide

/-- Alike against unlike: (1+x)(2+x) twice against (1+x)(1+x) and (2+x)(2+x). So a curve can't tell that two fields are alike. -/
theorem alike_or_not : both (both [1, 1] [2, 1]) (both [1, 1] [2, 1]) = both (both [1, 1] [1, 1]) (both [2, 1] [2, 1]) ∧
    both [1, 1] [1, 1] ≠ both [2, 1] [2, 1] := by decide
