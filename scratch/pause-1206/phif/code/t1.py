import sys, time, numpy as np
sys.path.insert(0, '.')
import phic as PH, cells as CL
bg = CL.Background(1)
import math
# a cell: xi near element (2,2)? u ~ -2.5 -> xi = asinh(-1.5*500)
u = -2.5; xi = math.asinh((u + 1) / CL.CHART.a); t = PH.xi_to_t(xi); s = PH.v_to_s(2.26)
g = 2.0 ** -24; h = 2.0 ** -6
t0 = round(t / g) * g; s0 = round(s / g) * g
cells = np.array([[[t0, t0 + h], [s0, s0 + h], [-0.25, -0.125]], [[t0, t0 + h], [s0, s0 + h], [0.125, 0.25]]])
K = int(sys.argv[1]) if len(sys.argv) > 1 else 2
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['A']['h'][1], PH.HV[1], 1.0, K, 0, K=3)
print('time', time.time() - T0, tm)
for k in out:
    print(k, 'Gmax', out[k]['Gmax'], 'arg', out[k]['Garg'], 'Gw', out[k]['Gw'])
