"""RR63: completeness of the tables of sec:tab-is, by rigorous root isolation (python-flint, arb balls).

For l = 0..1100, every root of P_l (C for l = 0) with real part in (2, 3), other than 2, is matched to exactly one row
of the two tables, and every row is matched; real roots to the real table in increasing order (column j), roots of
positive imaginary part to the non-real table.  Also checks the printed bounds of lem:is-offsets (b) used by the
reduction (71-explicit-constants.md:3042-3045) against arb enclosures of the closed forms of lem:is-offsets (a).
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
import flint
from flint import fmpz_poly, arb, acb
from check_tab_is import R, C, coeffs, dec_int   # noqa: E402  (runs the row checks too)

flint.ctx.prec = 300
ok = True


def rep(name, cond, extra=''):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name + ('  ' + extra if extra else ''))
    ok = ok and bool(cond)


real_rows = {}
for ln, c in R:
    real_rows.setdefault(int(c[0]), []).append(arb(c[2]))
cplx_rows = {int(c[0]): (arb(c[1]), arb(c[2])) for ln, c in C}

bad = []
for l in range(0, 1101):
    p = fmpz_poly(coeffs(l))
    roots = p.complex_roots()
    reals, ups = [], []
    for z, mult in roots:
        re, im = z.real, z.imag
        if l == 1 and (re - 2).contains(0) and im.contains(0):
            # the root 2 of P_1, excluded from Z; check it exactly
            assert sum(ck * 2**k for k, ck in enumerate(coeffs(1))) == 0
            continue
        if not (re > 2 and re < 3):
            if (re > 2 or re < 3) and (re.contains(2) or re.contains(3)):
                bad.append((l, 'undecided', z))
            continue
        if mult != 1:
            bad.append((l, 'multiple', z))
        if im.is_zero() or (im.contains(0) and not (im > 0 or im < 0)):
            reals.append(re)
        elif im > 0:
            ups.append(z)
    rr = real_rows.get(l, [])
    if len(rr) != len(reals):
        bad.append((l, 'real count', len(rr), len(reals)))
    else:
        for t, (a, b) in enumerate(zip(sorted(reals, key=lambda u: float(u.mid())), rr)):
            # the row interval (r, r + 1e-21) must meet the enclosure
            if not (a.upper() > b and a.lower() < b + arb('1e-21')):
                bad.append((l, 'real mismatch', t + 1, a, b))
    if (l in cplx_rows) != (len(ups) == 1) or len(ups) > 1:
        bad.append((l, 'nonreal count', l in cplx_rows, len(ups)))
    elif ups:
        A, B = cplx_rows[l]
        z = ups[0]
        if not (abs(z.real - A) < arb('1e-21') or (z.real - A).contains(0)) or not (abs(z.imag - B) < arb('1e-20')):
            bad.append((l, 'nonreal mismatch', z, A, B))
rep('every root in 2 < Re < 3 (other than 2) of P_l, l <= 1100, is a row, and every row is matched', not bad, str(bad[:5]))

# lem:is-offsets (b) bounds against the closed forms of (a)
z = arb(1) / 250000
d0 = (arb(562501).sqrt() - 750) / 500
D = arb(1000001000001)
I = 17 + 2 * z - D.sqrt() / 125000
d1 = (I.sqrt() - 3) / 2
e0 = d0 - 4 * d1
d0l, d0u = arb('1.333332740741267489126658250e-6'), arb('1.333332740741267489126658252e-6')
d1l, d1u = arb('3.333330462964850822194855e-7'), arb('3.333330462964850822194865e-7')
e0l, e0u = arb('5.55555327160248712250e-13'), arb('5.55555327160248716252e-13')
rep('d0 in printed bounds', d0 > d0l and d0 < d0u, d0.str(40))
rep('d1 in printed bounds', d1 > d1l and d1 < d1u, d1.str(40))
rep('eps0 in printed bounds', e0 > e0l and e0 < e0u, e0.str(30))
print('ALL OK' if ok else 'SOME FAIL')
