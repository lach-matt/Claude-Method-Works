"""R2 check for RR35-n2, independent of the referee's script.
env(v) = sin^4(pi (v - 1/2)/3) on [1/2, 7/2]; env(2 + u) = cos^4(pi u/3), so
e^(-2iw) ehat(w) = int_{-3/2}^{3/2} cos^4(pi u/3) cos(w u) du
                 = sin(3w/2) [3/(4w) - w/(w^2 - b) + w/(4(w^2 - 4b))],  b = 4 pi^2/9,
derived by hand (cos^4 = 3/8 + cos(2t)/2 + cos(4t)/8). The script checks this closed form against direct
quadrature of the defining integral int env(v) e^(iwv) dv, then evaluates |ehat| w^5 at the doubling points,
over the integers and over a fine grid, and its asymptote 3 b^2 |sin(3w/2)| = (16 pi^4/27)|sin(3w/2)|.
Negative control: the asymptote's amplitude must differ from that of a wrong exponent (w^4 or w^6 scaling)."""
from mpmath import mp, mpf, sin, pi, quad, expj, linspace, exp, fabs
mp.dps = 30
b = 4*pi**2/9
def F(w):
    w = mpf(w)
    return sin(3*w/2)*(3/(4*w) - w/(w**2 - b) + w/(4*(w**2 - 4*b)))
def ehat_quad(w):
    w = mpf(w)
    f = lambda v: sin(pi*(v - mpf(1)/2)/3)**4*expj(w*v)
    return quad(f, linspace(mpf(1)/2, mpf(7)/2, 4 + int(w)))
for w in [3, 10, 37, 160, 320]:
    q = ehat_quad(w)
    c = expj(2*mpf(w))*F(w)
    print('w = %3d  |closed - quad| = %s   |ehat| = %s' % (w, mp.nstr(abs(c - q), 3), mp.nstr(abs(q), 6)))
print('doubling points:', [(w, mp.nstr(fabs(F(w))*mpf(w)**5, 5)) for w in [10, 20, 40, 80, 160, 320]])
ints = [(fabs(F(w))*mpf(w)**5, w) for w in range(10, 321)]
print('integers 10..320: min', mp.nstr(min(ints)[0], 5), 'at', min(ints)[1], '; max', mp.nstr(max(ints)[0], 5), 'at',
      max(ints)[1])
outside = [w for (x, w) in ints if not (17 <= x <= 61)]
print('integers 10..320 with the value outside [17, 61]:', len(outside), 'of', len(ints))
print('asymptotic amplitude 3b^2 = 16 pi^4/27 =', mp.nstr(3*b**2, 6))
for w in [1000, 10000]:
    print('  w = %d: w^5 F / sin(3w/2) = %s' % (w, mp.nstr(F(w)*mpf(w)**5/sin(3*mpf(w)/2), 8)))
# sign changes of F on [10, 320]: real zeros, so |ehat| w^5 has infimum 0 there
zs = [w for w in range(10, 320) if F(w)*F(w + 1) < 0]
print('sign changes of e^(-2iw) ehat on integer intervals in [10, 320]:', len(zs))
