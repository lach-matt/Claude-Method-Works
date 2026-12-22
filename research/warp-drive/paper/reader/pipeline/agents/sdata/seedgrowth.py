# Seed on N0 (v = 1/2): R_s(u) from G(R) = H(u, 1/2); integrating factor (r_s/R)^(3/2); e^(2W) = f(R)/(2 f(-u)).
# Plain floating point (FLOAT): an estimate for the report, not an enclosure.
from mpmath import mp, mpf, log, findroot, quad, exp
mp.dps = 30
f = lambda r: 1 - 1/r**2
G = lambda R: 2*R + log((R-1)/(R+1))
H = lambda u, v: v - 2*u + log((u+1)/(u-1))
def Rs(u, v=mpf(1)/2):
    return findroot(lambda R: G(R) - H(u, v), (mpf('1.0000001'), mpf(40)), solver='anderson')
rs = Rs(mpf(-10))
print('r_s =', rs)
for u in [mpf(-10), mpf(-6), mpf(-4), mpf(-2), mpf('-1.5'), mpf('-1.1')]:
    R = Rs(u); e2W = f(R)/(2*f(-u))
    print(float(u), 'R =', mp.nstr(R, 10), 'e2W =', mp.nstr(e2W, 8), '(r_s/R)^1.5 =', mp.nstr((rs/R)**1.5, 8))
# check dR/du = -2 e^(2W) at u=-2 numerically
u0 = mpf(-2); d = mpf('1e-10')
print('dR/du num', mp.nstr((Rs(u0+d)-Rs(u0-d))/(2*d), 10), ' -2e2W', mp.nstr(-2*f(Rs(u0))/(2*f(-u0)), 10))
print('4.996*3*exp(0.33) =', 4.996*3*float(exp(mpf('0.33'))))
print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])
