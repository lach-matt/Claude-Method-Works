# SCOPE-H: shape test of the SH_SM and Y2 blocks of levelJ.py with dummy arrays (seconds; no physics)
import numpy as np, math, os, textwrap
L = open('levelJ.py').read().split('\n')
def block(start_pat, end_pat):
    i = next(k for k, l in enumerate(L) if start_pat in l); j = next(k for k in range(i + 1, len(L)) if end_pat in L[k])
    return textwrap.dedent('\n'.join(L[i:j]))
b1 = block("if SH_SM:                                                        # SCOPE-H: the S_M levers", "d['CSN'] = {}")
b2 = block("if SH_SM and SH_SMR:                                                     # SCOPE-H: Y_2", "wS = Om_t * mt * kk2t")
sh = (24, 37, 15); n = int(np.prod(sh)); r = np.random.default_rng(0)
fl = lambda: r.uniform(0.5, 2, n); pf = lambda: r.uniform(0.5, 2, sh[0])
ns = dict(np=np, math=math, os=os, sh=sh, SH_SM=True, SH_SMR=True, SH_YCOL=True, SH_EX1=os.environ.get('T_EX1','0')=='1', SH_UGS=np.exp(np.linspace(math.log(0.01), math.log(1e5), 97)),
          SH_STAT={}, d=dict(X1u=pf(), Y1u=pf(), X2u=pf(), Y1pu=pf()), kk2t=pf(), k2p_=fl(), kmu_=fl(), FQ=dict(px3=pf(), px4h=pf()), w1t=pf(), w2t=pf(),
          lG=fl(), lJG=fl(), sq=0.003, F4=dict(v6R3=r.uniform(0, 1, sh), v4R3=r.uniform(0, 1, sh)), Ddg=fl(), P21LG=0.0, c=fl(), dgam=fl(), x=0.05, XD=0.05,
          R22={1e-5: 0.0033}, mu=1e-5, P21NL=1.0, k1m={2: (fl() if os.environ.get('T_EX1','0')=='1' else 2.0)}, SD_G1=1.0, KSK=fl(), R22F=lambda m: 1.0, HMAX=1e-3, SD_LZ=1.0, DZP=fl(), RS=fl(), FA=1.0,
          SQ=math.sqrt, ALM2={1e-5: 1.0}, SD_LEAD=1.0, SD_KDIR=fl(), l2=pf(), sig_x=pf(), PATT={1e-5: {}}, Y2=pf(), k0u_=fl(), SD_KG=(1.03 if os.environ.get('T_EX1','0')=='1' else fl()), SH_Y2O=None)
exec(b1, ns); exec(b2, ns)
print('ok', ns['PATT'][1e-5]['shsm']['Y1'], ns['SH_STAT']['Y2'], ns['d']['X2u'].shape, ns['Y2'].shape)
