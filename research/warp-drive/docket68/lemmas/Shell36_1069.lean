/- Shell36_1069.lean -- item 1069, C: the finite parts of "gravity's 36, the table's 36 and the g".  Lean 4 core only. -/
set_option maxRecDepth 20000

/-- A kind is a pair (a, b), twice its two spins: s (0,0), p (1,1), d (2,2), f (3,3), g (4,4).  `has a b k`: is k in a with b? -/
def one (a b k : Nat) : Bool := (a + b + k) % 2 == 0 && (if a ≤ b then b - a else a - b) ≤ k && k ≤ a + b
def has (a b k : Nat) : Bool := one a b k
def kinds : List Nat := [0, 1, 2]

/-- Of the kinds that gravity's 36 have, only a d with a d holds a g; a p with a d holds the f; nothing past the g. -/
theorem g_only_from_two_ds : ∀ a ∈ kinds, ∀ b ∈ kinds, has a b 4 = (a == 2 && b == 2) := by decide
theorem f_only_from_p_and_d : ∀ a ∈ kinds, ∀ b ∈ kinds, has a b 3 = ((a == 1 && b == 2) || (a == 2 && b == 1)) := by decide
theorem nothing_past_g : ∀ a ∈ kinds, ∀ b ∈ kinds, ∀ k ∈ [5, 6, 7, 8], has a b k = false := by decide
theorem sizes : 11 * 1 + 4 * 4 + 1 * 9 = 36 ∧ 1 + 9 + 25 + (5 + 5) = 45 ∧ 3 + 3 + 15 + 15 = 36 ∧ 45 + 36 = 9 * 9 := by decide

/-- Push labels of the sheets, times four: 4 e_a e_a - 1.  At which of the 81 places do those of the sheets there cancel? -/
def lab (a i : Nat) : Int := if a = i then 3 else -1
def places : List (List Nat) :=
  [0, 1, 2].flatMap fun a => [0, 1, 2].flatMap fun b => [0, 1, 2].flatMap fun c => [0, 1, 2].map fun d => [a, b, c, d]
def tot (p : List Nat) (i : Nat) : Int := ([0, 1, 2, 3].map fun a => if p[a]! = 0 then lab a i else 0).foldl (· + ·) 0
def sheets (p : List Nat) : Nat := (p.filter (· = 0)).length
theorem cancel_where : ∀ p ∈ places, ([0, 1, 2, 3].all fun i => tot p i == 0) = (sheets p == 0 || sheets p == 4) := by decide
theorem seventeen : (places.filter fun p => [0, 1, 2, 3].all fun i => tot p i == 0).length = 17 := by decide

/-- The box g as a table T, times six, and what label with label adds up to, Q = T + (1/3) one on the nine: times 48, all 256 entries. -/
def d (i j : Nat) : Int := if i = j then 1 else 0
def T6 (i j k l : Nat) : Int := (if i = j ∧ j = k ∧ k = l then 6 else 0) - (d i j * d k l + d i k * d j l + d i l * d j k)
def Q16 (i j k l : Nat) : Int := ([0, 1, 2, 3].map fun a => (if i = j then lab a i else 0) * (if k = l then lab a k else 0)).foldl (· + ·) 0
def four : List Nat := [0, 1, 2, 3]
theorem labels_make_the_box_g : ∀ i ∈ four, ∀ j ∈ four, ∀ k ∈ four, ∀ l ∈ four,
    3 * Q16 i j k l = 8 * T6 i j k l + 8 * (d i k * d j l + d i l * d j k) - 4 * d i j * d k l := by decide

/-- The box g cuts the nine: a size moves by 2/3, an askew part by -1/3 (here times six: 4 and -2). -/
def act (h : Nat → Nat → Int) (i j : Nat) : Int := (four.map fun k => (four.map fun l => T6 i j k l * h k l).foldl (· + ·) 0).foldl (· + ·) 0
def size01 (i j : Nat) : Int := if i = j then (if i = 0 then 1 else if i = 1 then -1 else 0) else 0
def askew01 (i j : Nat) : Int := if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) then 1 else 0
theorem cuts_three_and_six : ∀ i ∈ four, ∀ j ∈ four, act size01 i j = 4 * size01 i j ∧ act askew01 i j = -2 * askew01 i j := by decide

/-- The same 36 moves in an atom's letters (quanta, dial): 4 up one shell, 8 stay, 4 down, 20 break the dial. -/
def letters : List (Int × Int) := [(1, 1), (1, 1), (1, -1), (1, -1), (-1, -1), (-1, -1), (-1, 1), (-1, 1)]
def moves : List (Int × Int) :=
  (List.range 8).flatMap fun i => ((List.range 8).filter (i ≤ ·)).map fun j => (letters[i]!.1 + letters[j]!.1, letters[i]!.2 + letters[j]!.2)
theorem atom_steps : (moves.filter (· = (2, 0))).length = 4 ∧ (moves.filter (· = (0, 0))).length = 8 ∧ (moves.filter (· = (-2, 0))).length = 4
    ∧ (moves.filter (·.2 ≠ 0)).length = 20 ∧ moves.length = 36 := by decide

/-- A quarter turn of an atom's dial leaves no spot where it is but the middle: no single room can keep it. -/
theorem dial_moves_every_room (a b c e : Int) (h1 : -b = a) (h2 : a = b) (h3 : -e = c) (h4 : c = e) : a = 0 ∧ b = 0 ∧ c = 0 ∧ e = 0 := by omega
theorem other_hand_too (a b c e : Int) (h1 : -b = a) (h2 : a = b) (h3 : e = c) (h4 : -c = e) : a = 0 ∧ b = 0 ∧ c = 0 ∧ e = 0 := by omega

/-- Marks: our ten offer at most two places to take up hidden marks, the sixteen three, the hidden ten four; a g asks for four. -/
theorem marks : ¬ 4 ≤ 0 + 2 ∧ ¬ 4 ≤ 1 + 2 ∧ 4 ≤ 2 + 2 ∧ 36 - (4 * 8 - 6 + 1) = 9 ∧ 10 - 1 = 9 := by decide

/-- Three free waves, any law: four like marks z are to be taken up; slopes and z itself can't, the third wave has as many marks as it has. -/
theorem takes_four_marks (marks : Nat) : 4 ≤ marks ↔ ¬ marks ≤ 3 := by omega
theorem gravity_has_two : ¬ 4 ≤ 2 := by decide

/-- Blanks that a kind leaves before it opens: 6, 30, 70, 126; open cells in the first seven rows by name: 210 - 118 = 92. -/
def blanks (l : Nat) : Nat := (2 * l - 1) * (2 * (2 * l + 1))
theorem charts : blanks 1 = 6 ∧ blanks 1 + blanks 2 = 36 ∧ blanks 1 + blanks 2 + blanks 3 = 106 ∧ blanks 4 = 126
    ∧ blanks 1 + blanks 2 + blanks 3 + blanks 4 = 232 := by decide
theorem ninety_two : 2 + 8 + 18 + 32 + 50 + 50 + 50 - 118 = 92 ∧ 232 - 92 - 1 = 5 + 20 + 42 + 72 := by decide

/-- The g's share of the pace beside the round part, -(4/7)(1/n - 1/2), n sheets off: -2/7, 0, 2/21, 1/7 (told in 42nds). -/
theorem shares : ([1, 2, 3, 4].map fun n : Int => -(4 * 6) * (2 - n) / (2 * n) ) = [-12, 0, 4, 6] := by decide
