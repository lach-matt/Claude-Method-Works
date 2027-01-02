/- Item 1043, G: why a voice that looks at columns two by two can't carry an equation with two causes.  Core only. -/

/-- The two rows (a, b', f a b') and (a', b, f a' b) have a meet; it stands at the causes (a, b) with a reading that
isn't the law's.  So order (and algebra) ask for a wrong box wherever both causes count. -/
theorem order_asks_wrong (f : Nat → Nat → Nat) (a a' b b' : Nat) (ha : a < a') (hb : b < b')
    (h1 : f a b < f a b') (h2 : f a b < f a' b) :
    min a a' = a ∧ min b' b = b ∧ min (f a b') (f a' b) ≠ f a b := by omega

/-- Where the two causes name the row, the pair of causes of a hidden row is seen in no other row, so statistics, which
wants every pair seen, never asks for it. -/
theorem statistics_silent {A B C : Type} (R : A → B → C → Prop) (law : ∀ a b c d, R a b c → R a b d → c = d)
    (a : A) (b : B) (c : C) (hid : R a b c) : ¬ ∃ d, R a b d ∧ d ≠ c :=
  fun ⟨d, h, n⟩ => n (law a b d c h hid)

/-- A rule "x at most g of y", g rising, is kept by meets: what the order voice adds to such a yes-or-no table is
nothing.  This is the kind of relation it can carry. -/
theorem pair_rule_kept (g : Nat → Nat) (up : ∀ y z, y ≤ z → g y ≤ g z) (x x' y y' : Nat) (h : x ≤ g y) (h' : x' ≤ g y') :
    min x x' ≤ g (min y y') ∧ max x x' ≤ g (max y y') := by
  have k1 := up y y'
  have k2 := up y' y
  rcases Nat.le_total y y' with q | q
  · rw [Nat.min_eq_left q, Nat.max_eq_right q]; have := k1 q; omega
  · rw [Nat.min_eq_right q, Nat.max_eq_left q]; have := k2 q; omega

#print axioms order_asks_wrong
#print axioms statistics_silent
#print axioms pair_rule_kept
