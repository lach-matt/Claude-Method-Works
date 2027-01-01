/- LINKS-998: one string for one thing. Core Lean only.
   A string of bits with a 1 put in front is a whole number, and "the shorter first, then by the alphabet" is "less".
   So a string is a Nat here, and the least string is the least Nat. -/

def val : List Bool → Nat := List.foldl (fun n b => 2 * n + b.toNat) 1

theorem foldl_bounds (l : List Bool) : ∀ a : Nat,
    a * 2 ^ l.length ≤ l.foldl (fun n b => 2 * n + b.toNat) a ∧
    l.foldl (fun n b => 2 * n + b.toNat) a < (a + 1) * 2 ^ l.length := by
  induction l with
  | nil => intro a; simp
  | cons b t ih =>
    intro a
    have h := ih (2 * a + b.toNat)
    simp only [List.foldl_cons, List.length_cons, Nat.pow_succ]
    have hb : b.toNat ≤ 1 := by cases b <;> simp
    constructor
    · refine Nat.le_trans ?_ h.1
      rw [Nat.mul_comm (2 ^ t.length) 2, ← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (by omega)
    · refine Nat.lt_of_lt_of_le h.2 ?_
      rw [Nat.mul_comm (2 ^ t.length) 2, ← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (by omega)

/-- The shorter string is the lesser number. -/
theorem shorter_is_less (s t : List Bool) (h : s.length < t.length) : val s < val t := by
  have a := (foldl_bounds s 1).2
  have b := (foldl_bounds t 1).1
  have c : 2 ^ (s.length + 1) ≤ 2 ^ t.length := Nat.pow_le_pow_right (by omega) h
  rw [Nat.pow_succ] at c
  unfold val
  omega

/-- Any kind of string that exists at all has a least one. -/
theorem least (P : Nat → Prop) : ∀ n, P n → ∃ k, P k ∧ ∀ m, P m → k ≤ m := by
  intro n
  induction n using Nat.strongRecOn with
  | _ n ih =>
    intro h
    by_cases g : ∃ m, m < n ∧ P m
    · obtain ⟨m, hm, pm⟩ := g; exact ih m hm pm
    · exact ⟨n, h, fun m pm => Nat.le_of_not_lt fun l => g ⟨m, l, pm⟩⟩

/-- n is the string of the thing t: it draws t, and no lesser string does. -/
def IsCode {T : Type} (draws : Nat → T → Prop) (n : Nat) (t : T) : Prop := draws n t ∧ ∀ m, draws m t → n ≤ m

/-- Each thing that can be drawn has one string, and only one. -/
theorem one_string {T : Type} (draws : Nat → T → Prop) (t : T) (h : ∃ n, draws n t) :
    ∃ n, IsCode draws n t ∧ ∀ m, IsCode draws m t → m = n := by
  obtain ⟨n, hn⟩ := h
  obtain ⟨k, pk, lk⟩ := least (fun n => draws n t) n hn
  exact ⟨k, ⟨pk, lk⟩, fun m hm => Nat.le_antisymm (hm.2 k pk) (lk m hm.1)⟩

/-- Unlike things have unlike strings, for a drawing is a drawing of one thing. -/
theorem unlike_strings {T : Type} (draws : Nat → T → Prop) (one : ∀ n s t, draws n s → draws n t → s = t)
    (n : Nat) (s t : T) (hs : IsCode draws n s) (ht : IsCode draws n t) : s = t := one n s t hs.1 ht.1

/-- Look through 0, 1, 2, ... for the first that will do. -/
def look (p : Nat → Bool) : Nat → Nat → Nat
  | 0, k => k
  | f + 1, k => if p k then k else look p f (k + 1)

/-- The string of a drawing n: the first m that draws the same. `same` is any program that tells. -/
def code (same : Nat → Nat → Bool) (n : Nat) : Nat := look (fun m => same m n) n 0

theorem look_spec (p : Nat → Bool) : ∀ f k, p (k + f) = true →
    p (look p f k) = true ∧ ∀ m, k ≤ m → p m = true → look p f k ≤ m := by
  intro f
  induction f with
  | zero => intro k h; exact ⟨h, fun m hm _ => hm⟩
  | succ f ih =>
    intro k h
    unfold look
    by_cases g : p k = true
    · simp only [g, if_true]; exact ⟨trivial, fun m hm _ => hm⟩
    · simp only [g]
      have r := ih (k + 1) (by rw [show k + 1 + f = k + (f + 1) by omega]; exact h)
      refine ⟨r.1, fun m hm pm => r.2 m ?_ pm⟩
      rcases Nat.lt_or_ge k m with l | l
      · exact l
      · exact absurd (by rw [show k = m by omega]; exact pm) g

section
variable (same : Nat → Nat → Bool) (refl : ∀ a, same a a = true) (symm : ∀ a b, same a b = true → same b a = true)
  (trans : ∀ a b c, same a b = true → same b c = true → same a c = true)
include refl

/-- It comes back: the string draws the same thing. -/
theorem comes_back (n : Nat) : same (code same n) n = true :=
  (look_spec (fun m => same m n) n 0 (by simpa using refl n)).1

/-- None that draws the same is less. -/
theorem none_less (n m : Nat) (h : same m n = true) : code same n ≤ m :=
  (look_spec (fun m => same m n) n 0 (by simpa using refl n)).2 m (Nat.zero_le m) h

include symm trans

/-- One string for one thing, unlike strings for unlike things, by a program that always stops. -/
theorem same_iff (a b : Nat) : same a b = true ↔ code same a = code same b := by
  constructor
  · intro h
    apply Nat.le_antisymm
    · exact none_less same refl a _ (trans _ b _ (comes_back same refl b) (symm _ _ h))
    · exact none_less same refl b _ (trans _ a _ (comes_back same refl a) h)
  · intro h
    have x := symm _ _ (comes_back same refl a)
    rw [h] at x
    exact trans _ _ _ x (comes_back same refl b)
end

/-- And the other way: whoever can write such strings can tell alike from unlike. So the two tasks are one. -/
def tells {R : Nat → Nat → Prop} (c : Nat → Nat) (h : ∀ a b, R a b ↔ c a = c b) (a b : Nat) : Decidable (R a b) :=
  if e : c a = c b then .isTrue ((h a b).2 e) else .isFalse fun r => e ((h a b).1 r)

/-- Two like arms at an atom of four: the hand there needs no bit, for swapping the two turns it over. a, b, c, d are
    places in the order of writing; `odd` counts swaps. -/
def odd (a b c d : Fin 4) : Bool :=
  (decide (a > b) ^^ decide (a > c) ^^ decide (a > d) ^^ decide (b > c) ^^ decide (b > d) ^^ decide (c > d))

theorem twins : ∀ a b c d : Fin 4, a ≠ b → odd b a c d = !odd a b c d := by decide

#print axioms one_string
#print axioms same_iff
#print axioms shorter_is_less
#print axioms twins
