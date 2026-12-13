# Independent check at one gamma_C: (1) the whole scan at 80 digits; (2) the minimising root by python-flint
# (rigorous complex_roots of the exact rational sextic) and its excess with the interval bounds of lem:is-offsets (b).
import sys, pickle
from fractions import Fraction as F
import mpmath as mp
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
import engine
g = int(sys.argv[1])
mp.mp.dps = 80
engine.d0 = (mp.sqrt(562501) - 750)/500
engine.d1 = (mp.sqrt(17 + 2*engine.z - mp.sqrt(1000001000001)/125000) - 3)/2
engine.eps0 = engine.d0 - 4*engine.d1
o = engine.scan(mp.mpf(1)/g)
print('80 digits:', o['N3'], o['Nc'], mp.nstr(o['S1'], 15), mp.nstr(o['S2'], 15))
for t in o['ex2'][:3]: print('  excess', mp.nstr(t[0], 10), 'l', t[1], 'p,q', t[2], t[3])
l, p, q = o['ex2'][0][1], o['ex2'][0][2], o['ex2'][0][3]
import flint
D = pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt/polys.pkl','rb'))
h = F(1, g); k = l*(l+2)
co = []
for dct in D['P']:
    s = F(0)
    for (j, m), c in dct.items(): s += F(c.p, c.q) * k**j * h**m
    co.append(s)
poly = flint.fmpq_poly([flint.fmpq(c.numerator, c.denominator) for c in reversed(co)])
flint.ctx.prec = 300
rts = poly.complex_roots()
d0lo, d0hi = F("1.333332740741267489126658250e-6"), F("1.333332740741267489126658252e-6")
d1lo, d1hi = F("3.333330462964850822194855e-7"), F("3.333330462964850822194865e-7")
for r, mult in rts:
    re = r.real
    if 2 < float(re.mid()) < 3:
        rlo = F(str(re.lower().str(60, radius=False))) if False else None
        # interval for y = 3 - Re
        mid = F(re.mid().str(70, radius=False).replace(' ', '')); rad = F(re.rad().str(5, radius=False).replace(' ',''))
        ylo, yhi = 3 - mid - rad, 3 - mid + rad
        lo = p*d0lo + q*d1lo - yhi; hi = p*d0hi + q*d1hi - ylo
        if abs(float(r.imag.mid())) < 1e-30 and -1e-12 < float(lo) < 1e-12:
            print('flint root', re.mid().str(30), 'radius', float(rad), 'excess in (%.10e, %.10e)' % (float(lo), float(hi)), 'mult', mult)
