import sympy as sp, time
from chform import build, x, q, ES, OM2, J
from regform import regular_components
t0 = time.time()
fc = build()
fr = regular_components(x, J, ES, OM2, one=sp.Integer(1))
w = (1 + x) * (1 - x)
for ab in fc:
    target = fr[ab] * (q if ab in ('lx', 'nx') else 1)
    d = sp.together(sp.expand(fc[ab] - target))
    num, den = sp.fraction(d)
    num = sp.expand(num)
    # reduce q^2 -> w
    pn = sp.Poly(num, q)
    red = sum(c * w**(k // 2) * (q if k % 2 else 1) for (k,), c in pn.terms())
    red = sp.expand(red)
    print(ab, 'chapter - regular == 0:', red == 0, '%.0f s' % (time.time() - t0), flush=True)
