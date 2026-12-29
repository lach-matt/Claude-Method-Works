/- CHECK-LIGHT3-908: the algebra behind the second reader's sums.  Lean 4 core only.  Whole numbers stand for any ring of numbers. -/

theorem sq_nn (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

/-- a filling of the outside four: pull h along each of our four, push h along each of the outside four: the sum is nought -/
theorem filling_sum (h : Int) : 4 * (-h) + 4 * h = 0 := by grind

/-- a sheet that pulls adds to the bend that gathers lines, six times it, in every direction (n = its part across the sheet) -/
theorem sheet_gathers (n s : Int) (hs : 0 < s) : 0 < s * (-6 + 6 * (n * n) + 7) := by
  have h : 0 ≤ n * n := sq_nn n
  exact Int.mul_pos hs (by omega)

/-- seven rates against their sum: the step that ends every line -/
theorem seven (a b c d e f g : Int) :
    (a + b + c + d + e + f + g) * (a + b + c + d + e + f + g)
      ≤ 7 * (a * a + b * b + c * c + d * d + e * e + f * f + g * g) := by
  have q : ∀ x y : Int, 0 ≤ (x - y) * (x - y) := fun x y => sq_nn (x - y)
  have h1 := q a b; have h2 := q a c; have h3 := q a d; have h4 := q a e; have h5 := q a f; have h6 := q a g
  have h7 := q b c; have h8 := q b d; have h9 := q b e; have h10 := q b f; have h11 := q b g
  have h12 := q c d; have h13 := q c e; have h14 := q c f; have h15 := q c g
  have h16 := q d e; have h17 := q d f; have h18 := q d g
  have h19 := q e f; have h20 := q e g; have h21 := q f g
  have key : 7 * (a * a + b * b + c * c + d * d + e * e + f * f + g * g)
      - (a + b + c + d + e + f + g) * (a + b + c + d + e + f + g)
      = (a-b)*(a-b) + (a-c)*(a-c) + (a-d)*(a-d) + (a-e)*(a-e) + (a-f)*(a-f) + (a-g)*(a-g)
      + (b-c)*(b-c) + (b-d)*(b-d) + (b-e)*(b-e) + (b-f)*(b-f) + (b-g)*(b-g)
      + (c-d)*(c-d) + (c-e)*(c-e) + (c-f)*(c-f) + (c-g)*(c-g)
      + (d-e)*(d-e) + (d-f)*(d-f) + (d-g)*(d-g) + (e-f)*(e-f) + (e-g)*(e-g) + (f-g)*(f-g) := by grind
  omega

/-- a slow turn by a, b, c in the three planes: squares of the charges, summed over gravity's twenty ways and over the light's -/
theorem slow_turn (a b c : Int) (h : a * a + b * b + c * c ≠ 0) :
    2 * ((a+b)*(a+b) + (a-b)*(a-b) + (a+c)*(a+c) + (a-c)*(a-c) + (b+c)*(b+c) + (b-c)*(b-c)) + 2 * (4*(a*a) + 4*(b*b) + 4*(c*c))
      ≠ 2 * ((a+b+c)*(a+b+c) + (a+b-c)*(a+b-c) + (a-b+c)*(a-b+c) + (a-b-c)*(a-b-c)) + 4 * (a*a + b*b + c*c) := by
  intro k
  apply h
  have : 4 * (a * a + b * b + c * c) = 0 := by grind
  omega

/-- every one of the six directions across turned over: two marks bring gravity's ways back, three turn the light's sign -/
theorem turned_over (x : Int) (hx : x ≠ 0) : (-1) * (-1) * x = x ∧ (-1) * (-1) * (-1) * x ≠ x := by
  constructor <;> omega

/-- across a wall with no charge of this light on it both fillings are the same on both sides -/
theorem rooms_alike (e1 e2 b1 b2 th : Int) (h1 : e1 = e2) (h2 : b1 + th * e1 = b2 + th * e2) : e1 = e2 ∧ b1 = b2 := by
  subst h1; constructor <;> omega

/-- if only the angle differs and both sides weigh alike, the filling across keeps its size, and jumps only if one runs along us -/
theorem angle_needs_filling (b1 b2 d : Int) (h : b2 = b1 + d * 0) : b2 = b1 := by omega

/-- one step in gravity's own room: l drops out (P: Planck area, V: the room, x3: the cube of a wall's reach in l5) -/
theorem ell_drops (bend P V l a3 x3 k : Int) (hP : P ≠ 0) (h1 : bend * V = k * P) (h2 : 15 * V = 2 * l * a3)
    (h3 : a3 = x3 * P * l) : 2 * (bend * (l * l)) * x3 = 15 * k := by
  have : P * (2 * (bend * (l * l)) * x3) = P * (15 * k) := by grind
  exact Int.eq_of_mul_eq_mul_left hP this

/-- the full law's level spot: one light alone holds no lines; two laid crosswise do -/
theorem one_light_none (e g : Int) (h1 : g * g = e * e) (h2 : e * g = 0) : e = 0 ∧ g = 0 := by
  rcases Int.mul_eq_zero.mp h2 with h | h
  · subst h; exact ⟨rfl, by rcases Int.mul_eq_zero.mp (h1.trans (by omega : (0:Int) * 0 = 0)) with k | k <;> exact k⟩
  · subst h; exact ⟨by rcases Int.mul_eq_zero.mp (h1.symm.trans (by omega : (0:Int) * 0 = 0)) with k | k <;> exact k, rfl⟩
theorem two_crosswise (e : Int) : (e * e - 0 * 0) + (0 * 0 - e * e) = 0 ∧ e * 0 + 0 * e = 0 := by constructor <;> omega
