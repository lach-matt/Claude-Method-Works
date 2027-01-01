/- CHECK-SHAREDCOUNT-998, second reading of the count of shared bits. Lean 4, core only.
   One statement for any two parts A, B of one whole; the README's hole is one case of it. Shared bits are told in whole
   numbers. What the steps use is mathematics of entropies (recalled; tried in check_sharedcount_998.py, k01, k08). -/

/-- From s shared beforehand, c bits' worth passing either way, each side free to do what it likes alone. -/
inductive Trip : Nat → Nat → Nat → Prop
  | start (s : Nat) : Trip s s 0
  | alone {s a b c : Nat} (t : Trip s a c) (le : b ≤ a) : Trip s b c
  | pass  {s a b c : Nat} (t : Trip s a c) (le : b ≤ a + 1) : Trip s b (c + 1)

theorem count {s e c : Nat} (t : Trip s e c) : e ≤ s + c := by
  induction t with
  | start => omega
  | alone _ le ih => omega
  | pass _ le ih => omega

/-- The general line: shared afterwards ≤ shared beforehand + passed; and if A has room R, never more than R; and what A
    tells by itself fits in beside it. -/
theorem general {s e c R told : Nat} (t : Trip s e c) (room : told + e ≤ R) : e ≤ s + c ∧ e ≤ R ∧ told ≤ R - e := by
  have := count t; omega

/-- The README's own hole: beforehand = partners here k + what n's sky and ours had already s0; passed = the glow g. -/
theorem readme {s0 k g e N told : Nat} (t : Trip (s0 + k) e g) (room : told + e ≤ N) : e ≤ s0 + k + g ∧ e ≤ N ∧ told ≤ N - e :=
  general t room

/-- Nothing shared beforehand but the partners is a premise: with s0 = 1, k = g = 0 one bit can be shared. -/
theorem beforehand_counts : ∃ e, Trip (1 + 0) e 0 ∧ ¬ e ≤ 0 + 0 := ⟨1, .start 1, by omega⟩

/-- README whole at n by itself in its own hole: nothing at all is shared with our side, glow included. -/
theorem whole_shares_nought (N e : Nat) (room : N + e ≤ N) : e = 0 := by omega
/-- To have both, all told and all shared, takes twice the room. -/
theorem both_take_twice (N R : Nat) (room : N + N ≤ R) : 2 * N ≤ R := by omega
/-- The light's own count stands in for the room, whatever hole it falls into: written on light of N bits that has a partner
    here for each bit, the README tells nothing at n by itself. -/
theorem paired_light_tells_nought (N told k count : Nat) (light : told + k ≤ count) (own : count = N) (pairs : k = N) :
    told = 0 := by omega

/-- An edge that looks empty: each pair born adds at least a of u units. Then no more than N·u/a pairs fit. -/
theorem edge_stops (a u N : Nat) (f : Nat → Nat) (rise : ∀ n, f n + a ≤ f (n + 1)) (top : ∀ n, f n ≤ N * u) (n : Nat) :
    n * a ≤ N * u := by
  have h : ∀ n, n * a ≤ f n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => have := rise n; rw [Nat.succ_mul]; omega
  exact Nat.le_trans (h n) (top n)

/- Small wholes worked out by the kernel: entropy = rank of a part's columns less its size (X, Z columns over the checks). -/
def put (fuel : Nat) (v : Nat) (base : List Nat) : List Nat :=
  match fuel with
  | 0 => base
  | n + 1 => if v = 0 then base else
    match base.find? (fun b => Nat.log2 b == Nat.log2 v) with
    | none => v :: base
    | some b => put n (v ^^^ b) base
def ent (part : List (Nat × Nat)) : Int :=
  ((part.foldl (fun b q => put 9 q.2 (put 9 q.1 b)) []).length : Int) - part.length
def twiceShared (a b : List (Nat × Nat)) : Int := ent a + ent b - ent (a ++ b)

/- a pair: checks 1, 2: first (X = 1, Z = 2), second (X = 1, Z = 2); the next pair uses checks 4, 8 -/
example : twiceShared [(1, 2)] [(1, 2)] = 2 := by decide
/- n's own sky has half a pair with us; the README's thing (blank, check 4) shares nought, and after a swap at n one bit -/
example : twiceShared [(0, 4)] [(1, 2)] = 0 ∧ twiceShared [(1, 2)] [(1, 2)] = 2 ∧ twiceShared [(0, 4), (1, 2)] [(1, 2)] = 2 := by decide
/- a skin that holds a share of each side: in–s1, us–s2. One bit out to each side adds two -/
example : twiceShared [(1, 2)] [(4, 8)] = 0 ∧ twiceShared [(1, 2), (4, 8)] [(4, 8), (1, 2)] = 4 := by decide
