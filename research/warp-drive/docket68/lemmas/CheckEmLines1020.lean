/- CheckEmLines1020 (second reader, item 1020).  Core Lean.
   What has net lines is a pole by its look.  One hole's count q; what comes in or goes out, each with its own count.
   Then a parting is a pole that goes out and a meeting one that comes in: row MB's sentence needs no added clause. -/

def after (q : Int) : List Int → Int
  | [] => q
  | k :: ks => after (q + k) ks

def whole : List Int → Int
  | [] => 0
  | k :: ks => k + whole ks

/-- one hole's count changes by just what went in, less what went out -/
theorem only_poles (ks : List Int) : ∀ q, after q ks = q + whole ks := by
  induction ks with
  | nil => intro q; simp [after, whole]
  | cons k ks ih => intro q; simp [after, whole, ih]; omega

/-- a hole without lines that parts: the one has what the other took away, turned round -/
theorem parting (out : Int) : after 0 [-out] = -out := by simp [after]

/-- nothing in, nothing out: the count stays -/
theorem nothing_nothing (q : Int) : after q [] = q := rfl

/-- a hold for the write alone isn't a hold to the end, if the hole lives on after the write -/
theorem write_isnt_all (write life : Nat) (h : write < life) : ∃ t, t < life ∧ ¬ t < write := ⟨write, h, Nat.lt_irrefl write⟩
