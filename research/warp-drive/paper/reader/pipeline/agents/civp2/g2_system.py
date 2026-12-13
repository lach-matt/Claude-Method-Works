"""G2: the evolution subsystem as L f = G in doubly-null form (CCTW (2.7)-(2.8)).
Unknowns (phi block, transported by Omega e3 = d_u + b d_th):
  chib, etab, om, qin, P0, P4, P1, W0, W4, W1     (P = psi-wave, W = omega-wave)
psi block (transported by Omega e4 = d_v):
  a, c, b, chi, eta, omb, qout, p0, p3, p1, w0, w3, w1
Equations multiplied by Omega = e^a. We record, for each equation, the coefficients of
d_u, d_v, d_th of every unknown, and check symmetry and (2.8)."""
import sympy as sp
phi = sp.symbols('chib etab om qin P0 P4 P1 W0 W4 W1')
psi = sp.symbols('a c b chi eta omb qout p0 p3 p1 w0 w3 w1')
f = list(phi) + list(psi)
N = len(f); nphi = len(phi)
idx = {s.name: i for i, s in enumerate(f)}
a, c, b = sp.symbols('a c b')
k = sp.exp(a - c)  # Omega e1 = e^{a-c} d_th
Au = sp.zeros(N); Av = sp.zeros(N); At = sp.zeros(N)
# phi block: (d_u + b d_th) X - k d_th Y ...
for s in phi:
    i = idx[s.name]; Au[i, i] = 1; At[i, i] = b
couple_phi = {'P4': 'p1', 'P1': 'p3', 'W4': 'w1', 'W1': 'w3'}   # e3(P4) - e1(p1), e3(P1) - e1(p3)
for X, Y in couple_phi.items():
    At[idx[X], idx[Y]] = -k
for s in psi:
    i = idx[s.name]; Av[i, i] = 1
couple_psi = {'p3': 'P1', 'p1': 'P4', 'w3': 'W1', 'w1': 'W4'}   # e4(p3) - e1(P1), e4(p1) - e1(P4)
for X, Y in couple_psi.items():
    At[idx[X], idx[Y]] = -k
print('symmetric:', Au == Au.T, Av == Av.T, At == At.T)
print('Au phi-phi = I, other blocks 0:', Au[:nphi, :nphi] == sp.eye(nphi), Au[nphi:, :].is_zero_matrix, Au[:, nphi:].is_zero_matrix)
print('Av psi-psi = I, other blocks 0:', Av[nphi:, nphi:] == sp.eye(N - nphi), Av[:nphi, :].is_zero_matrix, Av[:, :nphi].is_zero_matrix)
print('At psi-psi block zero:', At[nphi:, nphi:].is_zero_matrix)
Q = At[:nphi, nphi:]
print('nonzero entries of Q:', [(f[i].name, f[nphi + j].name, Q[i, j]) for i in range(nphi) for j in range(N - nphi) if Q[i, j] != 0])
# operator norm of Q: Q^T Q
print('Q Q^T =', sp.simplify(Q*Q.T).applyfunc(sp.simplify) == sp.diag(*([0]*4 + [0] + [k**2, k**2, 0, k**2, k**2])))
