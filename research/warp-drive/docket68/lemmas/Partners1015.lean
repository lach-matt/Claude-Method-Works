/-! PARTNERS-1015 (item 1015): short proofs, core Lean. Words: n counts quarks and leptons together, each opposite as
minus one. A proton has n = 3; an opposite electron and light stuff have n = -1. -/
namespace Partners1015

/-- what 4-2-2's partners do: a quark becomes a lepton or the other way, or a hand changes; n stays -/
inductive Turn | quarkToLepton | leptonToQuark | handOnly

def doTurn : Turn → Int × Int → Int × Int
  | .quarkToLepton, (q, l) => (q - 1, l + 1)
  | .leptonToQuark, (q, l) => (q + 1, l - 1)
  | .handOnly, p => p

theorem turn_keeps (t : Turn) (p : Int × Int) : (doTurn t p).1 + (doTurn t p).2 = p.1 + p.2 := by
  cases t <;> simp only [doTurn] <;> omega

theorem turns_keep (ts : List Turn) : ∀ p : Int × Int,
    (ts.foldl (fun s t => doTurn t s) p).1 + (ts.foldl (fun s t => doTurn t s) p).2 = p.1 + p.2 := by
  induction ts with
  | nil => intro p; rfl
  | cons t ts ih => intro p; rw [List.foldl_cons, ih, turn_keeps]

/-- by the partners of 4-2-2 alone no proton falls into an opposite electron, by however many turns -/
theorem proton_lasts (ts : List Turn) : ts.foldl (fun s t => doTurn t s) (3, 0) ≠ (0, -1) := by
  intro h
  have k := turns_keep ts (3, 0)
  rw [h] at k
  simp at k

/-- but the set's own law counts by fours only, and by fours the two are alike -/
theorem by_fours_alike : (3 - (-1) : Int) % 4 = 0 := by decide

/-- the count's light can't hinder it either: count of matter less leptons, in thirds, is 3 before and 3 after -/
theorem counts_light_sees_nothing : (3 - 3 * 0 : Int) = 0 - 3 * (-1) := by decide

/-- by twelves, as in twelve-2-2, they aren't alike, and three nucleons together may fall -/
theorem by_twelves_unlike : (3 - (-1) : Int) % 12 ≠ 0 ∧ (9 - (-3) : Int) % 12 = 0 := by decide

/-- twelve-2-2 leaves a count by eighteens: quarks less nine for two lepton families, plus nine for the third -/
theorem twelve_forbids (s : Int) (h : s = 9 ∨ s = -9) : (3 - s) % 18 ≠ 0 := by
  rcases h with h | h <;> subst h <;> decide

theorem twelve_lets_three_go : (9 - 9 : Int) % 18 = 0 ∧ (9 - (-9) : Int) % 18 = 0 := by decide

/-- two partners' weights give the third: a and b are the two strengths squared, each with the pointer's -/
theorem third_weight (a b R X Z : Int) (hR : 2 * R = a) (hX : 2 * X = b) (hZ : 4 * Z = 2 * a + 3 * b) : 2 * Z = 2 * R + 3 * X := by
  omega

/-- an end in 4-2-2 has an even number of steps; in three sets of three it goes by threes -/
theorem two_steps (n k : Int) (h : n = 2 * k) (m : Int) (hm : n = m) : m % 2 = 0 := by omega

theorem partner_counts : 15 + 3 + 3 - 12 = 9 ∧ 24 - 12 = 12 ∧ 45 - 12 = 33 ∧ 8 + 8 + 8 - 12 = 12 ∧ 143 + 3 + 3 - 12 = 137 ∧ 15 + 21 + 21 - 12 = 45 := by
  decide

end Partners1015
