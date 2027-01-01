/- Item 1038, B. Counts of magnetic lines, as whole numbers. Core only.
   q t : net lines of the README's hole at beat t (lines out less lines in); nothing with a pole goes in or comes out. -/

/-- What is on for good can't be let go: net lines that are kept from beat to beat are never nought again. -/
theorem net_lines_stay (q : Nat → Int) (keep : ∀ t, q (t + 1) = q t) (on : q 0 ≠ 0) : ∀ t, q t ≠ 0 := by
  intro t
  have h : ∀ t, q t = q 0 := by
    intro t
    induction t with
    | zero => rfl
    | succ n ih => rw [keep n, ih]
  rw [h t]; exact on

/-- So a hole with net lines never ends whole: "ended" would mean that nothing is left, no line either. -/
theorem no_whole_end (q : Nat → Int) (ended : Nat → Prop) (keep : ∀ t, q (t + 1) = q t) (on : q 0 ≠ 0)
    (nothing_left : ∀ t, ended t → q t = 0) : ∀ t, ¬ ended t :=
  fun t e => net_lines_stay q keep on t (nothing_left t e)

/-- A field that only runs through gives no net line, so nothing in the count forbids to take it off. -/
theorem run_through_no_net (into out_of : Int) (h : into = out_of) : out_of - into = 0 := by omega

/-- Position n. a: net lines in at our face, c: net lines out at n's face, d: net lines out at all else in n's sky.
    If the README's half is shut off by itself, what goes in comes out (c = a); n's sky as a whole had none. -/
theorem second_face_at_n (a c d : Int) (shut_off : c = a) (sky : c + d = 0) (on : a ≠ 0) : d = -a ∧ d ≠ 0 := by omega

/-- If the insides of the two halves are still one, n's face has none (1020's own count). -/
theorem joined_none_at_n (a b c : Int) (ours : a + b = 0) (one : a + b = c) : c = 0 := by omega
