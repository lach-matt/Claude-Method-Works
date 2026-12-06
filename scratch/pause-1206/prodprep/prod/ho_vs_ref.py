#!/usr/bin/env python3
"""Segment 0 of (1, D_A) against the quad-double reference on the same line (PROD-PREP; I-RULE's plan, "agreement with
the quad-double reference to ~1e-40 where it covers").  The rule's hand-off after segment 0 lies at xi^(16) =
xi0 + (16/32)(xi_e - xi0), which is the reference's column-15 line xi_15 = xi0 + (15/30)(xi_e - xi0) of its 30-column
grid (the same rows of height 3.0855/30).  The reference line is an npz written by solver/ckptline.py (G (30, 4, nv, NXr,
4): row, field R, m, n, W, v-node, x-node, quad-double parts; v: node strings per row).
The rule's values (integers 2^320 G at its v-nodes, Radau of degree p_v in row 0 and Lobatto otherwise, and its x-nodes
cos(pi k/M)) are carried to the reference's nodes exactly up to 2^-450: in x by the Chebyshev series of degree M
(c = C^(x,M) L, evaluated at cos(pi k'/M_r)), in v by the row's Lagrange basis; all in ball arithmetic (python-flint,
450 bits), integers at the end.  Prints, per field, max |rule - reference| absolute and relative to max |G|, and where.
usage: ho_vs_ref.py HANDOFF_00.bin LINE.npz [--rows J0:J1]
       ho_vs_ref.py --selftest LINE.npz   (writes a synthetic hand-off from the reference itself, at the rule's nodes, and
                                           checks that the transfer returns the reference: differences ~1e-90 expected)"""
import sys, os, hashlib, numpy as np
from fractions import Fraction as Fr
import flint
from flint import arb, arb_mat, fmpq
flint.ctx.prec = 450
PV, M, NR = 39, 184, 30
DV = Fr(2057, 20000)                                  # (v_e - 1/2)/30 with v_e = 7171/2000

def fr2arb(q): return arb(fmpq(q.numerator, q.denominator))

def rule_tau(row0):                                   # def:appc-nodes: Radau tau_j = c(2(p - j), 2p + 1), Lobatto -c(j, p)
    if row0: return [arb(2 * (PV - j)) / (2 * PV + 1) for j in range(PV + 1)], True
    return [arb(j) / PV for j in range(PV + 1)], False

def tau_values(row0):
    t, rad = rule_tau(row0)
    return [x.cos_pi() if rad else -(x.cos_pi()) for x in t]

def lagrange_rows(nodes, pts):                        # matrix L[p][j] = l_j(pts[p]) on the given nodes (balls)
    n = len(nodes); w = []
    for j in range(n):
        d = arb(1)
        for i in range(n):
            if i != j: d *= nodes[j] - nodes[i]
        w.append(1 / d)
    out = []
    for x in pts:
        row = []
        for j in range(n):
            prod = w[j]
            for i in range(n):
                if i != j: prod *= x - nodes[i]
            row.append(prod)
        out.append(row)
    return out

def x_resampler(Mfrom, Mto):                          # R[k][k'] = sum_n Chat_nk T_n(cos(pi k'/Mto))
    om = lambda q, N: arb(1) / 2 if q in (0, N) else arb(1)
    C = arb_mat(Mfrom + 1, Mfrom + 1)
    for nn in range(Mfrom + 1):
        for k in range(Mfrom + 1):
            C[nn, k] = 2 * om(nn, Mfrom) * om(k, Mfrom) * (arb(nn * k) / Mfrom).cos_pi() / Mfrom
    E = arb_mat(Mfrom + 1, Mto + 1)
    for nn in range(Mfrom + 1):
        for kk in range(Mto + 1):
            E[nn, kk] = (arb(nn * kk) / Mto).cos_pi()
    return C.transpose() * E                          # (Mfrom+1) x (Mto+1)

def read_handoff(fn):
    data = open(fn, 'rb').read(); nl = data.index(b'\n', 8); h = data[8:nl].decode().split(); h = dict(zip(h[0::2], h[1::2]))
    nr, nB, NX = int(h['nr']), int(h['pv']) + 1, int(h['M']) + 1; pos = nl + 1; vals = []
    for q in range(nr * 4 * nB * NX):
        b = data[pos]; ln = b & 0x7f; m = int.from_bytes(data[pos + 1:pos + 1 + ln], 'little'); vals.append(-m if b & 0x80 else m); pos += 1 + ln
    return np.array(vals, dtype=object).reshape(nr, 4, nB, NX), h

def ref_exact(G):                                     # quad-double parts summed exactly, as integers 2^400 G
    return [[[[sum(int(Fr(float(p)) * 2 ** 400) for p in G[j, f, b, k]) for k in range(G.shape[3])]
              for b in range(G.shape[2])] for f in range(4)] for j in range(G.shape[0])]

def transfer(A, j, vref, Rx):
    """rule values A (nB x NX ints, 2^320 G) of row j -> balls at the reference's v-nodes (vref strings) and x-nodes"""
    nodes = tau_values(j == 0)
    v0 = Fr(1, 2) + j * DV; hv = DV / 2
    pts = [(arb(str(s)) - arb(v0.numerator) / v0.denominator) / (arb(hv.numerator) / hv.denominator) - 1 for s in vref]
    Lv = arb_mat(lagrange_rows(nodes, pts))
    Am = arb_mat([[arb(int(a)) / 2 ** 320 for a in row] for row in A])
    return Lv * Am * Rx

def main():
    a = sys.argv[1:]
    if a[0] == '--selftest':
        d = np.load(a[1]); G = d['G']; V = d['v']
        nr = 2; Mr = G.shape[3] - 1
        Rback = x_resampler(Mr, M)                    # reference x -> rule x (degree Mr series at the rule's nodes)
        A = np.zeros((nr, 4, PV + 1, M + 1), dtype=object)
        for j in range(nr):
            nodes_ref = [arb(str(s)) for s in V[j]]
            v0 = Fr(1, 2) + j * DV; hv = DV / 2
            vrule = [arb(v0.numerator) / v0.denominator + (arb(hv.numerator) / hv.denominator) * (t + 1) for t in tau_values(j == 0)]
            Lv = arb_mat(lagrange_rows(nodes_ref, vrule))
            for f in range(4):
                Rm = arb_mat([[fr2arb(sum(Fr(float(p)) for p in G[j, f, b, k])) for k in range(Mr + 1)] for b in range(G.shape[2])])
                X = Lv * Rm * Rback
                for b in range(PV + 1):
                    for k in range(M + 1):
                        A[j, f, b, k] = int((X[b, k] * 2 ** 320).mid().floor().unique_fmpz())
        rel = 0
        ref = ref_exact(G[:nr])
        Rx = x_resampler(M, Mr)
        for j in range(nr):
            for f in range(4):
                Y = transfer(A[j, f], j, V[j], Rx)
                for b in range(G.shape[2]):
                    for k in range(Mr + 1):
                        dif = abs(int((Y[b, k] * 2 ** 400).mid().floor().unique_fmpz()) - ref[j][f][b][k]) / 2 ** 400
                        rel = max(rel, dif)
        print('selftest: round trip reference -> rule nodes -> reference, rows 0-%d: max |difference| %.2e (expected ~1e-90)' % (nr - 1, rel))
        return 0 if rel < 1e-80 else 1
    A, h = read_handoff(a[0]); d = np.load(a[1]); G = d['G']; V = d['v']; Mr = G.shape[3] - 1
    j0, j1 = 0, A.shape[0]
    if '--rows' in a: j0, j1 = (int(q) for q in a[a.index('--rows') + 1].split(':'))
    Rx = x_resampler(int(h['M']), Mr); worst = {F: (0.0, None, 0.0) for F in 'RmnW'}
    for j in range(j0, j1):
        for f, F in enumerate('RmnW'):
            Y = transfer(A[j, f], j, V[j], Rx)
            for b in range(G.shape[2]):
                for k in range(Mr + 1):
                    r = sum(Fr(float(p)) for p in G[j, f, b, k])
                    y = Fr(int((Y[b, k] * 2 ** 450).mid().floor().unique_fmpz()), 2 ** 450)
                    dif = abs(float(y - r)); mx = max(worst[F][2], abs(float(r)))
                    if dif > worst[F][0]: worst[F] = (dif, (j, b, k), mx)
                    else: worst[F] = (worst[F][0], worst[F][1], mx)
    for F in 'RmnW':
        dif, w, mx = worst[F]
        print('field %s: max |rule - reference| = %.2e at (row, ref v-node, ref x-node) = %s; max |G| %.2e; relative %.2e' % (F, dif, w, mx, dif / mx if mx else 0))
    return 0

if __name__ == '__main__':
    sys.exit(main())
