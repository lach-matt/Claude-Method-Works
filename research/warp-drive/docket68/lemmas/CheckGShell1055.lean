/- Second reading of 1055 to 1060: the finite part. Core only. Rooms and waves 0 to 15, as in the page's own file:
   bit i of a wave: whether it is cut along way i; 15 is cut along all four; way 3 is the one across our plane. -/
def par (n : Nat) : Nat := (n % 2 + n / 2 % 2 + n / 4 % 2 + n / 8 % 2) % 2
def sg (A s : Nat) : Int := if par (A &&& s) = 0 then 1 else -1
def total (f : Nat → Int) : Int := ((List.range 16).map f).foldl (· + ·) 0

/-- Forget way i: a sum is still told just if its wave isn't cut along way i. So eight are kept, eight lost, for each way. -/
theorem told_without : ∀ i < 4, ∀ A < 16, (∀ s < 16, sg A (s ^^^ 2 ^ i) = sg A s) ↔ A / 2 ^ i % 2 = 0 := by decide +kernel
theorem eight_lost : ∀ i < 4, ((List.range 16).filter (fun A => A / 2 ^ i % 2 = 1)).length = 8 := by decide +kernel
/-- Lost whichever way is forgotten: the last, and it alone. -/
theorem lost_every_time : ∀ A < 16, (∀ i < 4, A / 2 ^ i % 2 = 1) ↔ A = 15 := by decide +kernel

/-- What tells the two sides of our plane apart as wholes: the wave cut across our plane alone, and no other. -/
theorem sides_as_wholes : ∀ A < 16, total (fun s => sg A s * sg 8 s) ≠ 0 ↔ A = 8 := by decide +kernel
/-- The cut g is alike under our plane's mirror and one wall's done together, and not under our plane's alone. -/
theorem two_mirrors : (∀ s < 16, sg 15 (s ^^^ 9) = sg 15 s) ∧ ∀ s < 16, sg 15 (s ^^^ 8) = - sg 15 s := by decide +kernel

/-- Two places, squares of their three walls' ways in sixths: (1, 1, 4), past three walls, and (3, 3, 0), past two. The sum
    and the sum of squares agree, so each wave below degree six does (walls alike, mirrored); the product doesn't. -/
theorem past_three_reads_as_two : 1 + 1 + 4 = 3 + 3 + 0 ∧ 1*1 + 1*1 + 4*4 = 3*3 + 3*3 + 0*0 ∧ 1*1*4 ≠ 3*3*0 := by decide

/-- Alike things, one place after another: on a line never degree four; in four ways one place, then four: five reach it. -/
def onLine (n : Nat) : Nat := n * (n - 1) / 2
def inFour (n : Nat) : Nat := if n ≤ 1 then 0 else if n ≤ 5 then n - 1 else 4 + 2 * (n - 5)     -- up to fifteen
theorem five_reach_four : inFour 5 = 4 ∧ (∀ n < 16, inFour n = 4 ↔ n = 5) ∧ ∀ n < 16, onLine n ≠ 4 := by decide

#print axioms told_without
#print axioms sides_as_wholes
