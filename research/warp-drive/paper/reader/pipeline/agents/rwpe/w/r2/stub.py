"""WPE R2: the FLOAT stub of the rate test's inputs, from the evaluator's dump (ev/levelM_wpe.py, WPE_DUMP=1), through
provider.GridFloatProvider (SLAB-G 2.4, R-SLAB-G's code_fix copy in wpe/lib).  Names (the handover list of WP-D):
  B_k_l (0 <= k <= l <= 3)  entries of the level-zero bulk matrix B = 2 Om^2 (b_kl) (def:tl5-hf-blocks)     [upper bounds]
  Eo_k, Ei_k (k = 0..3)     the diagonals of E_o = diag(c Om^2, 0, c Om^2, 2 Om^2 zb), E_i = diag(0, Om^2, Om^2, 2 Om^2 z) [lower]
  sqcO3                     sqrt(c) Om^3                                                                    [upper]
  M_m_k (k = 0, 1, 2)       M_(m,+), M_(m,-), M_(m,par) of def:tl5-hfxi-terms (M_(m,0) = 0)                [upper]
  FD_m, FY_m                F^D_m and F^Y_m of lem:tl5-hfxi-couplings (c) (or F_m_k, k = 0..3, directly)    [upper]
  H_m                       H_m                                                                             [upper]
for m = 0..N-1 (N = 4).  Here every value is the evaluator's float at its node (mv, P2 + P1, P3 + P0, Q11 of couplings()),
interpolated multilinearly by the stub: FLOAT, not a bound."""
import sys, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpe/w/lib')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpe/w/m')
from provider import GridFloatProvider
from phi import PLRate
from wpelib import load, CASES

MU_EXACT = {'1A': Fr(1, 10 ** 5), '2A': Fr(3, 10 ** 5), '1S': Fr(1, 10 ** 6), '2S': Fr(3, 10 ** 6)}
USTAR = {'1A': Fr(-2), '2A': Fr(-2), '1S': Fr(-11, 10), '2S': Fr(-11, 10)}


def arrays_from(Z, gam=1.0, plant=None):
    N = Z['C'].shape[0] - 1
    A = {}
    for k in range(4):
        for l in range(k, 4):
            A['B_%d_%d' % (k, l)] = Z['B4'][:, k, l]
        A['Eo_%d' % k] = Z['Eo4'][:, k]; A['Ei_%d' % k] = Z['Ei4'][:, k]
    A['sqcO3'] = np.sqrt(Z['c']) * Z['O2'] ** 1.5
    for m in range(N):
        for k in range(3):
            A['M_%d_%d' % (m, k)] = gam * Z['mv_%d' % m][:, k]
        A['FD_%d' % m] = gam * (Z['P2_%d' % m] + Z['P1_%d' % m]); A['FY_%d' % m] = gam * (Z['P3_%d' % m] + Z['P0_%d' % m])
        A['H_%d' % m] = Z['Q11_%d' % m]
    if plant is not None:
        plant(A)
    return A


def provider(case, rates='evaluator', gam=1.0, leaf='nodes', plant=None, rate_plant=None):
    """rates: 'evaluator' (the RATES of the chosen pair, on u- and v-nodes, read as PL functions of tau),
    or (uu, a_o, vv, a_i) arrays (e.g. the R1 tau-rates)"""
    Z = load(case)
    if isinstance(rates, str):
        uu, ao, vv, ai = Z['uu'], Z['a_o'], Z['vv'], Z['a_i']
    else:
        uu, ao, vv, ai = rates
    if rate_plant is not None:
        ao, ai = rate_plant(np.array(ao, float), np.array(ai, float))
    R = (PLRate(uu, ao, -10), PLRate(vv, ai, 0.5))
    P = GridFloatProvider(Z['uu'], Z['vv'], arrays_from(Z, gam, plant), {}, R, label='FLOAT', leaf=leaf)
    return P, Z
