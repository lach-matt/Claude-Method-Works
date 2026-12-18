# Check prop:gap-sums and lem:ec-gauge-gap at z = 4e-6 with python-flint arb balls (exact formulas of
# prop:np-10-52 (i)) and exact rationals for the enclosure table built from eq:s14-theta.
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 400
z = arb(4) / 10**6
zr = Fr(4, 10**6)

def d1(l):
    u = l + 1
    w = (arb(u*u) + z + z*z/4).sqrt() - u
    return ((arb((2*u + 1)**2) + 2*z + 4*w).sqrt() - (2*u + 1)) / 2

def d2(l):
    u = l + 1
    w = (arb(u*u) + z + z*z/4).sqrt() - u
    return ((arb((2*u - 1)**2) + 2*z - 4*w).sqrt() - (2*u - 1)) / 2

frak0 = (arb(9)/4 + z).sqrt() - arb(3)/2
frak1 = d2(1)
delta2 = d2(2)
delta1p = d1(1)
lam = arb(15099) / 10000
print('frak0 =', frak0.str(20), ' text (1.3333327e-6, 1.3333334e-6)')
print('delta2 =', delta2.str(20), ' text (2.666655e-7, 2.666678e-7)')
print("delta'1 =", delta1p.str(20), ' text (5.999975e-7, 6.000025e-7)')
print('frak1 =', frak1.str(20), ' text (3.333330462964e-7, 3.333330462967e-7)')
A2 = z + z*z/4
w2 = (4 + A2).sqrt() - 2
B2 = 2*z - 4*w2
print('A2 =', A2.str(20), 'w2 =', w2.str(20), ' text (1.00000074999956e-6, 1.00000074999963e-6)')
print('B2 =', B2.str(20), ' text (3.99999700000147e-6, 3.99999700000177e-6)')
print('A2^2/64 =', (A2*A2/64).str(5), ' < 2.6e-13')

# brute force: least positive s - k over g, t, n
import math
gs = [('2', arb(2)), ('3', arb(3)), ('lam', lam)]
ts = [('0', arb(0)), ('1', arb(1)), ('1+frak0', 1 + frak0), ('1+delta2', 1 + delta2), ("1+delta'1", 1 + delta1p)]
vals = []
for gn, g in gs:
    for tn, t in ts:
        for k in (2, 3):
            y = k - g - t
            # least positive g+t+n*frak1-k
            if y < 0:
                vals.append((-y, gn, tn, k, 0))
            else:
                q = y / frak1
                n = int(math.ceil(float(q.mid())))
                # check q strictly between n-1 and n, or q == integer
                if not (q < n and q > n - 1):
                    print('ceiling not decided', gn, tn, k, q)
                vals.append((n*frak1 - y, gn, tn, k, n))
vals.sort(key=lambda x: float(x[0].mid()))
for v_ in vals[:8]:
    print(v_[0].str(12), v_[1:])
print('ratio least/delta50 =', (vals[0][0] / arb('1.941370568464e-8')).str(10))

# table of y/frak1
for name, y in [('1.4901', arb('1.4901')), ('1', arb(1)), ('0.4901', arb('0.4901')),
                ('0.4901-frak0', arb('0.4901') - frak0), ('0.4901-delta2', arb('0.4901') - delta2),
                ("0.4901-delta'1", arb('0.4901') - delta1p)]:
    q = y / frak1
    n = int(math.ceil(float(q.mid())))
    print(name, 'y/frak1 =', q.str(15), ' ceil', n, ' last col', (n*frak1 - y).str(10))

# ---- lem:ec-gauge-gap table: rows from eq:s14-theta with exact rationals
def row_d2(l):
    c = Fr(l, 2*(l + 1)*(2*l + 1))
    lo = c*zr*(1 - zr/(4*l) - zr/(2*(2*l + 1)**2))
    hi = c*zr
    return c, lo, hi

def row_d1(l):
    c = Fr(l + 2, 2*(l + 1)*(2*l + 3))
    lo = c*zr*(1 - 2*zr/(2*l + 3)**2)
    hi = c*zr*(1 + zr/(4*(l + 2)))
    return c, lo, hi

rows = []
for l in range(1, 10):
    c, lo, hi = row_d2(l)
    rows.append(('d2(%d)' % l, c, lo, hi, d2(l)))
for l in range(1, 9):
    c, lo, hi = row_d1(l)
    rows.append(('d1(%d)' % l, c, lo, hi, d1(l)))
rows.append(('frak0', Fr(1, 3), Fr(13333327, 10**13), Fr(13333334, 10**13), frak0))
rows.sort(key=lambda r: r[2])
text = {
 'd2(9)': ('9/380', '0.9473683105', '0.9473684211', '98.3830'),
 'd2(8)': ('4/153', '1.0457514960', '1.0457516340', '120.9148'),
 'd2(7)': ('7/240', '1.1666664896', '1.1666666667', '2.9239'),
 'd1(8)': ('5/171', '1.1695906173', '1.1695907603', '149.0903'),
 'd2(6)': ('3/91', '1.3186810832', '1.3186813187', '4.8480'),
 'd1(7)': ('9/272', '1.3235293751', '1.3235295589', '191.6216'),
 'd2(5)': ('5/132', '1.5151511870', '1.5151515152', '8.6579'),
 'd1(6)': ('4/105', '1.5238094696', '1.5238097143', '253.9675'),
 'd2(4)': ('2/45', '1.7777772894', '1.7777777778', '17.0939'),
 'd1(5)': ('7/156', '1.7948717099', '1.7948720513', '347.9842'),
 'd2(3)': ('3/56', '2.1428563411', '2.1428571429', '38.9608'),
 'd1(4)': ('3/55', '2.1818180375', '2.1818185455', '484.8465'),
 'd2(2)': ('1/15', '2.6666651200', '2.6666666667', '111.1108'),
 'd1(3)': ('5/72', '2.7777775034', '2.7777783334', '555.5509'),
 'd2(1)': ('1/12', '3.3333292592', '3.3333333334', '476.1898'),
 'd1(2)': ('2/21', '3.8095231875', '3.8095247620', '2190.4733'),
 'd1(1)': ('3/20', '5.9999980800', '6.0000020000', '7333.3250'),
 'frak0': ('1/3', '13.3333270000', '13.3333340000', None),
}
order_text = list(text.keys())
order_mine = [r[0] for r in rows]
print('order agrees with the text:', order_text == order_mine)
prev = None
for i, (name, c, lo, hi, exact) in enumerate(rows):
    tc, tlo, thi, tgap = text[name]
    flo, fhi = Fr(tlo) * Fr(1, 10**7), Fr(thi) * Fr(1, 10**7)
    okc = (Fr(tc) == c)
    oklo = flo <= lo        # printed lower bound below the eq:s14-theta lower bound
    okhi = fhi >= hi
    # the exact value inside the printed interval
    okex = (exact > arb(flo.numerator)/flo.denominator) and (exact < arb(fhi.numerator)/fhi.denominator)
    # tightness: printed lo within 1e-17 of computed lo (rounding to 10 digits of 1e-7)
    tight_lo = float((lo - flo) / Fr(1, 10**17))
    tight_hi = float((fhi - hi) / Fr(1, 10**17))
    line = '%-6s c ok=%s lo ok=%s (slack %.2f e-17) hi ok=%s (slack %.2f e-17) exact inside=%s' % (
        name, okc, oklo, tight_lo, okhi, tight_hi, okex)
    if i + 1 < len(rows):
        nname = rows[i + 1][0]
        nlo = Fr(text[nname][1]) * Fr(1, 10**7)
        gap = (nlo - fhi) / Fr(1, 10**10)
        line += ' gap=%.6f text %s' % (float(gap), tgap)
    print(line)
# d1(1) upper bound from eq:s14-theta
c, lo, hi = row_d1(1)
print('d1(1): theta-upper gives', float(hi*10**7), ' printed 6.0000020000 (looser, safe)')
print('dM: lower', float((Fr('1.1695906173') - Fr('1.1666666667'))*1000), 'e-10; upper',
      float((Fr('1.1695907603') - Fr('1.1666664896'))*1000), 'e-10')
print('exact d1(8)-d2(7) =', (d1(8) - d2(7)).str(15))
print('z/13680 =', float(zr/13680))
print('half of 2.92428e-10 =', 2.92428e-10/2, ' half of 2.9239e-10 =', 2.9239e-10/2)
