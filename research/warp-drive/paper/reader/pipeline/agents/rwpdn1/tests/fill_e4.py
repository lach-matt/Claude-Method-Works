#!/usr/bin/env python3
"""R-WP-DN1: fill the E4 placeholders in the draft review and the fixed copy. Usage: fill_e4.py CTRL3_VALUE CTRL3_XCOEF"""
import sys
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpdn1/'
c3v, c3x = sys.argv[1], sys.argv[2]

e4 = ("I evaluated the line the construction never imposes, Ric(e₃, ∂_x) = Ric_ux + b Ric_xx (87:1359, the fourth line of "
      "eq:tl5-cip-ricci), which must vanish on N₁ once the imposed lines hold (`S/rwpdn1/tests/ricci_e4.py`, "
      "`tests/dev_e4.py`, a copy of `dev_n1.py` that also keeps ∂_u b). On seed-1 developments over v ∈ [1/2, 7/2] its "
      "value and x-coefficient are at most 2.1·10⁻⁶³ and 1.3·10⁻⁶² at x = 0.3, and 6.7·10⁻⁶³ and 4.5·10⁻⁶³ at x = 0.9, "
      "against W_u and Z of order 10⁻⁴ to 10⁻³: the development's truncation level. Controls on v ∈ [1/2, 3/2]: scaling the "
      "W_u source by 1 + 10⁻³⁰ raises it to 2.4·10⁻³⁴ and 3.9·10⁻³⁴, and scaling the Z source by 1 + 10⁻³⁰ to "
      "%s and %s, with E1 and E3 unchanged. Scaling the initial value of W_u instead leaves it at 1.5·10⁻⁶³, as it should: the "
      "W_u source does not involve W_u, so that change shifts W_u by a constant along N₁, which is the reparametrisation "
      "u ↦ U(u) and not an error. So the W_u and ∂_u b′ solves now have an independent check at two nodes. The report "
      "should cite it; the fixed copy does." % (c3v, c3x))

e4fix = ("at most 2.1·10⁻⁶³ (value) and 1.3·10⁻⁶² (x-coefficient) at x = 0.3 and 6.7·10⁻⁶³ and 4.5·10⁻⁶³ at x = 0.9, the "
         "development's truncation level; scaling the W_u source by 1 + 10⁻³⁰ raises it to 2.4·10⁻³⁴ and scaling the Z "
         "source by 1 + 10⁻³⁰ to %s, while E1 and E3 do not move. (Scaling the initial W_u does not move it, correctly: "
         "that is the reparametrisation u ↦ U(u).) It is an independent check of the W_u and ∂_u b′ solves "
         "(`S/rwpdn1/tests/dev_e4.py`, logs `S/rwpdn1/out/e4_*.log`)" % c3v)

for fn, key, txt in ((R + 'R-WP-DN1.draft.md', '<<E4>>', e4), (R + 'WP-DN1.fixed.md', '<<E4FIX>>', e4fix)):
    s = open(fn).read()
    assert s.count(key) == 1, (fn, key)
    open(fn, 'w').write(s.replace(key, txt))
    print('filled', key, 'in', fn)
