/- Second reading of 1027: three short proofs (core Lean, no library). -/

/-- Moments (t, x) of grains along one line; the cut through them: the least of t + |x - its place|. -/
def cut (a : Int × Int) : List (Int × Int) → Int → Int
  | [], x => a.1 + ((x - a.2).natAbs : Int)
  | b :: l, x => min (b.1 + ((x - b.2).natAbs : Int)) (cut a l x)

theorem cut_under (a : Int × Int) : ∀ (l : List (Int × Int)) (x : Int), ∀ p ∈ l,
    cut a l x ≤ p.1 + ((x - p.2).natAbs : Int)
  | b :: l, x, p, h => by
    simp only [cut]
    rcases List.mem_cons.mp h with h | h
    · subst h; exact Int.min_le_left _ _
    · exact Int.le_trans (Int.min_le_right _ _) (cut_under a l x p h)

theorem cut_under_first (a : Int × Int) : ∀ (l : List (Int × Int)) (x : Int),
    cut a l x ≤ a.1 + ((x - a.2).natAbs : Int)
  | [], x => by simp only [cut]; exact Int.le_refl _
  | b :: l, x => by simp only [cut]; exact Int.le_trans (Int.min_le_right _ _) (cut_under_first a l x)

theorem cut_over (a : Int × Int) (c x : Int) (ha : c ≤ a.1 + ((x - a.2).natAbs : Int)) :
    ∀ l : List (Int × Int), (∀ p ∈ l, c ≤ p.1 + ((x - p.2).natAbs : Int)) → c ≤ cut a l x
  | [], _ => by simp only [cut]; exact ha
  | b :: l, h => by
    simp only [cut]
    exact Int.le_min.mpr ⟨h b (List.mem_cons_self ..), cut_over a c x ha l (fun p q => h p (List.mem_cons_of_mem _ q))⟩

/-- Nowhere is the cut steeper than light. -/
theorem cut_slope (a : Int × Int) : ∀ (l : List (Int × Int)) (x y : Int),
    (cut a l x - cut a l y).natAbs ≤ (x - y).natAbs
  | [], x, y => by simp only [cut]; omega
  | b :: l, x, y => by
    have h := cut_slope a l x y
    simp only [cut]
    omega

/-- Moments none of which light can join all lie on one cut. -/
theorem one_cut_for_all (a : Int × Int) (l : List (Int × Int)) (p : Int × Int) (hp : p ∈ a :: l)
    (apart : ∀ q ∈ a :: l, (p.1 - q.1).natAbs ≤ (p.2 - q.2).natAbs) : cut a l p.2 = p.1 := by
  apply Int.le_antisymm
  · rcases List.mem_cons.mp hp with h | h
    · have := cut_under_first a l p.2
      subst h; omega
    · have := cut_under a l p.2 p h
      omega
  · apply cut_over
    · have := apart a (List.mem_cons_self ..); omega
    · intro q hq
      have := apart q (List.mem_cons_of_mem _ hq); omega

/-- A world with one now for all, where two grains' beats can be swapped all the same: that they fit
    shows that no common now is needed, and not that there is none. -/
theorem fits_with_a_now_for_all : ∃ (now : Nat × Bool → Nat) (f g : Nat × Bool → Nat × Bool),
    (∀ d e, now d ≤ now e ∨ now e ≤ now d) ∧ (∀ e, now (f e) = now e + 1 ∧ now (g e) = now e + 1 ∧ f (g e) = g (f e)) :=
  ⟨fun e => e.1, fun e => (e.1 + 1, e.2), fun e => (e.1 + 1, e.2), fun d e => Nat.le_total d.1 e.1, fun _ => ⟨rfl, rfl, rfl⟩⟩

/-- A beat of grain 1 leaves every reading of grain 2 alone as it was. -/
theorem other_untouched {A B : Type} (f : A → A) (q : A × B) : (f q.1, q.2).2 = q.2 := rfl

#print axioms one_cut_for_all
#print axioms fits_with_a_now_for_all
