
# R - r = O((r - r_s)^8) near r_s (and the analogue at r_e) for the exact data of prop:cone-exact.
import sympy as sp
t, x, rr = sp.symbols('t x r')
for lam in (sp.Integer(1), 1 / sp.sqrt(10)):
    vfun = 2 * (rr - 10) + sp.log(11 * (rr - 1) / (9 * (rr + 1)))
    for (vend, name) in ((sp.Rational(1, 2), 'r_s'), (sp.Rational(7, 2), 'r_e')):
        r0 = sp.nsolve(vfun - vend, rr, 10.2 if name == 'r_s' else 11.7, prec=50)
        r = r0 + t
        vv = vfun.subs(rr, r)
        sig = sp.sin(sp.pi * (vv - sp.Rational(1, 2)) / 3)
        phi = lam / 2 * r**sp.Rational(-3, 2) * sig**4
        th = vv / lam
        A = sp.diff(phi * sp.cos(th), t)
        B = sp.diff(phi * sp.sin(th), t)
        H = (1 + x)**2 * A**2 - (1 - x**2) * A * B + (1 - x)**2 * B**2
        w = 4 * H / (9 * (1 + x**2))
        N = 10
        ws = sp.series(w, t, 0, N).removeO()
        ws = sp.expand(ws)
        cw = [sp.N(ws.coeff(t, k).subs(x, sp.Rational(1, 3)), 15) for k in range(N)]
        # solve R'' = -w R with R = r0 + t + sum c_k t^k (k>=2), as series
        c = {0: r0, 1: sp.Integer(1)}
        wc = [ws.coeff(t, k) for k in range(N)]
        for k in range(2, N + 2):
            # coefficient of t^(k-2) in -wR : -(sum_j wc[j] c[k-2-j])
            s = -sum(wc[j] * c[k - 2 - j] for j in range(0, k - 1) if j < N and (k - 2 - j) in c)
            c[k] = sp.expand(s / (k * (k - 1)))
        vals = [sp.N(c[k].subs(x, sp.Rational(1, 3)), 12) for k in range(2, N + 2)]
        print('lambda=%s %s=%s' % (lam, name, sp.N(r0, 12)))
        print('  w coeffs t^0..t^9 at x=1/3:', cw)
        print('  R coeffs t^2..t^11 at x=1/3:', vals)
