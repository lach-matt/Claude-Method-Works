/- Felt912.lean: small algebra on charges that feel the partner of l's amount.  Lean 4, core only. -/
namespace Felt912

/-- like bends on both sides of a sheet: no charge, or minus twice the number.  Nothing in between -/
theorem like_bends (q e : Int) : (q + e) * (q + e) = q * q ↔ e = 0 ∨ e = -2 * q := by
  constructor
  · intro h
    have f : e * (e + 2 * q) = 0 := by grind
    rcases Int.mul_eq_zero.mp f with h | h
    · exact Or.inl h
    · right; omega
  · rintro (h | h) <;> subst h <;> grind

/-- two crossing sheets of one kind (half charges a, b; q the number without them), one pull in the four corners:
at most one of the three isn't nought -/
theorem one_sheet (q a b : Int) (h1 : (q + a + b) * (q + a + b) = (q + a - b) * (q + a - b))
    (h2 : (q + a + b) * (q + a + b) = (q - a + b) * (q - a + b))
    (h3 : (q + a + b) * (q + a + b) = (q - a - b) * (q - a - b)) : q * a = 0 ∧ q * b = 0 ∧ a * b = 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- walk from room to room: each sheet adds its charge -/
def walk : Int → List Int → Int
  | v, [] => v
  | v, e :: es => walk (v + e) es
/-- the charges on any way add up to the difference of the two ends ... -/
theorem charges_add (v : Int) (es : List Int) : walk v es = v + es.sum := by
  induction es generalizing v with
  | nil => simp [walk]
  | cons e es ih => simp only [walk, ih, List.sum_cons]; omega
/-- ... so if the ends differ, one sheet at least on the way carries charge -/
theorem forced (v : Int) (es : List Int) (h : walk v es ≠ v) : ∃ e, e ∈ es ∧ e ≠ 0 := by
  induction es generalizing v with
  | nil => exact absurd rfl h
  | cons e es ih =>
    by_cases he : e = 0
    · subst he
      have h' : walk v es ≠ v := by simpa [walk] using h
      obtain ⟨x, hx, hn⟩ := ih v h'
      exact ⟨x, List.mem_cons_of_mem _ hx, hn⟩
    · exact ⟨e, List.mem_cons_self .., he⟩

/-- the number steps where the sheet is, at all times: the miss is
charge x (sheet's quantum - amount's quantum) x sharpness -/
theorem one_quantum (hc hw e w : Int) (charge : e ≠ 0) (there : w ≠ 0) (tie : e * ((hw - hc) * w) = 0) : hc = hw := by
  rcases Int.mul_eq_zero.mp tie with h | h
  · exact absurd h charge
  · rcases Int.mul_eq_zero.mp h with h | h
    · omega
    · exact absurd h there

/-- m: what a reading has between the values q1 and q2. 
A reading that leaves the number alone has nothing there: UNFELT -/
theorem kept_is_unfelt (q1 q2 m : Int) (alone : q1 * m = m * q2) (unlike : q1 ≠ q2) : m = 0 := by
  have f : (q1 - q2) * m = 0 := by grind
  rcases Int.mul_eq_zero.mp f with h | h
  · omega
  · exact h
/-- the other way: if anything reads the partner, the number isn't kept by it -/
theorem felt_is_not_kept (q1 q2 m : Int) (felt : m ≠ 0) (unlike : q1 ≠ q2) : q1 * m ≠ m * q2 :=
  fun h => felt (kept_is_unfelt q1 q2 m h unlike)

/-- flat, one arrangement held fixed: a sheet between bends x and y balances only at the least push (kappa = 1) -/
theorem flat_is_least (t x y : Int) (h : x + y ≠ 0) (bal : 2 * t * (x + y) = 6 * (y * y - x * x)) : t = 3 * (y - x) := by
  have f : (t - 3 * (y - x)) * (x + y) = 0 := by grind
  rcases Int.mul_eq_zero.mp f with g | g
  · omega
  · exact absurd g h

/-- a neutral plane of n + 1 numbers, push s each, against one of n with a sheet of push t on either side -/
theorem sheds (n s t : Int) : n * s + 2 * t < (n + 1) * s ↔ 2 * t < s := by
  have e : (n + 1) * s = n * s + s := by grind
  omega
end Felt912
