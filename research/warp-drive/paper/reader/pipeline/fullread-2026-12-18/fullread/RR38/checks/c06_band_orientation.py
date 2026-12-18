"""RR38 check c06 (orientation, floating point): the band multipliers Theta = z Psi(z) of prop:band-polynomial with
the rows Psi_5, Psi_7, Psi_11 as the tables chapter lists them; min_I w, min_I phi', max_I phi' and p_I, p_inf against
w_*, m_*, m^*; and G_(l_1) >= 0 on [-1, 1]. Not evidence for a bound."""
import sympy as sp
from sympy import Rational as R
z = sp.Symbol('z')
Xi = (1 + z)**2*(1 - z)**3
rows = {5: (1 + R(11, 20)*z - R(1, 4)*z**2 - R(9, 40)*z**3, 0.87, 0.0455, 0.75, R(163303, 163840), R(43, 40)),
        7: (1 + R(29, 50)*z - R(33, 50)*z**2 - R(11, 25)*z**3 + R(21, 50)*z**4, 1.30, 0.031, 0.74, R(1367107, 1638400), R(9, 10)),
        11: (1 + R(8, 25)*z - R(137, 100)*z**2 - R(31, 100)*z**3 + R(19, 20)*z**4, 1.80, 0.0210, 0.72, R(1663809, 3276800), R(59, 100))}
for l1, (Psi, ws, ms, Ms, pI, pinf) in rows.items():
    Th = z*Psi
    a, b = l1*(l1 + 2) + R(3, 4), R(9, 4)
    Vy = a*z + b/4*(1 - z)*(1 + 3*z)
    G = sp.expand(2*Th*Vy - R(1, 2)*sp.diff(Xi, z, 2)*sp.diff(Th, z) - R(3, 2)*sp.diff(Xi, z)*sp.diff(Th, z, 2) - Xi*sp.diff(Th, z, 3))
    eta = (1 + z)*(1 - z)**R(3, 2)*2**R(-5, 2)
    w = sp.lambdify(z, eta*G, 'math'); ph = sp.lambdify(z, 4*eta*sp.diff(Th, z), 'math'); Gf = sp.lambdify(z, G, 'math')
    zs = [-R(7, 18) + (R(7, 8) + R(7, 18))*k/4000 for k in range(4001)]
    zs = [float(v) for v in zs]
    mw = min(w(v) for v in zs); mp_ = min(ph(v) for v in zs); Mp = max(ph(v) for v in zs)
    Gmin = min(Gf(-1 + 2*k/4000) for k in range(4001))
    pI_c = max(abs(Th.subs(z, R(7, 8))), abs(Th.subs(z, -R(7, 18)))); pinf_c = max(Psi.subs(z, 1), Psi.subs(z, -1))
    good = mw >= ws and mp_ >= ms and Mp <= Ms and Gmin >= 0 and pI_c == pI and pinf_c == pinf
    print(('OK   ' if good else 'FAIL ') + f"Psi_{l1}: min_I w={mw:.4f} (w_*={ws}), phi' in [{mp_:.5f}, {Mp:.4f}] (m_*={ms}, m^*={Ms}), "
          f"min G on [-1,1]={Gmin:.4g}, p_I={pI_c} p_inf={pinf_c}")
