/-! Second reader, items 1054 and 1058. Whole numbers behind five statements of `CHECK-SHELLS-1054.md`. Lean core only. -/

/-- s and d alone: where two and more values stand and the hill is level on its skin, the d weights of all that stand
    are alike; if all four stand they add to nought, so each is nought and the whole skin is level: no single rest. -/
theorem inner_level (a b c d : Int) (h1 : a = b) (h2 : b = c) (h3 : c = d) (h : a + b + c + d = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by omega

/-- The wave of degree 6, 16 sum F^6 - 20 r^2 sum F^4 + 5 r^6, is alike at a corner (1,1,1,1) and on an axis (2,0,0,0). -/
def six (a b c d : Int) : Int :=
  16 * (a^6 + b^6 + c^6 + d^6) - 20 * (a^2 + b^2 + c^2 + d^2) * (a^4 + b^4 + c^4 + d^4) + 5 * (a^2 + b^2 + c^2 + d^2)^3
theorem corner_is_axis : six 1 1 1 1 = six 2 0 0 0 := by decide
theorem but_not_a_pair : six 1 1 1 1 * 8 ≠ six 2 2 0 0 := by decide

/-- Numbers left at degree 4: all alike, one apart, all unlike; the constant and a flat plane take two. -/
theorem numbers_left : (1 + 1 + 2 - 2, 1 + 2 + 4 - 2, 1 + 4 + 10 - 2) = (2, 5, 13) := by decide

/-- Places of an atom in n ways, shell l: harmonics in d = n + 1 directions, C(d+l-1, l) - C(d+l-3, l-2). -/
def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)
def shell (d l : Nat) : Nat := choose (d + l - 1) l - (if 2 ≤ l then choose (d + l - 3) (l - 2) else 0)
theorem our_atom : (List.range 5).map (shell 4) = [1, 4, 9, 16, 25] := by decide
theorem atom_in_six_ways : (List.range 5).map (shell 7) = [1, 7, 27, 77, 182] := by decide

def sum (n : Nat) (f : Nat → Nat) : Nat := (List.range n).foldl (fun s i => s + f i) 0
/-- pairs out of two sets, step n; and one weightless wave for each own spin up to top -/
def pairs (d n : Nat) : Nat := sum (n + 1) fun i => shell d i * shell d (n - i)
def spins (d top n : Nat) : Nat :=
  sum (n + 1) (fun s => if s ≤ top then shell d s * choose (n - s + d - 1) (d - 1) else 0)
    - sum (n - 1) (fun j => if j + 1 ≤ top then shell d j * choose (n - j - 2 + d - 1) (d - 1) else 0)
theorem five_directions : ∀ n, n < 7 → pairs 4 n = spins 4 99 n := by decide
theorem eight_directions : ∀ n, n < 6 → pairs 7 n = spins 7 99 n := by decide
/-- stop at own spin four, the g, and the count fails at the next step -/
theorem not_up_to_the_g : pairs 4 5 ≠ spins 4 4 5 := by decide
