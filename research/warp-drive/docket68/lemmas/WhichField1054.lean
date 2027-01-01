/- Which shell is which field (item 1054, helper Y).  Lean 4 core only; finite counts. -/
set_option maxRecDepth 20000

/-- the 22 ways in which a turning of three ways can act on eight directions: sizes of the pieces -/
def ways : Nat → Nat → Nat → List (List Nat)
  | 0, _, _ => [[]]
  | _, 0, _ => []
  | fuel + 1, top + 1, n =>
      (if n = 0 then [[]] else
        (if top + 1 ≤ n then (ways fuel (top + 1) (n - (top + 1))).map (fun r => (top + 1) :: r) else [])
        ++ (ways fuel top n))

/-- weights of a piece of k, moved up by 8 so that they stay whole and above nought -/
def piece (k : Nat) : List Nat := (List.range k).map (fun i => 8 + 2 * i + 1 - k)
def weights (p : List Nat) : List Nat := (p.map piece).flatten
def pairs : List Nat → List Nat
  | [] => []
  | x :: r => (x :: r).map (fun y => x + y) ++ pairs r
def howMany (v : Nat) (l : List Nat) : Nat := (l.filter (fun x => x == v)).length

/-- 1+3+5+7+9+11 once each: weight 2k (moved up by 16) turns up 6 - k times -/
def oddsOnce (l : List Nat) : Bool :=
  (List.range 6).all (fun k => howMany (16 + 2 * k) l == 6 - k)

theorem twentytwo : ((ways 20 8 8).filter (fun p => p.sum == 8)).eraseDups.length = 22 := by decide

/-- gravity's 36 parts in eight directions never come as 1+3+5+7+9+11, however three ways turn them -/
theorem no_six_shells :
    (((ways 20 8 8).filter (fun p => p.sum == 8)).any (fun p => oddsOnce (pairs (weights p)))) = false := by decide

/-- our three ways: one piece of 3, five of 1; 36 parts, one of order 2, five of order 1, sixteen of order 0 -/
theorem ours : let l := pairs (weights [3, 1, 1, 1, 1, 1])
    (l.length, howMany 20 l, howMany 18 l - howMany 20 l, howMany 16 l - howMany 18 l) = (36, 1, 5, 16) := by decide

def sq (n : Nat) : Nat := n * n
def c3 (n : Nat) : Nat := (n + 1) * (n + 2) * (n + 3) / 6
def add (f : Nat → Nat) (n : Nat) : Nat := ((List.range n).map f).sum

/-- two sets of hydrogen's places, step by step, count just as many as one weightless field of each own spin (to step 15) -/
theorem two_sets : ∀ N < 16,
    add (fun n => sq n * sq (N - n)) (N + 1) + add (fun s => if s + 3 ≤ N then sq s * c3 (N - s - 3) else 0) N
      = add (fun s => if s + 2 ≤ N then sq (s + 1) * c3 (N - s - 2) else 0) N := by decide

/-- stop at own spin four and the count fails at step seven -/
theorem not_if_it_stops_at_g :
    add (fun n => sq n * sq (7 - n)) 8 + add (fun s => if s + 3 ≤ 7 then sq s * c3 (7 - s - 3) else 0) 5
      ≠ add (fun s => if s + 2 ≤ 7 then sq (s + 1) * c3 (7 - s - 2) else 0) 5 := by decide

theorem hidden : 11 * 1 + 4 * 4 + 1 * 9 = 36 ∧ 1 + 9 + 25 + 10 = 45 ∧ 1 + 3 + 5 + 7 + 9 = 25 := by decide

/-- four hidden ways or fewer have under twelve turnings -/
theorem too_few_turnings : ∀ n < 5, n * (n + 1) / 2 < 1 + 3 + 8 := by decide

/-- by n + l the first orbit of the fifth kind is element 121: two seats a place, rows one to eight before it -/
theorem before_g : ((List.range 9).map (fun r => ((List.range r).filter (fun l => r ≥ 2 * l + 1)).foldl
    (fun a l => a + 2 * (2 * l + 1)) 0)).sum + 1 = 121 := by decide
