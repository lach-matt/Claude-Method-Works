"""slabs placed by the weight: uniform against equal mass of (mix/L + (1 - mix) e^(Phi/2)/Z), same K; slack against T"""
import sys, json, math, time, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs, HALF
dump, valjson = sys.argv[1], sys.argv[2]; K = int(sys.argv[3]); mixes = [float(a) for a in sys.argv[4:]] or [1.0, 0.5, 0.2]
o = json.load(open(valjson)); T = o['T']['tau']
D = V.load(dump); st = V.setup(D)
us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
lmu = -1.5 * math.log10(st['mu'])


def dens(rate, lo, hi, mix):
    L = hi - lo
    def ld(x):
        e = 0.5 * V.phi_float(rate, x); e = e - e.max()
        w = np.exp(e); w = w / np.trapezoid(w, x)
        return np.log(mix / L + (1 - mix) * w)
    return ld


for mix in mixes:
    t0 = time.time()
    A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
    S1 = Slabs.by_density(-10, us_fr, K, dens(st['ro'], -10.0, us_f, mix)); S2 = Slabs.by_density(HALF, Fr(7, 2), K, dens(st['ri'], 0.5, 3.5, mix))
    rf = IG.S_F(A, S1, S2); t1 = time.time()
    rm = IG.S_M(A, S1); t2 = time.time()
    print('mix %.2f K %d: SF_o-T %+.4f SF_i-T %+.4f SM_A-T %+.4f SM_B-T %+.4f  min/max slab width I %.4f/%.4f  tSF %.1f tSM %.1f cells %d' % (
        mix, K, math.log10(rf['o']) + lmu - T['SF_o'], math.log10(rf['i']) + lmu - T['SF_i'], math.log10(rm['A']) + lmu - T['SM_A'],
        math.log10(rm['B']) + lmu - T['SM_B'], float(min(S1.w)), float(max(S1.w)), t1 - t0, t2 - t1, len(A.C)), flush=True)
