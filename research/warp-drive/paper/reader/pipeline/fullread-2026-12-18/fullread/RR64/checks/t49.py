# RR64 check: tables of sec:tab-t49 (discriminant D and resultant S at gamma_C = 1e6), exact integer arithmetic.
import re, sys
import sympy as sp
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(TAB, encoding='utf-8').read().split('\n')
def num(s):
    s = s.replace('−', '-').replace(' ', '')
    return int(s)
k, i, w, s, y = sp.symbols('kappa iota w s y')
pi = {6: -64, 5: -255998991, 4: 192*k - 319994650002515,
      3: 511997982*k - 127994763015010999375,
      2: -192*k**2 + 319992327003268*k + 895982956005094002579,
      1: -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
      0: 64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000}
P = sum(pi[j]*i**j for j in range(7))
# ---- parse the printed coefficients (lines 2256..2358), joining continuation lines
def parse_block(lo, hi, pat):
    out = {}
    cur = None
    for n in range(lo-1, hi):
        t = L[n]
        m = re.match(pat, t)
        if m:
            cur = m.group(1)
            out[cur] = m.group(2)
        elif cur and re.match(r'^\s{8,}[−0-9]', t):
            out[cur] += ' ' + t.strip()
        else:
            cur = None
    return {a: num(b) for a, b in out.items()}
D = parse_block(2256, 2300, r'^\s+𝔡_(\d) = (.*)$')
Sres = parse_block(2302, 2360, r'^\s+s_\((\d+,\d)\) = (.*)$')
print('parsed', len(D), 'D coefficients and', len(Sres), 's coefficients')
# ---- discriminant
Pp = sp.Poly(P, i)
disc = sp.discriminant(Pp)  # sympy: standard discriminant
disc = sp.Poly(sp.expand(disc), k)
Dc = sp.Poly(sum(D[str(j)]*k**j for j in range(10)), k)
print('disc == 144*D:', sp.expand(disc.as_expr() - 144*Dc.as_expr()) == 0)
# ---- resultant
Q = sp.Poly(sp.expand(P.subs(i, sp.Symbol('K') + w)), w)
K = sp.Symbol('K')
phi = [Q.coeff_monomial(w**j) for j in range(7)]
A = phi[0] - phi[2]*s + phi[4]*s**2 - phi[6]*s**3
B = phi[1] - phi[3]*s + phi[5]*s**2
print('phi5 =', sp.expand(phi[5]), ' phi6 =', phi[6])
R = sp.resultant(sp.Poly(A, s), sp.Poly(B, s))
R = sp.expand(R)
Sc = sum(v*K**int(a.split(',')[0])*k**int(a.split(',')[1]) for a, v in Sres.items())
print('Res == 4*S:', sp.expand(R - 4*Sc) == 0)
# check P(K+iy) = A(y^2) + i y B(y^2)
lhs = sp.expand(P.subs(i, K + sp.I*y))
rhs = sp.expand(A.subs(s, y**2) + sp.I*y*B.subs(s, y**2))
print('P(k+iy)=A+iyB:', sp.expand(lhs - rhs) == 0)
