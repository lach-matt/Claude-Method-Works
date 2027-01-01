/- CheckChain1024: what of the second reading of item 1024 has a short proof.  Lean 4, core only.
   Bits and energies are whole numbers of some small unit. -/
namespace CheckChain1024

/-- The least energy, whatever brings the README: the hole keeps its size (`kept`), at least as many bits glow out as
    come in (`glow`), and no bit glows out for less than `e` (`price`: E/3N along lanes).  Then N bits cost e·N. -/
theorem least_energy (e N bitsOut eIn eOut : Nat) (kept : eIn = eOut) (glow : N ≤ bitsOut)
    (price : e * bitsOut ≤ eOut) : e * N ≤ eIn :=
  kept ▸ Nat.le_trans (Nat.mul_le_mul_left e glow) price

/-- "As many out as in" is no floor for free waves once lines carry glow away: in `a` comes by free waves, `f` glows out
    by free waves, `k` along lines; `a ≤ f + k` holds and `a ≤ f` doesn't. -/
theorem lines_break_the_floor : ∃ a f k : Nat, a ≤ f + k ∧ ¬ a ≤ f := ⟨3, 2, 1, by decide, by decide⟩

/-- With no line across the edge (`k = 0`) it is one. -/
theorem no_line_no_break (a f k : Nat) (h : a ≤ f + k) (none : k = 0) : a ≤ f := by omega

/-- Net nought isn't none: lines that run through, as many in as out, count nought and cross the edge all the same. -/
theorem net_nought_isnt_none : ∃ inn out : Int, out - inn = 0 ∧ 0 < inn + out := ⟨5, 5, by decide, by decide⟩

/-- The law of part 3 by itself asks nothing of a chain: a rule that gives every chain one and the same shape passes it,
    and so does every other rule. -/
theorem any_rule_passes {Chain Shape Place Uni : Type} (F : Chain → Shape) (ruler : Uni → Shape → Place)
    (true_ruler : ∀ u a b, ruler u a = ruler u b → a = b) :
    (∀ u v s t, ruler u (F s) = ruler u (F t) ↔ ruler v (F s) = ruler v (F t)) ∧
    ∀ c : Shape, ∀ u v (s t : Chain), ruler u ((fun _ => c) s) = ruler u ((fun _ => c) t) ↔
      ruler v ((fun _ => c) s) = ruler v ((fun _ => c) t) :=
  ⟨fun u v _ _ => ⟨fun h => by rw [true_ruler u _ _ h], fun h => by rw [true_ruler v _ _ h]⟩,
   fun _ _ _ _ _ => ⟨fun _ => rfl, fun _ => rfl⟩⟩

end CheckChain1024
