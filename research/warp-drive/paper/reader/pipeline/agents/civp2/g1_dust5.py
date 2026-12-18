import sympy as sp
u, v, th, p1, p2 = sp.symbols('u v th p1 p2')
X = [u, v, th, p1, p2]
a = sp.Function('a')(u, v, th); c = sp.Function('c')(u, v, th); b = sp.Function('b')(u, v, th)
A = sp.Function('A')(u, v, th); B = sp.Function('B')(u, v, th); q = sp.Function('q')(u, v, th)
psi = A + B
h3 = sp.Matrix([[sp.exp(2*c)*b**2, -2*sp.exp(2*a), -sp.exp(2*c)*b], [-2*sp.exp(2*a), 0, 0], [-sp.exp(2*c)*b, 0, sp.exp(2*c)]])
g3 = sp.exp(-2*psi)*h3
g5 = sp.zeros(5); g5[:3, :3] = g3; g5[3, 3] = sp.exp(2*A); g5[4, 4] = sp.exp(2*B)
g5i = g5.inv(); h3i = h3.inv()
sg5 = sp.sqrt(-g5.det()); sh = sp.sqrt(-h3.det())
for k in (0, 1):  # du, dv
    P5 = g5i[:, k]; P3 = h3i[:, k]
    d5 = sum(sp.diff(sg5*q*P5[i], X[i]) for i in range(5))/sg5
    d3 = sum(sp.diff(sh*q*P3[i], X[i]) for i in range(3))/sh
    print(k, sp.simplify(d5 - sp.exp(2*psi)*d3))
