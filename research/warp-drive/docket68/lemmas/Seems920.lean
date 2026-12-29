/- Item 920: a mean over skies never brakes harder than its weights ask. Lean core only.
   A sky of the sum: (w, u), w its share, u its pace. Each obeys the plain law by itself: weight
       = u^2 (units of the law). -/
def share : List (Int × Int) → Int | [] => 0 | (w, _) :: l => w + share l
def pace  : List (Int × Int) → Int | [] => 0 | (w, u) :: l => w * u + pace l
def weight : List (Int × Int) → Int | [] => 0 | (w, u) :: l => w * (u * u) + weight l
def fair (l : List (Int × Int)) : Prop := ∀ p ∈ l, 0 ≤ p.1

theorem sq_nonneg' (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h); grind

/-- the spread round any pace x is never below nought -/
theorem spread (l : List (Int × Int)) (h : fair l) (x : Int) :
    0 ≤ share l * (x * x) - 2 * x * pace l + weight l := by
  induction l with
  | nil => simp [share, pace, weight]
  | cons p l ih =>
    obtain ⟨w, u⟩ := p
    have hw : 0 ≤ w := h (w, u) (by simp)
    have hl : fair l := fun q hq => h q (by simp [hq])
    have h1 := ih hl
    have h2 := Int.mul_nonneg hw (sq_nonneg' (x - u))
    simp only [share, pace, weight]; grind

/-- (mean pace)^2 ≤ mean weight, for any number of skies: read so, the sky's G is never above the laboratory's -/
theorem never_stronger (l : List (Int × Int)) (h : fair l) :
    pace l * pace l ≤ share l * weight l := by
  induction l with
  | nil => simp [share, pace, weight]
  | cons p l ih =>
    obtain ⟨w, u⟩ := p
    have hw : 0 ≤ w := h (w, u) (by simp)
    have hl : fair l := fun q hq => h q (by simp [hq])
    have h1 := ih hl
    have h2 := Int.mul_nonneg hw (spread l hl u)
    simp only [share, pace, weight]; grind

/-- one who is inside one sky reads the plain law, whatever its share -/
theorem one_sky_plain (w u : Int) : pace [(w, u)] * pace [(w, u)] = share [(w, u)] * weight [(w, u)] := by
  simp only [share, pace, weight]; grind

/-- two skies: the lack is the shares times the difference squared, so it is nought only if they are alike or one has
no share -/
theorem two_skies (a b x y : Int) :
    share [(a, x), (b, y)] * weight [(a, x), (b, y)] - pace [(a, x), (b, y)] * pace [(a, x), (b, y)]
        = a * b * ((x - y) * (x - y)) := by
  simp only [share, pace, weight]; grind

/-- a smooth weight that is above nought never makes the sky look weaker: pace^2 = g * known, pace^2 = known + more -/
theorem weight_wrong_way (known more pace2 : Int) (h : pace2 = known + more) (hm : 0 ≤ more) : known ≤ pace2 := by omega
#print axioms never_stronger
