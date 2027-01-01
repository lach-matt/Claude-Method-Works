/-! Cannots1057.lean (item 1057, B).  Lean 4 core only.
  cone_fixes        : a table of 64 whole numbers that is nought along 35 rays of the cone is the cone's own, times a number
  cone_needs_each   : leave one ray out and another table passes
  two_split         : two different readings of the hill need 4 + 4 ways without slope (the count behind "one reading only")
  joined_sixteen    : the sixteen sign patterns, joined, stay sixteen
  kept_one          : who has the sums for fifteen patterns can't tell the sixteenth's (two sharings that differ there alone)
  blind             : answers that are the same for all sizes give no size
  ladder            : n noes to halves leave a room of 1/2^n, never one value
-/
namespace Cannots1057

abbrev Table := Fin 8 → Fin 8 → Int

/-- h(v,v) for v = (1, ±e_i), i = 1..7, and v = (5, 3 e_i + 4 e_j), written out for a mirrored table. -/
structure Nought (h : Table) : Prop where
  sym   : ∀ a b, h a b = h b a
  plus  : ∀ i : Fin 8, i ≠ 0 → h 0 0 + 2 * h 0 i + h i i = 0
  minus : ∀ i : Fin 8, i ≠ 0 → h 0 0 - 2 * h 0 i + h i i = 0
  mixed : ∀ i j : Fin 8, i ≠ 0 → j ≠ 0 → i < j →
            25 * h 0 0 + 30 * h 0 i + 40 * h 0 j + 9 * h i i + 16 * h j j + 24 * h i j = 0

/-- the cone's own table: −1, +1, …, +1 -/
def eta (a b : Fin 8) : Int := if a = b then (if a = 0 then -1 else 1) else 0

theorem time_space (h : Table) (H : Nought h) (i : Fin 8) (hi : i ≠ 0) : h 0 i = 0 := by
  have p := H.plus i hi; have m := H.minus i hi; omega

theorem diag (h : Table) (H : Nought h) (i : Fin 8) (hi : i ≠ 0) : h i i = - h 0 0 := by
  have p := H.plus i hi; have m := H.minus i hi; omega

theorem off (h : Table) (H : Nought h) (i j : Fin 8) (hi : i ≠ 0) (hj : j ≠ 0) (hij : i < j) : h i j = 0 := by
  have x := H.mixed i j hi hj hij
  have a := time_space h H i hi; have b := time_space h H j hj
  have c := diag h H i hi; have d := diag h H j hj
  omega

theorem cone_fixes (h : Table) (H : Nought h) : ∀ a b, h a b = (- h 0 0) * eta a b := by
  intro a b
  unfold eta
  by_cases hab : a = b
  · subst hab
    by_cases ha : a = 0
    · subst ha; simp
    · simp [ha]; exact diag h H a ha
  · simp [hab]
    by_cases ha : a = 0
    · subst ha; exact time_space h H b (fun e => hab e.symm)
    · by_cases hb : b = 0
      · subst hb; rw [H.sym]; exact time_space h H a ha
      · rcases Nat.lt_or_ge a.val b.val with l | g
        · exact off h H a b ha hb l
        · have l : b < a := by
            have : a.val ≠ b.val := fun e => hab (Fin.ext e)
            show b.val < a.val
            omega
          rw [H.sym]; exact off h H b a hb ha l

/-- with the ray (5, 3 e₁ + 4 e₂) left out this table passes all the others, and it isn't the cone's -/
def odd12 (a b : Fin 8) : Int := if (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 1) then 1 else 0

theorem cone_needs_each :
    (∀ i : Fin 8, i ≠ 0 → odd12 0 0 + 2 * odd12 0 i + odd12 i i = 0) ∧
    (∀ i : Fin 8, i ≠ 0 → odd12 0 0 - 2 * odd12 0 i + odd12 i i = 0) ∧
    (∀ i j : Fin 8, i ≠ 0 → j ≠ 0 → i < j → ¬ (i = 1 ∧ j = 2) →
       25 * odd12 0 0 + 30 * odd12 0 i + 40 * odd12 0 j + 9 * odd12 i i + 16 * odd12 j j + 24 * odd12 i j = 0) ∧
    odd12 1 2 ≠ 0 := by decide

theorem ray_count : 2 * 7 + 7 * 6 / 2 = 8 * 9 / 2 - 1 := by decide

/-- Two readings L₁ ≠ L₂ of one table T ask for two rooms, k₁ and k₂ ways wide, with nothing in common, each of at least
    D − 4 ways (four fields slope along four ways at the most).  In eight that leaves 4 and 4 alone; in nine, none. -/
theorem two_split (k₁ k₂ : Nat) (h₁ : 4 ≤ k₁) (h₂ : 4 ≤ k₂) (h : k₁ + k₂ ≤ 8) : k₁ = 4 ∧ k₂ = 4 := by omega
theorem two_split_nine (k₁ k₂ : Nat) (h₁ : 5 ≤ k₁) (h₂ : 5 ≤ k₂) : ¬ (k₁ + k₂ ≤ 9) := by omega
/-- tables made by four fields and a hill: 26 + 1 numbers of 36, so nine sums must be nought -/
theorem nine_sums : 8 * 9 / 2 - ((8 * 4 - 4 * 3 / 2) + 1) = 9 := by decide

/-- a pattern: along which of the four hidden ways it turns its sign -/
abbrev Pat := Bool × Bool × Bool × Bool
def join (p q : Pat) : Pat := (xor p.1 q.1, xor p.2.1 q.2.1, xor p.2.2.1 q.2.2.1, xor p.2.2.2 q.2.2.2)
def sgn (p r : Pat) : Bool :=      -- is the pattern p below nought in the room r ?
  xor (xor (p.1 && r.1) (p.2.1 && r.2.1)) (xor (p.2.2.1 && r.2.2.1) (p.2.2.2 && r.2.2.2))

theorem spread : ∀ a e i : Bool, (xor a e && i) = xor (a && i) (e && i) := by decide
theorem regroup : ∀ a b c d e f g h : Bool,
    xor (xor (xor a e) (xor b f)) (xor (xor c g) (xor d h)) = xor (xor (xor a b) (xor c d)) (xor (xor e f) (xor g h)) := by decide
theorem joined_sixteen (p q r : Pat) : sgn (join p q) r = xor (sgn p r) (sgn q r) := by
  simp only [sgn, join, spread]; exact regroup _ _ _ _ _ _ _ _

def bools : List Bool := [false, true]
def rooms : List Pat := bools.flatMap fun a => bools.flatMap fun b => bools.flatMap fun c => bools.map fun d => (a, b, c, d)
def val (x : Bool) : Int := if x then -1 else 1
def g4 : Pat := (true, true, true, true)
/-- add the g to any sharing-out over the sixteen rooms: none of the fifteen other sums moves, and the g's own does -/
theorem kept_one : (rooms.all fun p => p == g4 || (rooms.map fun r => val (sgn p r) * val (sgn g4 r)).sum == 0) = true ∧
    (rooms.map fun r => val (sgn g4 r) * val (sgn g4 r)).sum = 16 := by decide

/-- whatever keeps its answer at every size can't tell one size from another -/
theorem blind {Shape Ans Len : Type} (scale : Shape → Shape) (ask : Shape → Ans) (len : Shape → Len)
    (same : ∀ s, ask (scale s) = ask s) (s : Shape) (moves : len (scale s) ≠ len s) :
    ¬ ∃ f : Ans → Len, ∀ t, f (ask t) = len t := by
  intro ⟨f, hf⟩
  apply moves
  rw [← hf (scale s), ← hf s, same s]

/-- after any noes "not above b", every length below b is still open: there are always two of them -/
theorem ladder (b : Nat) (hb : 2 ≤ b) : ∃ x y, x < b ∧ y < b ∧ x ≠ y := ⟨0, 1, by omega, by omega, by omega⟩

end Cannots1057
