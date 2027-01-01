/- BulkLaw1047.lean -- item 1047, R1: the finite algebra of the bulk's field equations.  Lean 4 core only. -/

/-- At one spot and along one way: weight a, flow b, push c.  If two watchers who go opposite ways (2 and 1 in their cone)
    see no energy stream, then none flows and the push is minus the weight: the bare constant, and nothing else. -/
theorem nobody_sees_a_stream (a b c : Int)
    (h1 : a * (2 * 1) + b * (2 * 2 + 1 * 1) + c * (1 * 2) = 0)
    (h2 : a * (2 * (-1)) + b * (2 * 2 + 1 * 1) + c * ((-1) * 2) = 0) : b = 0 ∧ c = -a := by omega

/-- And the other way: the bare constant streams for no watcher (p, q any). -/
theorem bare_never_streams (a p q : Int) : a * (p * q) + 0 * (p * p + q * q) + (-a) * (q * p) = 0 := by grind

/-- Plain matter at rest here (weight above nought, no push) is seen to stream by one of the two. -/
theorem matter_streams (a : Int) (h : 0 < a) :
    ¬ (a * (2 * 1) + 0 * 5 + 0 * (1 * 2) = 0 ∧ a * (2 * (-1)) + 0 * 5 + 0 * ((-1) * 2) = 0) := by omega

/-- Terms none of which is below nought and that add up to nought are all nought (the sum over the hidden ways). -/
theorem all_nought : ∀ l : List Int, (∀ x ∈ l, 0 ≤ x) → l.sum = 0 → ∀ x ∈ l, x = 0
  | [], _, _, x, h => by simp at h
  | a :: r, h0, hs, x, hx => by
    have ha : 0 ≤ a := h0 a (by simp)
    have hr : ∀ y ∈ r, 0 ≤ y := fun y hy => h0 y (by simp [hy])
    have hsum : ∀ l : List Int, (∀ y ∈ l, 0 ≤ y) → 0 ≤ l.sum := by
      intro l; induction l with
      | nil => intro _; simp
      | cons b t ih =>
        intro h; have h1 := h b (by simp); have h2 := ih (fun y hy => h y (by simp [hy])); simp; omega
    have h3 := hsum r hr
    simp at hs
    have h4 : r.sum = 0 := by omega
    rcases List.mem_cons.mp hx with e | e
    · omega
    · exact all_nought r hr h4 x e

/-- So a still bulk bears no matter anywhere along a flat, even sky. -/
theorem still_has_no_matter (l : List Int) (h0 : ∀ x ∈ l, 0 ≤ x) (x : Int) (hx : x ∈ l) (pos : 0 < x) : l.sum ≠ 0 :=
  fun hs => by have := all_nought l h0 hs x hx; omega

/-- The two sides of a place: mean m, half-step p of the hole's s''.  Drawn back from both sides needs p below nought. -/
theorem drawn_from_both_sides (m p : Int) (out : m + p < 0) (inn : 0 < m - p) : p < 0 := by omega

/-- A bare push (push along = minus weight) never does that; five directions, times 3: p3 = -(2 weight + 3 push). -/
theorem bare_push_draws_not (w m : Int) (hw : 0 < w) : ¬ (m - (2 * w + 3 * (-w)) < 0 ∧ 0 < m + (2 * w + 3 * (-w))) := by omega

/-- Where the pace's slope only falls off, no spot is a hollow: f n below both neighbours can't be. -/
theorem no_hollow (f : Int → Int) (h : ∀ n, f (n + 1) + f (n - 1) ≤ 2 * f n) (n : Int) :
    ¬ (f n < f (n + 1) ∧ f n < f (n - 1)) := by have := h n; omega

/-- The square that a bend puts into a place's own law: mean of the two sides = that of the mean + that of the half-step. -/
theorem two_sides (k1 k2 j1 j2 : Int) :
    (k1 + j1) * (k2 + j2) + (k1 - j1) * (k2 - j2) = 2 * (k1 * k2) + 2 * (j1 * j2) := by grind

/-- The step between the sides: 2 (mean . half-step).  Nought when the sides are alike (mean nought). -/
theorem step_of_sides (k1 k2 j1 j2 : Int) :
    (k1 + j1) * (k2 + j2) - (k1 - j1) * (k2 - j2) = 2 * (k1 * j2 + k2 * j1) := by grind

/-- Counts: 36 parts, 8 rules for the start, 20 waves, 40 numbers at a spot; in five 15, 5, 5, 10; and 5 that come in. -/
theorem counts : 8 * 9 / 2 = 36 ∧ 36 - 2 * 8 = 20 ∧ 2 * 20 = 40 ∧ 5 * 6 / 2 = 15 ∧ 15 - 2 * 5 = 5 ∧ (10 - 1) - 4 = 5 := by decide

/-- An even shift of a bare place round a hole costs nothing: the two terms cancel at every radius, D = 5, 8 (R^4 f z' has
    slope -2R d, and the other term is +2R d; -5R^4 d and +5R^4 d in eight). -/
theorem even_shift (R d : Int) : (-2 * R * d) + 2 * R * d = 0 ∧ (-5 * R ^ 4 * d) + 5 * R ^ 4 * d = 0 := by constructor <;> grind
