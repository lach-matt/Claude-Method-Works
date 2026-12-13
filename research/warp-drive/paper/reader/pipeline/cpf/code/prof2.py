"""memory by stage of cpfp.side_F (VmHWM after each stage): usage prof2.py SEED t,s,x K MMAX NC"""
import sys, os, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpfp, cpf, cpl, tmk as TK, cells as CL, che as CH
TK.set_order(3)
def hwm():
    d = {l.split(':')[0]: int(l.split()[1]) for l in open('/proc/self/status') if l.startswith(('VmHWM', 'VmRSS'))}
    return (d['VmHWM'] // 1024, d['VmRSS'] // 1024)
seed = int(sys.argv[1]); c = np.array([float(v) for v in sys.argv[2].split(',')]); k = float(sys.argv[3]); mm = int(sys.argv[4]); nc = int(sys.argv[5])
bx = np.array([[[ci - 2.0 ** -k + 2.0 ** (1 - k) * j * (d == 0), ci + 2.0 ** -k + 2.0 ** (1 - k) * j * (d == 0)] for d, ci in enumerate(c)] for j in range(nc)])
bg = CL.Background(seed)
log = []
log.append(('start', hwm()))
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, 'A', max(5, mm + 3)); log.append(('jets', hwm()))
C = CH.Chart(F, Ut, Xt, max(5, mm + 3), side='A'); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0); log.append(('frame', hwm()))
R90 = cpf.recovery(C, V0, Fm, cof, nX2, rho); log.append(('rec', hwm()))
WS = cpfp.WordSet(mm + 1); B0 = cpfp.Background0(C, V0, Fm); log.append(('bg0', hwm()))
h, Dh, DDh = cpfp.word_inputs(C, V0, Fm, B0, WS); log.append(('inputs', hwm()))
ops = cpfp.algebra(WS, h, Dh, DDh, B0, V0.nc); log.append(('algebra', hwm()))
del h, Dh, DDh
vals = cpfp.point_vals(WS, ops); log.append(('vals', hwm()))
del ops
for m in range(mm + 1):
    cpf.family_bounds(vals, R90, m, V0.nc); log.append(('fam%d' % m, hwm()))
print(json.dumps(log))
