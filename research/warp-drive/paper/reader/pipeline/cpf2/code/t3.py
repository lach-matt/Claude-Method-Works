"""point route against the recursion route: compact values of every complex word, and F values (centres or TMK)"""
import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpf, cpfp, cpl, tmk as TK, cells as CL, che as CH
TK.set_order(int(os.environ.get('CPF_K', '3')))
seed = int(sys.argv[1]); c = np.array([float(v) for v in sys.argv[2].split(',')]); ks = [int(k) for k in sys.argv[3].split(',')]
mm = int(sys.argv[4]); mode = sys.argv[5]
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for k in ks])
bg = CL.Background(seed)
side = 'A' if bx[0, 2, 1] <= 0 else 'B'
N = max(5, mm + 3)
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, side, N)
C = CH.Chart(F, Ut, Xt, N, side=side); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
out = {}
if mode in ('cmp', 'both'):
    t0 = time.process_time(); tw = {}
    vp = cpfp.point_words(C, V0, Fm, mm, tw); tp = time.process_time() - t0
    t0 = time.process_time(); vr = cpf.all_words(C, V0, Fm, cof, mm); trr = time.process_time() - t0
    worst = {}
    for key in vr:
        for nm, a, b in zip(('P', 'a', 'B', 'QY'), vr[key], vp[key]):
            d = np.abs(a.c[0] - b.c[0]).max(); sc = max(np.abs(a.c[0]).max(), 1e-300)
            ov = np.all((a.upper() >= b.lower() - 1e-300) & (b.upper() >= a.lower() - 1e-300))
            w = worst.get(nm, (0, 0, True))
            worst[nm] = (max(w[0], d), max(w[1], d / sc), w[2] and bool(ov))
    out['cmp'] = {k: [float(v[0]), float(v[1]), v[2]] for k, v in worst.items()}
    out['cpu_point'] = tp; out['cpu_rec'] = trr; out['tw'] = tw; out['nwords'] = len(vr)
print(json.dumps(out))
print('VmHWM', [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0])
