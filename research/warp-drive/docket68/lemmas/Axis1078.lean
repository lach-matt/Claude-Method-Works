/- Axis1078.lean -- item 1078: what is finite behind AXIS-1078.md.  Lean 4 core only.   Run: lean Axis1078.lean
   Directions 0..3 ours (0 time), 4 the way in, 5 the way to the spot.  axis_1078_lean.py tries the false copies. -/
namespace Axis1078
set_option maxRecDepth 20000

/-! ## 1. The brackets -/
abbrev T := Nat → Nat × Int            -- one number a row at most: column, number
def eta (i : Nat) : Int := [-1, 1, 1, 1, 1, -1].getD i 0
/-- the move that turns direction a into direction b, as a list of rows of six numbers -/
def L (a b : Nat) : List (List Int) :=
  (List.range 6).map fun i => (List.range 6).map fun j =>
    if i == a && j == b then eta b else if i == b && j == a then - eta a else 0
def at' (m : List (List Int)) (i j : Nat) : Int := (m.getD i []).getD j 0
def mul (a b : List (List Int)) : List (List Int) :=
  (List.range 6).map fun i => (List.range 6).map fun j =>
    (List.range 6).foldl (fun s k => s + at' a i k * at' b k j) 0
def lin (x : Int) (a : List (List Int)) (y : Int) (b : List (List Int)) : List (List Int) :=
  (List.range 6).map fun i => (List.range 6).map fun j => x * at' a i j + y * at' b i j
def com (a b : List (List Int)) : List (List Int) := lin 1 (mul a b) (-1) (mul b a)
def zero : List (List Int) := lin 0 (L 0 1) 0 (L 0 1)
def P (i : Nat) := lin 1 (L i 4) 1 (L i 5)          -- a step along way i
def K (i : Nat) := lin 1 (L i 4) (-1) (L i 5)       -- its partner, the four that come for nothing
def S := lin (-1) (L 4 5) 0 (L 4 5)                 -- the change of size, a step in

theorem size_on_steps : (List.range 4).all (fun i => com S (P i) == P i) = true := by decide
theorem size_on_partners : (List.range 4).all (fun i => com S (K i) == lin (-1) (K i) 0 (K i)) = true := by decide
theorem size_on_turns : (List.range 4).all (fun i => (List.range 4).all fun j =>
    i == j || com S (L i j) == zero) = true := by decide
theorem steps_commute : (List.range 4).all (fun i => (List.range 4).all fun j =>
    com (P i) (P j) == zero && com (K i) (K j) == zero) = true := by decide
/-- a partner with the step along its own way gives the change of size: so with our ten no one of the five stays alone -/
theorem partner_gives_size : (List.range 4).all (fun i => com (K i) (P i) == lin (2 * eta i) S 0 S) = true := by decide
theorem partner_gives_turn : (List.range 4).all (fun i => (List.range 4).all fun j =>
    i == j || com (K i) (P j) == lin (-2) (L i j) 0 (L i j) || com (K i) (P j) == lin 2 (L i j) 0 (L i j)) = true := by
  decide

/-! ## 2. Counts -/
theorem fifteen_sorted : 4 + (6 + 1) + 4 = 15 ∧ 6 * 5 / 2 = 15 ∧ 15 * 14 / 2 = 105 ∧ 4 * 1 + 7 * 0 + 4 * (-1 : Int) = 0 := by decide
theorem thirty_six : 9 * 8 / 2 = 36 ∧ 15 + 6 * 3 + 3 = 36 := by decide
theorem twenty_six : 14 + 1 + 11 = 26 ∧ (3 + 8 + 12 + 1) + 2 = 26 ∧ 4 + 10 + 6 + 6 = 26 := by decide
/-- light's own law has no size in it just in four directions -/
theorem light_sizeless (d : Nat) : d - 4 = 0 ∧ 4 ≤ d ↔ d = 4 := by omega
/-- bodies and light under a loose wave and under the weightless one, in sixths -/
theorem three_quarters : (4 + 2 : Nat) = 3 + 3 ∧ 4 * 3 = 3 * 4 ∧ (4 : Nat) ≠ 3 := by decide

/-! ## 3. The line of heights, and what it isn't -/
/-- a table of (logs of) ratios in which every loop comes to nothing is made of steps between heights on one line -/
theorem loops_make_heights (r : Nat → Nat → Int) (h : ∀ i j k, r i j + r j k = r i k) :
    ∃ y : Nat → Int, ∀ i j, r i j = y j - y i :=
  ⟨fun j => r 0 j, fun i j => by have := h 0 i j; show r i j = r 0 j - r 0 i; omega⟩
/-- and the other way round: any heights at all make such a table.  So it tells no value -/
theorem heights_make_loops (y : Nat → Int) (i j k : Nat) : (y j - y i) + (y k - y j) = y k - y i := by omega
/-- M's S makes seven loops; round its loops alone each keeps a factor of its own, so a first loop's heights and a second's
don't compare: both tables are 1 round the loops, and the couple between them differs -/
theorem loops_of_S_alone : 1 + 1 + 4 + 4 + 4 + 6 + 6 = 26 ∧ ∃ u v : Nat → Int,
    (u 1 - u 0 = v 1 - v 0) ∧ (u 3 - u 2 = v 3 - v 2) ∧ (u 2 - u 0 ≠ v 2 - v 0) :=
  ⟨by decide, fun _ => 0, fun n => if n < 2 then 0 else 5, by decide, by decide, by decide⟩
/-- an order needn't be a line: two addresses of the index, neither first -/
theorem index_is_no_line : ¬ ((2, 10).1 ≤ (3, 1).1 ∧ (2, 10).2 ≤ (3, 1).2) ∧ ¬ ((3, 1).1 ≤ (2, 10).1 ∧ (3, 1).2 ≤ (2, 10).2) := by
  decide
/-- an order that is a line and still no number line: first by a, then by b.  No count of small steps gets past one big -/
def before (p q : Nat × Nat) : Prop := p.1 < q.1 ∨ (p.1 = q.1 ∧ p.2 < q.2)
theorem no_count_gets_there (n : Nat) : before (0, n) (1, 0) := Or.inl (by show 0 < 1; omega)

/-! ## 4. Size as a motion -/
/-- its paths never close: a size that doubles at each step never comes back -/
theorem never_back (f : Nat → Int) (h0 : 0 < f 0) (h : ∀ n, f (n + 1) = 2 * f n) : ∀ n, 0 < f n ∧ f 0 < f (n + 1) := by
  intro n
  induction n with
  | zero => exact ⟨h0, by have := h 0; omega⟩
  | succ k ih => have a := h k; have b := h (k + 1); exact ⟨by omega, by omega⟩
/-- a weight that a change of size leaves as it is, is nought -/
theorem sharp_only_if_nought (w : Int) (h : 2 * w = w) : w = 0 := by omega
/-- the kept wave's powers, doubled: k (k - 2) = 15 -/
theorem kept_powers : (List.range 41).all (fun n => let k : Int := (n : Int) - 20
    (k * (k - 2) == 15) == (k == -3 || k == 5)) = true := by decide

/-! ## 5. SIZE and WORLD: names only.  This shows the two words are kept apart, not that such worlds are; those are a24 -/
structure W where
  size : Bool          -- a step in is a change of size of everything, alike at every depth
  held : Bool          -- gravity reaches far in our sky
  wide : Bool          -- one way is wide
def worldOf (w : W) : Bool := w.held && w.wide
theorem neither_holds_the_other :
    (∃ w : W, w.size = true ∧ worldOf w = false) ∧ (∃ w : W, worldOf w = true ∧ w.size = false) :=
  ⟨⟨⟨true, false, true⟩, rfl, rfl⟩, ⟨⟨false, true, true⟩, rfl, rfl⟩⟩
end Axis1078
