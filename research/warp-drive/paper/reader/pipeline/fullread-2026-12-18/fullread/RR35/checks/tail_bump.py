"""RR35: rem:own-tail-bump (Ch 44), mpmath.
env_b(v) = exp(-1/(1-y^2)), y = (v-2)/(3/2), on [1/2, 7/2]; e^(-2iw) ehat_b(w) = (3/2) int_{-1}^{1} exp(-1/(1-y^2)) cos(1.5 w y) dy
(real, env_b even about v = 2), computed by Gauss-Legendre quadrature on subintervals at 25 digits.
sin^4 envelope: env(v) = sin^4(pi (v - 1/2)/3) on [1/2, 7/2], whose transform is computed in closed form from
sin^4 x = 3/8 - cos(2x)/2 + cos(4x)/8, x = pi (v - 1/2)/3 in [0, pi]."""
from mpmath import mp, mpf, quad, exp, cos, sin, pi, findroot, linspace, expj, mpc
mp.dps = 25
def eb(w):
    f = lambda y: exp(-1/(1 - y**2))*cos(mpf(3)/2*w*y) if abs(y) < 1 else mpf(0)
    pts = linspace(-1, 1, 3 + int(2*w))
    return mpf(3)/2*quad(f, pts)
print('|ehat_b(1/lambda)| at lambda = 2^-1 .. 2^-7:')
vals = {}
for k in range(1, 8):
    w = mpf(2)**k
    vals[k] = abs(eb(w))
    print('  lambda = 2^-%d, w = %d : %s' % (k, 2**k, mp.nstr(vals[k], 6)))
print('  ratio |e(128)|/|e(32)| =', mp.nstr(vals[7]/vals[5], 6), ' vs (1/4)^5 =', mp.nstr(mpf(1)/1024, 6),
      ' (falls faster than lambda^5 over [2^-7, 2^-5]:', vals[7]/vals[5] < mpf(1)/1024, ')')
grid = [mpf(j)/10 for j in range(1, 130)]
vg = [eb(w) for w in grid]
zeros = []
for j in range(len(grid) - 1):
    if vg[j]*vg[j + 1] < 0:
        zeros.append(findroot(eb, (grid[j], grid[j + 1]), solver='anderson'))
print('zeros of e^(-2iw) ehat_b(w) in (0, 12.9]:', [mp.nstr(z, 6) for z in zeros])
print('spacings:', [mp.nstr(zeros[i + 1] - zeros[i], 4) for i in range(len(zeros) - 1)])
def I(k):
    """int_0^pi e^(i k x) dx"""
    if k == 0:
        return mpc(pi)
    return (expj(k*pi) - 1)/(mpc(0, 1)*k)
def Icos(k, n):
    """int_0^pi e^(i k x) cos(n x) dx"""
    return (I(k + n) + I(k - n))/2
def es(w):
    k = 3*w/pi
    return expj(w/2)*(3/pi)*(mpf(3)/8*I(k) - Icos(k, 2)/2 + Icos(k, 4)/8)
# cross-check the closed form against quadrature at one frequency
w0 = mpf(10)
q0 = quad(lambda v: sin(pi*(v - mpf(1)/2)/3)**4*expj(w0*v), linspace(mpf(1)/2, mpf(7)/2, 25))
print('closed form vs quadrature at w = 10:', mp.nstr(abs(es(w0) - q0), 3))
ints = [abs(es(mpf(w)))*mpf(w)**5 for w in range(10, 321)]
print('sin^4 envelope: min, max of |ehat(w)| w^5 over integer w = 10..320:', mp.nstr(min(ints), 5), mp.nstr(max(ints), 5))
fine = [abs(es(mpf(w)/10))*(mpf(w)/10)**5 for w in range(100, 3201)]
print('  over w = 10..320 in steps of 0.1:', mp.nstr(min(fine), 5), mp.nstr(max(fine), 5))
print('  at w = 10, 20, ..., 320:', [(w, mp.nstr(abs(es(mpf(w)))*mpf(w)**5, 5)) for w in [10, 20, 40, 80, 160, 320]])
