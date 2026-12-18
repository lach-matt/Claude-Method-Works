"""G0o: patch the G0n tail (thm:tl5-hfu / thm:tl5-hfp) into thm:tl5-hfd (P-GRD12, 59f30503): one leaf constant C_(E,0)(y)
for every rank, and the products of type D summed over the words in S_F (K^D, K^D_rho, K^D_0).
G0O_D=0 / G0O_W=0 switch the two changes off. Each replacement must match exactly once."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0n/levelU_tail.py').read()
R = []
def rep(old, new):
    assert src.count(old) == 1, (src.count(old), old[:90])
    R.append((old, new))

rep("""    CSH = {r_: ceq.C2(r_, 1.0, 1.0, 80000) for r_ in (2, 3, 4)}""",
    """    DON = PON and os.environ.get('G0O_D', '1') == '1'             # lem:tl5-hfd-leaf: C_(E,0)(y) for every rank
    DWS = PON and os.environ.get('G0O_W', '1') == '1'             # lem:tl5-hfd-words: the type-D monomials summed over the words
    RK = (lambda r_: 0) if DON else (lambda r_: r_)
    CSH = {r_: ceq.C2(RK(r_), 1.0, 1.0, 80000) for r_ in (2, 3, 4)}""")
rep("""            QY[(mu_, s_)] = (math.sqrt(ceq.C2(2, y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(3, y0_, y1_, 80000) / CSH[3]),
                             math.sqrt(ceq.C2(4, y0_, y1_, 80000) / CSH[4]))""",
    """            QY[(mu_, s_)] = (math.sqrt(ceq.C2(RK(2), y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(RK(3), y0_, y1_, 80000) / CSH[3]),
                             math.sqrt(ceq.C2(RK(4), y0_, y1_, 80000) / CSH[4]))""")
# the type-D counts, per sb (they depend on mu through lambda-hat^nat(mu) and (7 mu))
rep("""                if N == 4:
                    cMq1 = 480 + 96 * g1 * (SQ(5) + 0.25 + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)""",
    """                if N == 4:
                    cMq1 = 480 + 96 * g1 * (SQ(5) + 0.25 + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
                if DWS:
                    Bm7 = C2.Nat(Lk, LR, sb, 7 * mu)
                    cD = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                    cD7 = [16 * sum(m_ * Bm7.lh(c_[0]) * Bm7.lh(c_[1]) * 7 ** (min(c_[2], c_[3]) / 2) * (0 if (N == 4 and c_ == (0, 0, 2, 2)) else 1)
                                    for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                    aD = [sum(mu ** ((j - jj) / 2) * qq[j][jj] * cD7[jj] for jj in range(j + 1)) for j in range(N + 1)]
                    bDw = {'': [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)],
                           'nw': [sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] - cD[jj] + 1) for jj in range(j + 1)) for j in range(N + 1)]}
                    row.setdefault('cD', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = dict(
                        cD=[float(np.median(c_)) for c_ in cD], cD7=[float(np.median(c_)) for c_ in cD7], csm=[float(np.median(c_)) for c_ in csm])""")
rep("""                for gk, gx in GJ.items():
                    XA = {}
                    for x in XL:
                        dd = XC[x]
                        KK = np.maximum(2 * CSx * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(2 * C00x * dd['kA'], dd['CP0'] * kB)
                        e = dict(ao=f0 * dd['CP'] + f2o * gx * KK, ai=f1 * dd['CP'] + f2i * gx * KK,
                                 Rrho=mu ** -1.5 * integ(f0 * dd['CPr'] + f2o * gx * KKr, f1 * dd['CPr'] + f2i * gx * KKr),
                                 R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * gx * KK0, f1 * dd['CP0'] + f2i * gx * KK0))""",
    """                for gk, gx in GJ.items():
                    XA = {}
                    if DWS:
                        bD = bDw.get(gk, bDw[''])
                        KDf = lambda Cp, Kk: np.sqrt(sum((aD[j] * Cp + bD[j] * Kk) ** 2 for j in range(N + 1)))    # K^D (def:tl5-hfd-constants)
                        KDr = np.sqrt(sum((aD[j] + bD[j] * kB) ** 2 for j in range(N + 1)))                  # K^D_rho / C_(P,rho)
                    for x in XL:
                        dd = XC[x]
                        KK = np.maximum(2 * CSx * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(2 * C00x * dd['kA'], dd['CP0'] * kB)
                        if DWS:
                            KD = KDf(dd['CP'], KK); KD0 = KDf(dd['CP0'], KK0)
                            e = dict(ao=f0 * dd['CP'] + f2o * KD, ai=f1 * dd['CP'] + f2i * KD,
                                     Rrho=mu ** -1.5 * integ((f0 + f2o * KDr) * dd['CPr'], (f1 + f2i * KDr) * dd['CPr']),
                                     R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * KD0, f1 * dd['CP0'] + f2i * KD0))
                            if x == XD and gk == '' and mu in PATT:
                                PATT[mu].setdefault('KD_over_gK', {})['%g' % sb] = float(np.log10(KD.max() / (gx * KK).max()))
                        else:
                            e = dict(ao=f0 * dd['CP'] + f2o * gx * KK, ai=f1 * dd['CP'] + f2i * gx * KK,
                                     Rrho=mu ** -1.5 * integ(f0 * dd['CPr'] + f2o * gx * KKr, f1 * dd['CPr'] + f2i * gx * KKr),
                                     R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * gx * KK0, f1 * dd['CP0'] + f2i * gx * KK0))""")
rep("""                            Ao = f0 + f2o * gx * kB; Ai = f1 + f2i * gx * kB""",
    """                            Ao = f0 + f2o * (KDr if DWS else gx * kB); Ai = f1 + f2i * (KDr if DWS else gx * kB)""")
for o, n in R:
    src = src.replace(o, n)
open(B + 'g0o/levelO_tail.py', 'w').write(src)
print('patched', len(R))
