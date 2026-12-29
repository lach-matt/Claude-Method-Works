/- Check912.lean: small algebra for the second reader on gravity and l.  Lean 4, core only. -/
namespace Check912

/-- order of two things made of (q, p | T, c): [q,p] = hg, [T,c] = hc -/
def br (hg hc : Int) (x y : Int × Int × Int × Int) : Int :=
  hg * (x.1 * y.2.1 - x.2.1 * y.1) + hc * (x.2.2.1 * y.2.2.2 - x.2.2.2 * y.2.2.1)

-- energy p^2/2 + c q, after a time t: twice q, p, six times the partner, c (in q, p, T, c at the start)
def q2 (t : Int) : Int × Int × Int × Int := (2, 2 * t, 0, -(t * t))
def p1 (t : Int) : Int × Int × Int × Int := (0, 1, 0, -t)
def T6 (t : Int) : Int × Int × Int × Int := (6 * t, 3 * t * t, 6, -(t * t * t))
def c1 : Int × Int × Int × Int := (0, 0, 0, 1)

/-- partner and push stay two things just when the quanta are alike -/
theorem tie (t hg hc : Int) : br hg hc (T6 t) (p1 t) = 6 * ((hg - hc) * t) := by
  simp only [br, T6, p1]; grind
theorem one_quantum (hg hc : Int) (two : br hg hc (T6 1) (p1 1) = 0) : hg = hc := by
  rw [tie] at two; omega
/-- THE THIRD DOOR: a plain amount (hc = 0).  The shape keeps its quantum at all times, the amount stays plain ... -/
theorem plain_amount_is_sound (t hg : Int) : br hg 0 (q2 t) (p1 t) = 2 * hg ∧ br hg 0 (q2 t) c1 = 0 ∧ br hg 0 (p1 t)
    c1 = 0
    ∧ br hg 0 (T6 t) c1 = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> simp only [br, q2, p1, T6, c1] <;> grind
/-- ... and the partner is then a reading of the shape: its order with the push is the time's own, not nought -/
theorem partner_only_a_reading (hg : Int) (h : hg ≠ 0) : br hg 0 (T6 1) (p1 1) ≠ 0 := by
  rw [tie]; omega

/-- two values of the amount at once (u, v) against one unknown value: what leaves the amount alone (a on the one, b
on the other)
sees only u u and v v; what turns one value into the other sees u v -/
theorem sum_or_unknown (u v a b x : Int) :
    (u * (a * u + x * v) + v * (x * u + b * v)) - (a * (u * u) + b * (v * v)) = 2 * x * (u * v) := by grind

/-- lines filling p of D directions push +1 on theirs and -1 on the others (halves left out): in all 2p - D -/
theorem lines_sum (D p : Int) : p * 1 + (D - p) * (-1) = 0 ↔ D = 2 * p := by constructor <;> intro h <;> omega

/-- 734's law: six times the bulk's strength number times the bend is Q (alpha p^2) c.  The bend has no alpha in it -/
theorem bend_without_G (al Q p c b : Int) (h : al ≠ 0) (flat : 6 * al * b = 6 * (Q * (al * (p * p)) * c)) :
    b = Q * (p * p) * c := by
  have e : 6 * al * b = 6 * al * (Q * (p * p) * c) := by rw [flat]; grind
  exact Int.eq_of_mul_eq_mul_left (by omega) e
end Check912
