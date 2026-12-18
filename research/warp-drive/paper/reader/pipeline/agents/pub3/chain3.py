"""Exact evaluation of the chain of prop:uc-dependence (chapter 71), with T_s = max(T_11, T_12)."""
from fractions import Fraction as F
import math
D1_LO = F("3.333330462964850822194855e-7")   # lower bound for d1 (lem:is-offsets (b))
EPS_UPS = F("1.4619e-10"); DHAT = F("1.46214e-10"); DBAR = F("1.94137057e-8"); TH = F(999, 1000)
ILEV = 16*1470302 + 3 + 3*3000004 + 5*6847261001
assert ILEV == 34268829852
def chain(eK, eP, NL, kb0=3, Js=15000015, ls=50, De=None, Ts_max=True):
    r = {}
    db0 = TH*TH*eK; dt0 = TH*EPS_UPS
    r['db0'] = db0; r['dt0'] = dt0
    Llt = math.floor(1/db0); Lgt = math.floor((1+eK)/db0) + 1; Rb = Llt + 2
    Jp = (Js+1)*(ls+1)
    assert (Jp*NL*(NL+1)) % 2 == 0
    Ni = (kb0+1)*NL + Jp*NL*(NL+1)//2
    kmax = kb0 + Jp*NL
    dphi = 62*NL + 2
    Clev = 2*Ni + NL + 529
    Ibase = 935*Rb + 466 + 23524832*(Rb+3)
    assert Ibase == 469*Rb + 466*(Rb+1) + 16*1470302*(Rb+3)
    X12 = 4*kmax + 24
    Rbase = 22097 + Ibase
    T11 = Rbase + 22 + Clev + ILEV
    assert T11 == 20183 + 1914 + Ibase + 22 + Clev + ILEV
    T12 = Clev + ILEV + X12
    Ts = max(T11, T12) if Ts_max else T12
    Cst = 6*Ni + 3*NL + 3*ILEV + 8*kmax + Ibase + dphi + (NL+2)*(dphi+30) + 45862
    c0 = 20183 + 1914 + T11 + 2*T12 + 11 + dphi + (NL+2)*(dphi+30)
    assert c0 == Cst, (c0, Cst)
    inv_d1 = 1/D1_LO
    F1 = 3*((1+db0/2)**2 + (1+eK+db0/2)**2)/(2*db0*dt0) + 3*(3+2*eK)/db0 + 6 + 4/dt0 + 8 \
         + 3*((1+eK)/db0 + 1)*((1+eP)*inv_d1 + 2) + 16*(F("0.4901")*inv_d1 + 1)*((3+eK)/db0 + 5)
    if De is None: De = F1
    assert De >= F1
    Dacc = De + 497*Llt + Lgt*Clev + 935*Rb + 466 + Cst
    Dstar = Ts + 14
    Dps = Ts + 18 + 20565308337*Llt + (Clev + ILEV - 9)*Lgt + 2*Rbase
    DNM = Dacc + Dps + dphi
    Db = Dacc + Dstar + dphi
    r.update(Llt=Llt, Lgt=Lgt, Rb=Rb, Jp=Jp, Ni=Ni, kmax=kmax, dphi=dphi, Clev=Clev, Ibase=Ibase, X12=X12,
             Rbase=Rbase, T11=T11, T12=T12, Ts=Ts, Cst=Cst, F1=F1, De=De, Dacc=Dacc, Dstar=Dstar, Dps=Dps,
             DNM=DNM, Db=Db, NNM=21*DNM+6, K=22*DNM+345, Kb=22*Db+345, khat0=20602+466*Rb,
             cond=(X12 > Ibase + 22119))
    r['R3'] = 3*(1 - 3*eK - 2*DHAT - DBAR)/(eK*DHAT)
    return r
