/- HillShells1054.lean -- item 1054, V: the finite parts of "the hill told in shells".  Lean 4 core only. -/

/-- s and d parts alone: at one distance r the hill is h1*X1 + h2*X2 + ... in the squares X of the values.  Two squares that are both
    above nought can trade an amount e; one of the two trades never goes up.  So no rest stands with two values that aren't nought. -/
theorem no_two_stand (h1 h2 x1 x2 e : Int) :
    h1 * (x1 - e) + h2 * (x2 + e) ≤ h1 * x1 + h2 * x2 ∨ h1 * (x1 + e) + h2 * (x2 - e) ≤ h1 * x1 + h2 * x2 := by
  have a : h1 * (x1 - e) + h2 * (x2 + e) = h1 * x1 + h2 * x2 + (h2 * e - h1 * e) := by grind
  have b : h1 * (x1 + e) + h2 * (x2 - e) = h1 * x1 + h2 * x2 - (h2 * e - h1 * e) := by grind
  omega

def signs : List (List Int) :=
  [1, -1].flatMap fun a => [1, -1].flatMap fun b => [1, -1].flatMap fun c => [1, -1].map fun d => [a, b, c, d]
def hand : List Int → Int | [a, b, c, d] => a * b * c * d | _ => 0

/-- The second g, F1F2F3F4: one mirror turns its sign, two leave it; eight corners have it plus, eight minus. -/
theorem one_mirror_turns : ∀ s ∈ signs, hand [-s[0]!, s[1]!, s[2]!, s[3]!] = -hand s := by decide
theorem two_mirrors_leave : ∀ s ∈ signs, hand [-s[0]!, -s[1]!, s[2]!, s[3]!] = hand s := by decide
theorem eight_and_eight : (signs.filter (hand · = 1)).length = 8 ∧ (signs.filter (hand · = -1)).length = 8 := by decide

/-- The mirror in the long diagonal (values doubled, so that all stay whole): v - (sum v / 2)(1,1,1,1). -/
def long (v : List Int) : List Int := v.map (fun t => t - v.foldl (· + ·) 0 / 2)
def axes : List (List Int) := [[2,0,0,0],[0,2,0,0],[0,0,2,0],[0,0,0,2],[-2,0,0,0],[0,-2,0,0],[0,0,-2,0],[0,0,0,-2]]
/-- It carries each of the eight axis places to a corner, and keeps the 24 places (8 axes, 16 corners) as one set. -/
theorem axes_go_to_corners : ∀ v ∈ axes, long v ∈ signs := by decide
theorem twenty_four_stay : ∀ v ∈ axes ++ signs, long v ∈ axes ++ signs := by decide

/-- Rests, passes and top of the hill of degree 4: 16 + 32 + 24 + 8 + 1 = 3^4. -/
theorem all_places : 16 + 32 + 24 + 8 + 1 = 3 ^ 4 := by decide

/-- Free numbers of an alike, mirrored hill: ways to write n as a sum of 1s, 2s, 3s, 4s, added up to half the degree. -/
def ways (n : Nat) : Nat := ((List.range (n + 1)).flatMap fun d => (List.range (n + 1)).flatMap fun c => (List.range (n + 1)).filter fun b => 4 * d + 3 * c + 2 * b ≤ n).length
def upTo (n : Nat) : Nat := ((List.range (n + 1)).map ways).foldl (· + ·) 0
theorem free_numbers : upTo 2 = 4 ∧ upTo 3 = 7 ∧ upTo 4 = 12 := by decide
/-- Less the bulk's constant and our plane's flatness: 2, 5, 10.  Mirrored but unlike: 15 = 1 + 4 pushes + 4 widths + 6 touches. -/
theorem what_is_left : upTo 2 - 2 = 2 ∧ upTo 3 - 2 = 5 ∧ upTo 4 - 2 = 10 ∧ 1 + 4 + 4 + 6 = 15 := by decide

/-- The nine cut by a g in 3 and 6: shifts 2 and -1 keep the mean; so 3 moves twice as far as 6, the other way. -/
theorem mean_kept (a b : Int) (h : 3 * a + 6 * b = 0) : a = -2 * b := by omega
/-- Long waves in eight ways: a field weighs 3, so among the powers from 2 on only the square grows. -/
theorem only_the_square (n : Nat) (h : 2 ≤ n) : 3 * n < 8 ↔ n = 2 := by omega
