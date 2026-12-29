/- Item 920, second reader: who reads many skies as one. Lean core only; own statements, own route (the lack written
out).
   A sky: (w, u, k). w its share, u its pace, k its bend outward (0 = flat). Its law, by itself: weight = u*u - k. -/
def share : List (Int × Int × Int) → Int | [] => 0 | (w, _, _) :: l => w + share l
def pace : List (Int × Int × Int) → Int | [] => 0 | (w, u, _) :: l => w * u + pace l
def weight : List (Int × Int × Int) → Int | [] => 0 | (w, u, k) :: l => w * (u * u - k) + weight l
def bend : List (Int × Int × Int) → Int | [] => 0 | (w, _, k) :: l => w * k + bend l
/-- how far the skies of a list stand from the pace x -/
def far (x : Int) : List (Int × Int × Int) → Int | [] => 0 | (w, u, _) :: l => w * ((x - u) * (x - u)) + far x l
/-- the lack: every pair of skies once, shares times (difference of pace)^2 -/
def lack : List (Int × Int × Int) → Int | [] => 0 | (w, u, _) :: l => w * far u l + lack l
def fair (l : List (Int × Int × Int)) : Prop := ∀ p ∈ l, 0 ≤ p.1

theorem far_is (l : List (Int × Int × Int)) (x : Int) :
    far x l = share l * (x * x) - 2 * x * pace l + (weight l + bend l) := by
  induction l with
  | nil => simp [far, share, pace, weight, bend]
  | cons p l ih => obtain ⟨w, u, k⟩ := p; simp only [far, share, pace, weight, bend]; grind

/-- exact, for any number of skies and any shares (also below nought): what is missing is the lack, less the bend
outward -/
theorem lack_is (l : List (Int × Int × Int)) :
    share l * weight l - pace l * pace l = lack l - share l * bend l := by
  induction l with
  | nil => simp [lack, share, pace, weight, bend]
  | cons p l ih =>
    obtain ⟨w, u, k⟩ := p; have h := far_is l u
    simp only [lack, share, pace, weight, bend] at *; grind

theorem sq (a : Int) : 0 ≤ a * a := by
  rcases Int.le_total 0 a with h | h
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h); grind
theorem far_nonneg (l : List (Int × Int × Int)) (h : fair l) (x : Int) : 0 ≤ far x l := by
  induction l with
  | nil => simp [far]
  | cons p l ih =>
    obtain ⟨w, u, k⟩ := p
    have hw : 0 ≤ w := h (w, u, k) (by simp)
    have := Int.mul_nonneg hw (sq (x - u)); have := ih (fun q hq => h q (by simp [hq]))
    simp only [far]; omega
theorem lack_nonneg (l : List (Int × Int × Int)) (h : fair l) : 0 ≤ lack l := by
  induction l with
  | nil => simp [lack]
  | cons p l ih =>
    obtain ⟨w, u, k⟩ := p; have hl : fair l := fun q hq => h q (by simp [hq])
    have hw : 0 ≤ w := h (w, u, k) (by simp)
    have := Int.mul_nonneg hw (far_nonneg l hl u); have := ih hl
    simp only [lack]; omega
/-- fair shares, and no bend outward in the mean: the pace is never above what the mean weight asks -/
theorem never_faster (l : List (Int × Int × Int)) (h : fair l) (hs : 0 ≤ share l) (hb : bend l ≤ 0) :
    pace l * pace l ≤ share l * weight l := by
  have h1 := lack_is l; have h2 := lack_nonneg l h
  have h3 := Int.mul_nonneg hs (Int.neg_nonneg_of_nonpos hb); grind

/-- the flat condition is needed: two skies, one bent outward, seen as one, look as if they pulled too STRONGLY -/
theorem bend_turns_it : share [(1, 1, 0), (1, 2, 1)] * weight [(1, 1, 0), (1, 2, 1)]
    < pace [(1, 1, 0), (1, 2, 1)] * pace [(1, 1, 0), (1, 2, 1)] := by
  decide
/-- and fair shares are needed: a share below nought turns it too -/
theorem unfair_turns_it : share [(3, 1, 0), (-1, 2, 0)] * weight [(3, 1, 0), (-1, 2, 0)]
    < pace [(3, 1, 0), (-1, 2, 0)] * pace [(3, 1, 0), (-1, 2, 0)] := by
  decide

/-- the braking is straight in the weight, so its mean lacks nothing (b: braking per weight) -/
def braking (b : Int) : List (Int × Int × Int) → Int | [] => 0 | (w, u, k) :: l => w * (b * (u * u - k)) + braking b l
theorem braking_plain (b : Int) (l : List (Int × Int × Int)) : braking b l = b * weight l := by
  induction l with
  | nil => simp [braking, weight]
  | cons p l ih => obtain ⟨w, u, k⟩ := p; simp only [braking, weight, ih]; grind

/-- the pull between clumps goes the other way: a heavier sky (r) has the larger clumps (d); then the mean pull (r d)
is above mean weight times mean clump -/
theorem clumps_stronger (a b r s d e : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (hr : r ≤ s) (hd : d ≤ e) :
    (a * r + b * s) * (a * d + b * e) ≤ (a + b) * (a * (r * d) + b * (s * e)) := by
  have h := Int.mul_nonneg (Int.mul_nonneg ha hb) (Int.mul_nonneg (Int.sub_nonneg_of_le hr) (Int.sub_nonneg_of_le
      hd)); grind

/-- bits that are a fixed number B drop out of heat = warmth times change of the count: only what grows with the edge
(x) counts -/
theorem fixed_bits_drop_out (A C x B : Int) : (C * (1 + x) + B) - (A * (1 + x) + B) = (C - A) * (1 + x) := by grind
#print axioms never_faster
