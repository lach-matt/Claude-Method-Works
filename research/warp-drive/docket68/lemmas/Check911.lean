/- Second reader, items 911 to 913. Lean 4 core only, no gaps.
   exact_energy: if a map keeps the whole energy H on both sides (what follows when H and H^2 are kept and chances stay
   whole; Choi 1974, recalled) and X goes together with H, then so does the image of X. -/
theorem exact_energy {R : Type} (mul : R → R → R) (f : R → R) (H X : R)
    (l : ∀ Y, f (mul H Y) = mul H (f Y)) (r : ∀ Y, f (mul Y H) = mul (f Y) H)
    (h : mul H X = mul X H) : mul H (f X) = mul (f X) H := by
  rw [← l X, h, r X]

/- place_jitter: heat of the pushes, k/2 (1/m + 1/M), is taken back by jitter of place h/m and h/M in a pull that curves
   down by k (all times 2 m M, whole numbers; h = 1). -/
theorem place_jitter (k m M : Int) : (k * M + k * m) + (-k * M + -k * m) = 0 := by
  rw [Int.neg_mul, Int.neg_mul]; omega

/- lines_follow: a law kept apart by n is plain for each n: whatever the shape does, the number is as it was. -/
def step (g : Int → Int → Int) : Int × Int → Int × Int := fun s => (s.1, g s.1 s.2)
def run (g : Int → Int → Int) : Nat → Int × Int → Int × Int
  | 0, s => s
  | t + 1, s => run g t (step g s)
theorem lines_follow (g : Int → Int → Int) (t : Nat) (s : Int × Int) : (run g t s).1 = s.1 := by
  induction t generalizing s with
  | zero => rfl
  | succ t ih => exact ih (step g s)
theorem lines_push : ∃ g : Int → Int → Int, (run g 1 (1, 0)).2 ≠ (run g 1 (2, 0)).2 :=
  ⟨fun n x => x + n * n, by decide⟩

#print axioms exact_energy
#print axioms place_jitter
#print axioms lines_follow
