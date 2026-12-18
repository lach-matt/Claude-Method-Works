# Private check: the sequence (c) of P-APPC2 (eq:appc-rhs), read from the text and evaluated in exact rationals, solves
# the five equations of the regular residual (regform, the axis-regular scheme) for the five second derivatives.
import re, sys, random
from fractions import Fraction as Fr
sys.path.insert(0, sys.argv[2])
from regform import regular_components
txt = open(sys.argv[1]).read()
a = txt.index('    t₀ := Ω⁻² ⊙ s_v'); b = txt.index('{#eq:appc-rhs}')
defs = []
for l in txt[a:b].split('\n'):
    if not l.strip(): continue
    m = re.match(r'^    (\S+) := (.*)$', l)
    if m: defs.append([m.group(1), m.group(2)])
    else: defs[-1][1] += ' ' + l.strip()
SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
def tr(e):
    e = e.replace('Ω⁻²', 'iOM2').replace('Ω²', 'OM2').replace('e^(−S)', 'iES').replace('e^S', 'ES').replace('R⁻¹', 'iR')
    e = e.translate(SUB).replace('⊙', '*').replace('−', '-').replace('X_m', 'Xm').replace('X_n', 'Xn').replace('X_R', 'XR')
    e = re.sub(r'\((\d+)/(\d+)\)', r'Fr(\1,\2)', e)
    return e
code = [(n.translate(SUB).replace('X_m','Xm').replace('X_n','Xn').replace('X_R','XR').replace('X_W','XW').replace('X_s','Xs'), tr(e)) for n, e in defs]
print('definitions', len(code))
FN = ('R', 'm', 'n', 'W', 's'); D2 = ('', 'u', 'v', 'x', 'uu', 'uv', 'vv', 'ux', 'vx', 'xx')
def rnd(): return Fr(random.randint(-40, 40), random.randint(1, 13))
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
def trial(xv):
    J = {f: {d: rnd() for d in D2} for f in FN}
    J['R'][''] = Fr(random.randint(1, 40), random.randint(1, 13))
    ES = Fr(random.randint(1, 30), random.randint(1, 11)); OM2 = Fr(random.randint(1, 30), random.randint(1, 11))
    env = dict(Fr=Fr, x=xv, R=J['R'][''], iR=1/J['R'][''], ES=ES, iES=1/ES, OM2=OM2, iOM2=1/OM2)
    for f in FN:
        for d in D2:
            if d: env[f + '_' + d] = J[f][d]
        if f in 'mns': env[f] = J[f]['']
    for n, e in code:
        env[n] = eval(e, env)
    J['R']['uv'], J['m']['uv'], J['n']['uv'], J['W']['uv'], J['s']['vv'] = env['XR'], env['Xm'], env['Xn'], env['XW'], env['Xs']
    f = regular_components(xv, J, ES, OM2, one=Fr(1))
    return f
bad = 0
for k in range(int(sys.argv[4]) if len(sys.argv) > 4 else 20):
    xv = rnd() / 7
    if xv in (1, -1): continue
    f = trial(xv)
    e1 = (f['11'] - f['xx']) / (1 + xv); e2 = (f['22'] - f['xx']) / (1 - xv)
    vals = [e1, e2, f['xx'], f['ln'], f['lx']]
    if any(v != 0 for v in vals): bad += 1; print('nonzero', [float(v) for v in vals])
print('trials with a nonzero equation:', bad)
# divisibility: f_11 - f_xx at x = -1 and f_22 - f_xx at x = 1, for arbitrary jets (second derivatives arbitrary too)
def jets():
    J = {f: {d: rnd() for d in D2} for f in FN}; J['R'][''] = Fr(random.randint(1, 40), random.randint(1, 13)); return J
nz = 0
for k in range(20):
    J = jets(); ES = Fr(random.randint(1, 30), random.randint(1, 11)); OM2 = Fr(random.randint(1, 30), random.randint(1, 11))
    f = regular_components(Fr(-1), J, ES, OM2, one=Fr(1)); g = regular_components(Fr(1), J, ES, OM2, one=Fr(1))
    if f['11'] != f['xx'] or g['22'] != g['xx']: nz += 1
print('divisibility failures:', nz)
