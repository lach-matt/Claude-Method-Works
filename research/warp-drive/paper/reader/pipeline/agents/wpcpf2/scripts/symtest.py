"""WP-CPF2: the fast route against the frozen one on one provisional cell per chart side.
  1. the word inputs h, Dh, DDh: frozen (every word, cpfp.word_inputs) against the canonical words read through sgather
     (the reflection identity (R)), and the lane form of dense012 against cpfp.dense012 (bitwise?);
  2. the compact values of every word (Pv, av, Bv, QY): midpoints and radii;
  3. the upper ends of cell_F.
usage: symtest.py MMAX OUT.json [lanes|nolanes]"""
import sys, os, json, time
import numpy as np
CODE = os.environ.get('WPCPF2_CODE', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code'))
sys.path.insert(0, CODE)
import memguard
import cpfp, cpfq, cpl, cpf, tmk as TK, che as CH, cells as CL
TK.set_order(3)
mmax = int(sys.argv[1]); out = sys.argv[2]; lanes = not (len(sys.argv) > 3 and sys.argv[3] == 'nolanes')
res = {}


def cmpT(a, b):
    """max |mid diff| / scale and max rad ratio between two TMK arrays of one shape"""
    sc = max(np.abs(a.c[0]).max(), 1e-300)
    dm = np.abs(a.c - b.c).max() / sc
    ra = np.broadcast_to(a.rad, a.shape); rb = np.broadcast_to(b.rad, b.shape)
    rr = float(np.max(ra / np.maximum(rb, 1e-300))) if rb.any() else (0.0 if not ra.any() else np.inf)
    rr2 = float(np.max(rb / np.maximum(ra, 1e-300))) if ra.any() else (0.0 if not rb.any() else np.inf)
    return float(dm), rr, rr2, bool(np.array_equal(a.c, b.c) and np.array_equal(ra, rb))


for side, c in (('A', (-0.0625, -0.3125, -0.5)), ('B', (-0.0625, -0.3125, 0.5))):
    k = 8
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c], [[ci - 2.0 ** -(k + 1), ci + 2.0 ** -(k + 1)] for ci in c]])
    bg = CL.Background(1)
    N = max(5, mmax + 3)
    F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, side, N)
    C = CH.Chart(F, Ut, Xt, N, side=side); V0 = cpl.P0(C, rho)
    Fm, cof, g, nX2 = cpl.frame(C, V0)
    B0 = cpfp.Background0(C, V0, Fm)
    WS = cpfp.WordSet(mmax + 1)
    PL = cpfq.Plan(mmax + 1)
    t0 = time.process_time(); hF, DhF, DDhF = cpfp.word_inputs(C, V0, Fm, B0, WS); t1 = time.process_time()
    hC, DhC, DDhC = cpfq.word_inputs_q(C, V0, Fm, B0, PL, lanes=lanes); t2 = time.process_time()
    r = {'ncan': PL.ncan, 'nwords': WS.n, 'cpu_inputs_frozen': t1 - t0, 'cpu_inputs_q': t2 - t1}
    for nm, A, Bc, rr in (('h', hF, hC, 2), ('Dh', DhF, DhC, 3), ('DDh', DDhF, DDhC, 4)):
        Bf = cpfq.fill(Bc, PL, rr)
        r[nm + '_all'] = cmpT(A, Bf)
        r[nm + '_canonical'] = cmpT(A[PL.can], Bc)
    # a control: the reflection with the wrong frame index (f1 instead of f2) must disagree
    sg = PL.sg.copy(); PL.sg[:, 2] = PL.sg[:, 3]; PL.sg[:, 3] = 1.0
    r['control_wrong_index'] = cmpT(DhF, cpfq.fill(DhC, PL, 3))
    PL.sg[...] = sg
    # dense012 lanes against cpfp.dense012, one batch of words
    Wd = cpfq.LT.Words(C)
    Ts = [Wd.get('P', WS.words[i][-1], tuple(WS.words[i][:-1])) for i in PL.can[1:]]
    a0 = time.process_time(); L0, L1, L2 = cpfq.dense012_lanes(C, V0, Ts, V0.nc); a1 = time.process_time()
    hs = [cpfp.dense012(C, V0, T) for T in Ts]; a2 = time.process_time()
    for j, Lx in enumerate((L0, L1, L2)):
        r['dense_lanes_%d' % j] = cmpT(cpl.tstack([x[j] for x in hs], 0), Lx)
    r['cpu_dense_lanes'] = a1 - a0; r['cpu_dense_frozen'] = a2 - a1
    # compact values of every word
    t0 = time.process_time(); vF = cpfp.point_words(C, V0, Fm, mmax); t1 = time.process_time()
    vQ = cpfq.point_words_q(C, V0, Fm, mmax, lanes=lanes); t2 = time.process_time()
    worst = [0.0, 0.0, 0.0]; nbit = 0
    for key in vF:
        for a_, b_ in zip(vF[key], vQ[key]):
            d = cmpT(a_, b_)
            worst = [max(worst[0], d[0]), max(worst[1], d[1]), max(worst[2], d[2])]; nbit += d[3]
    r['vals_worst'] = worst; r['vals_bitwise'] = nbit; r['vals_n'] = 4 * len(vF)
    r['cpu_words_frozen'] = t1 - t0; r['cpu_words_q'] = t2 - t1
    # upper ends
    t0 = time.process_time(); UF = cpfp.cell_F(bg, bx, mmax=mmax, batch=2); t1 = time.process_time()
    UQ = cpfq.cell_F(bg, bx, mmax=mmax, batch=2, lanes=lanes); t2 = time.process_time()
    r['upper'] = {q: [float(UF[q][i]) for i in range(2)] + [float(UQ[q][i]) for i in range(2)] for q in UF}
    r['upper_maxrel'] = max(abs(UQ[q][i] / UF[q][i] - 1) for q in UF for i in range(2))
    r['cpu_cell_frozen'] = t1 - t0; r['cpu_cell_q'] = t2 - t1
    res[side] = r
    print(side, json.dumps({k: v for k, v in r.items() if k != 'upper'}), flush=True)
json.dump(res, open(out, 'w'), indent=1)
