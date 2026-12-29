/- Round918.lean (items 918, 919).  Lean 4, core only.  Tracks, moments, and one line of algebra. -/
open Lean.Grind
namespace Round918

/-- a track that comes round after T beats meets each moment it meets again: no moment is met just once -/
theorem ring_meets_again {A : Type} (f : Nat → A) (T : Nat) (hT : 0 < T) (round : ∀ n, f (n + T) = f n)
    (S : A → Prop) (n : Nat) (h : S (f n)) : ∃ k, k ≠ n ∧ S (f k) :=
  ⟨n + T, by omega, by rw [round]; exact h⟩

/-- so: a moment that every endless track meets just once leaves no track that comes round -/
theorem one_moment_no_ring {A : Type} (S : A → Prop) (step : A → A → Prop)
    (once : ∀ f : Nat → A, (∀ n, step (f n) (f (n + 1))) → ∃ n, S (f n) ∧ ∀ k, S (f k) → k = n)
    (f : Nat → A) (T : Nat) (hT : 0 < T) (go : ∀ n, step (f n) (f (n + 1))) : ¬ ∀ n, f (n + T) = f n := by
  intro round
  obtain ⟨n, hn, u⟩ := once f go
  obtain ⟨k, hk, hS⟩ := ring_meets_again f T hT round S n hn
  exact hk (u k hS)

/-- a clock that rises at each step (638's t, with our plane in): no way of any number of steps comes back, or earlier -/
theorem clock_up {A : Type} (t : A → Int) (f : Nat → A) (up : ∀ n, t (f n) < t (f (n + 1))) (n k : Nat) :
    t (f n) < t (f (n + k + 1)) := by
  induction k with
  | zero => exact up n
  | succ k ih => have := up (n + k + 1); have e : n + (k + 1) + 1 = n + k + 1 + 1 := by omega
                 rw [e]; omega

/-- a finite bulk in which every spot has one before it holds a spot that is before itself -/
theorem least {A : Type} (R : A → A → Prop) (tr : ∀ a b c, R a b → R b c → R a c) :
    ∀ l : List A, l ≠ [] → (∃ x, x ∈ l ∧ R x x) ∨ ∃ m, m ∈ l ∧ ∀ y, y ∈ l → ¬ R y m := by
  intro l
  induction l with
  | nil => intro h; exact absurd rfl h
  | cons a t ih =>
    intro _
    by_cases haa : R a a
    · exact Or.inl ⟨a, by simp, haa⟩
    by_cases ht : t = []
    · subst ht; exact Or.inr ⟨a, by simp, fun y hy => by simp at hy; subst hy; exact haa⟩
    rcases ih ht with ⟨x, hx, r⟩ | ⟨m, hm, hmin⟩
    · exact Or.inl ⟨x, by simp [hx], r⟩
    by_cases ham : R a m
    · refine Or.inr ⟨a, by simp, fun y hy => ?_⟩
      rcases List.mem_cons.mp hy with h | h
      · subst h; exact haa
      · exact fun hya => hmin y h (tr _ _ _ hya ham)
    · refine Or.inr ⟨m, by simp [hm], fun y hy => ?_⟩
      rcases List.mem_cons.mp hy with h | h
      · subst h; exact ham
      · exact hmin y h

theorem closed_has_ring {A : Type} (R : A → A → Prop) (tr : ∀ a b c, R a b → R b c → R a c) (l : List A) (ne : l ≠ [])
    (before : ∀ x, x ∈ l → ∃ y, y ∈ l ∧ R y x) : ∃ x, x ∈ l ∧ R x x := by
  rcases least R tr l ne with h | ⟨m, hm, hmin⟩
  · exact h
  · obtain ⟨y, hy, r⟩ := before m hm; exact absurd r (hmin y hy)

/-- loops in a still shape: if a spot q can hop into the ring's reach and out of it at the same depth,
q is on a ring too -/
theorem spreads {A : Type} (R : A → A → Prop) (tr : ∀ a b c, R a b → R b c → R a c) (q p p' : A)
    (into : R q p) (all : R p p') (out : R p' q) : R q q := tr _ _ _ (tr _ _ _ into all) out

/-- two places at one moment: why there is always one straight way (three ways of space; the same in seven) -/
theorem one_way {R : Type} [CommRing R] (a b c x y z : R) :
    (1 + (a*a + b*b + c*c)) * (1 + (x*x + y*y + z*z)) = (1 + (a*x + b*y + c*z)) * (1 + (a*x + b*y + c*z))
      + ((a - x)*(a - x) + (b - y)*(b - y) + (c - z)*(c - z))
      + ((a*y - b*x)*(a*y - b*x) + (a*z - c*x)*(a*z - c*x) + (b*z - c*y)*(b*z - c*y)) := by grind

end Round918
