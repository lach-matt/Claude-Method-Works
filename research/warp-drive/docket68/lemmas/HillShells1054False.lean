def signs : List (List Int) :=
  [1, -1].flatMap fun a => [1, -1].flatMap fun b => [1, -1].flatMap fun c => [1, -1].map fun d => [a, b, c, d]
def hand : List Int → Int | [a, b, c, d] => a * b * c * d | _ => 0
def long (v : List Int) : List Int := v.map (fun t => t - v.foldl (· + ·) 0 / 2)
def pairs : List (List Int) := [[1,1,0,0],[1,-1,0,0],[0,0,1,1]]
theorem f1 : ∀ s ∈ signs, hand [-s[0]!, s[1]!, s[2]!, s[3]!] = hand s := by decide
theorem f2 : (signs.filter (hand · = 1)).length = 7 := by decide
theorem f3 : ∀ v ∈ signs, long v ∈ signs := by decide
theorem f4 : 16 + 32 + 24 + 8 = 3 ^ 4 := by decide
theorem f5 (a b : Int) (h : 3 * a + 6 * b = 0) : a = -b := by omega
theorem f6 (n : Nat) (h : 2 ≤ n) : 2 * n < 8 ↔ n = 2 := by omega
theorem f7 (h1 h2 x1 x2 e : Int) : h1 * (x1 - e) + h2 * (x2 + e) ≤ h1 * x1 + h2 * x2 := by grind
