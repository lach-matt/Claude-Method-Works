"""Build and run the two variant evaluations used for orientation only (not for any claim):
  squares : at the points of G, squares (eta^2, tau^2, k^2, kbar^2, psi_L^2, psi_Y^2, psi_E^2) taken as the range of x^2
            instead of the product rule, to see whether that reading changes the one disagreeing entry;
  collected: at the points of G, N(E,E) with the 1/(2 Omega^2) terms of Ric(E,E), h_A(E,E), h_B(E,E) collected;
  midrad  : on the boxes of Pi*, every interval product formed by the midpoint-radius rule of sec:tab-d-tables,
            to see how far that rule accounts for the excess of the printed first-kind integers.
Run from the unit directory:  python3 checks/variants.py squares|collected|midrad"""
import sys, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
which = sys.argv[1]
os.makedirs('work/variant', exist_ok=True); os.makedirs('work/midrad', exist_ok=True)
for f in ('cheb.py', 'centre.py'):
    for dd in ('work/variant', 'work/midrad'):
        open(os.path.join(dd, f), 'w').write(open(os.path.join(here, f)).read())
rules = open(os.path.join(here, 'rules.py')).read()
jets = open(os.path.join(here, 'jets.py')).read()
if which == 'squares':
    import re
    r = rules
    for a, b in (('(eta * eta)', 'sq(eta)'), ('(tau * tau)', 'sq(tau)'), ('pL * pL', 'sq(pL)'), ('pY * pY', 'sq(pY)'),
                 ('pE * pE', 'sq(pE)')):
        r = r.replace(a, b)
    r = re.sub(r' k \* k$', ' sq(k)', r, flags=re.M); r = re.sub(r'kb \* kb$', 'sq(kb)', r, flags=re.M)
    r += '''
def sq(j):
    """order 0 only: the range of x^2"""
    lo, hi = j.lo, j.hi
    a = np.minimum(np.abs(lo), np.abs(hi)); bb = np.maximum(np.abs(lo), np.abs(hi))
    zero = (lo <= 0) & (hi >= 0)
    return Jet(j.c, np.where(zero, 0.0, dn(a * a)), up(bb * bb))
'''
    open('work/variant/rules.py', 'w').write(r); open('work/variant/jets.py', 'w').write(jets)
    p = open(os.path.join(here, 'points.py')).read().replace(
        "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))", "sys.path.insert(0, 'work/variant')")
    open('work/variant/points_v.py', 'w').write(p)
    subprocess.run([sys.executable, 'work/variant/points_v.py', 'work/tables.pkl', 'work/points_sq.pkl'], check=True)
    subprocess.run([sys.executable, os.path.join(here, 'points_compare.py'), 'work/tables.pkl', 'work/points_sq.pkl'], check=True)
elif which == 'collected':
    os.makedirs('work/v2', exist_ok=True)
    for f in ('cheb.py', 'centre.py', 'jets.py'):
        open(os.path.join('work/v2', f), 'w').write(open(os.path.join(here, f)).read())
    old = "    f['xx'] = Nn['EE'] * rho\n"
    new = """    EpE_A = (mu * mu) * (Ad['xx'] - zeta['x'] * Ad['x']); EpE_B = (mu * mu) * (Bd['xx'] - zeta['x'] * Bd['x'])
    coll = Lkb + Yk + (k * kb).scale(2) + kb * (G['A']['L'] + G['B']['L']) + k * (G['A']['Y'] + G['B']['Y'])
    NEE = -Eeta.scale(2) - (eta * eta).scale(2) - (tau * tau).scale(2) + (coll * iOm2).scale(Fr(1, 2)) \\
          - EpE_A - G['A']['E'] * G['A']['E'] - EpE_B - G['B']['E'] * G['B']['E']
    f['xx'] = NEE * rho
"""
    assert old in rules
    open('work/v2/rules.py', 'w').write(rules.replace(old, new))
    p = open(os.path.join(here, 'points.py')).read().replace(
        "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))", "sys.path.insert(0, 'work/v2')")
    open('work/v2/points_v2.py', 'w').write(p)
    subprocess.run([sys.executable, 'work/v2/points_v2.py', 'work/tables.pkl', 'work/points_v2.pkl'], check=True)
    subprocess.run([sys.executable, os.path.join(here, 'points_compare.py'), 'work/tables.pkl', 'work/points_v2.pkl'], check=True)
elif which == 'midrad':
    old = jets[jets.index('def iv_mul'):jets.index('def const_iv')]
    new = '''def iv_mul(alo, ahi, blo, bhi):
    # midpoint-radius product rule [m +- r][m' +- r'] in [mm' +- (|m| r' + |m'| r + r r')]
    m1 = 0.5 * (alo + ahi); r1 = up(np.maximum(ahi - m1, m1 - alo))
    m2 = 0.5 * (blo + bhi); r2 = up(np.maximum(bhi - m2, m2 - blo))
    mm = m1 * m2
    rr = up(up(up(np.abs(m1) * r2) + up(np.abs(m2) * r1)) + up(r1 * r2))
    rr = up(rr + np.abs(mm) * 2.3e-16)
    return dn(mm - rr), up(mm + rr)

'''
    open('work/midrad/jets.py', 'w').write(jets.replace(old, new)); open('work/midrad/rules.py', 'w').write(rules)
    b = open(os.path.join(here, 'boxes.py')).read().replace(
        "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))", "sys.path.insert(0, 'work/midrad')")
    open('work/midrad/boxes_mr.py', 'w').write(b)
    subprocess.run([sys.executable, 'work/midrad/boxes_mr.py', 'work/tables.pkl', 'star', 'work/boxstar_mr.pkl'], check=True)
