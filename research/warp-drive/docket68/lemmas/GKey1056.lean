/- GKEY-1056: the finite steps. Lean core only. A room: on which side of each of the four sheets (true = +). -/
def s (a : Bool) : Int := if a then 1 else -1
def g (a b c d : Bool) : Int := s a * s b * s c * s d
def share (f : Bool → Bool → Bool → Bool → Int) : Int :=
  let t := fun a b c d => g a b c d * f a b c d
  t true true true true + t true true true false + t true true false true + t true true false false
  + t true false true true + t true false true false + t true false false true + t true false false false
  + t false true true true + t false true true false + t false true false true + t false true false false
  + t false false true true + t false false true false + t false false false true + t false false false false

/-- the general step: same g, unlike answers in two worlds; then no rule reads the answer off the g -/
theorem two_worlds_one_g {W G A : Type} (gee : W → G) (ans : W → A) (w v : W)
    (h : gee w = gee v) (k : ans w ≠ ans v) : ¬ ∃ f : G → A, ∀ x, ans x = f (gee x) := by
  intro ⟨f, hf⟩; exact k (by rw [hf w, hf v, h])

/-- an amount alike across one sheet has no share along the g (any one of the four) -/
theorem alike_across_first (f : Bool → Bool → Bool → Bool → Int) (h : ∀ b c d, f true b c d = f false b c d) :
    share f = 0 := by simp [share, g, s, h]; omega
theorem alike_across_last (f : Bool → Bool → Bool → Bool → Int) (h : ∀ a b c, f a b c true = f a b c false) :
    share f = 0 := by simp [share, g, s, h]; omega
theorem alike_across_second (f : Bool → Bool → Bool → Bool → Int) (h : ∀ a c d, f a true c d = f a false c d) :
    share f = 0 := by simp [share, g, s, h]; omega
theorem alike_across_third (f : Bool → Bool → Bool → Bool → Int) (h : ∀ a b d, f a b true d = f a b false d) :
    share f = 0 := by simp [share, g, s, h]; omega

/-- a share along the g: the two sides of our plane are unlike somewhere -/
theorem share_means_unlike (f : Bool → Bool → Bool → Bool → Int) (h : share f ≠ 0) :
    ¬ ∀ b c d, f true b c d = f false b c d := fun k => h (alike_across_first f k)

/-- the four p's give the g; the g doesn't give the p's -/
theorem g_from_ps (a b c d : Bool) : g a b c d = s a * s b * s c * s d := rfl
theorem g_doesnt_give_ps : ¬ ∃ f : Int → Bool, ∀ a b c d, a = f (g a b c d) :=
  fun ⟨f, h⟩ => two_worlds_one_g (fun p : Bool × Bool => g p.1 p.2 true true) (fun p => p.1)
    (true, true) (false, false) (by decide) (by decide) ⟨f, fun p => h p.1 p.2 true true⟩

/-- one field turned back turns the sign, two leave it -/
theorem one_back (a b c d : Bool) : g (!a) b c d = - g a b c d := by cases a <;> cases b <;> cases c <;> cases d <;> decide
theorem two_back (a b c d : Bool) : g (!a) (!b) c d = g a b c d := by cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- four single turns, each -1, 0 or 1, never make three -/
theorem never_three : ∀ a b c d : Fin 3, ((a.val : Int) - 1) * ((b.val : Int) - 1) * ((c.val : Int) - 1) * ((d.val : Int) - 1) ≠ 3 := by decide

/-- a wave odd under a mirror is never left alone by even things; two may be -/
theorem made_in_pairs (n : Nat) (h : (n % 2 == 0) = true) : n ≠ 1 := by intro k; subst k; simp at h

#print axioms two_worlds_one_g
#print axioms alike_across_first
#print axioms never_three
