#!/usr/bin/env python3
"""Exact evaluation of the upper-bound chain of ch. 71 as a function of the inputs of the admissible choice.
Scratch only. Usage: python3 chain.py old|prov [epsK epsP NbarL kbar0 Jstar lstar]"""
from fractions import Fraction as F
import sys, math

def floor(x): return math.floor(x)
def ceil(x): return math.ceil(x)

# fixed data (lem:is-offsets (b), def:ec-point, lem:ec-gauge-gap)
D1_LO = F("3.333330462964850822194855e-7")      # lower bound for d1 (𝔡₁)
EPS_UPS = F("1.4619e-10")
LAM = F(15099, 10000)
DHAT = F("1.46214e-10")
DBAR = F("1.94137057e-8")
THETA = F(999, 1000)

def chain(epsK, epsP, NL, kb0, Js, ls, theta=THETA, split=True):
    r = {}
    dB0 = theta*theta*epsK; dT0 = theta*EPS_UPS
    u = 1/dB0; v = 1/dT0; w = 1/D1_LO
    r.update(dB0=dB0, dT0=dT0, u=u, v=v, w=w)
    Llt = floor(u)                       # levels in (2,3)
    Lgt = floor((1+epsK)*u) + 1          # levels in (3, alpha]
    Rb = floor(u) + 2                    # > N_b, N_b <= u + 1
    Kbar = floor((2+epsK)*u)             # K < (2+epsK)/dB0
    r.update(Llt=Llt, Lgt=Lgt, Rb=Rb, Kbar=Kbar)
    # first line of eq:ec-upper
    Tlt = (1+dB0/2)**2*u*v/2 + u
    Tgt = (1+epsK+dB0/2)**2*u*v/2 + 2*(1+epsK)*u + 2
    Ngt = (1+epsK)*u + 1
    T2 = Ngt*((1+epsP)*w + 2)
    W = (2-LAM)*w + 1
    Nsum = u + Ngt + (u+1) + 3
    win = 16*W*Nsum
    FL = 3*(Tlt+Tgt+T2) + 4*(v+2) + win
    r.update(Tlt=Tlt, Tgt=Tgt, T2=T2, W=W, win=win, FL=FL)
    # Fourier counts
    Jp = (Js+1)*(ls+1)
    Niota = (kb0+1)*NL + Jp*NL*(NL+1)//2
    assert (Jp*NL*(NL+1)) % 2 == 0
    kmax = kb0 + Jp*NL
    dPhi = 62*NL + 2
    Clev = 2*Niota + NL + 529
    r.update(Jp=Jp, Niota=Niota, kmax=kmax, dPhi=dPhi, Clev=Clev)
    Wint = 1470302
    A2 = 3000004
    A3 = 6847261001
    Ilev = 16*Wint + 3 + 3*A2 + 5*A3
    Ibase = 469*Rb + 466*(Rb+1) + 16*Wint*(Rb+3)
    X12 = 4*kmax + 24
    T11 = 20183 + 1914 + Ibase + 22 + Clev + Ilev
    T12 = Clev + Ilev + X12
    c0 = 2*20183 + 2*1914 + 33 + 3*Clev + 3*Ilev + 2*X12 + Ibase + dPhi + (NL+2)*(dPhi+30)
    c0b = 20183 + 1914 + T11 + 2*T12 + 11 + dPhi + (NL+2)*(dPhi+30)
    assert c0 == c0b
    r.update(Ilev=Ilev, Ibase=Ibase, X12=X12, T11=T11, T12=T12, c0=c0)
    Rbase = 20183 + 1914 + Ibase
    Dstar = T12 + 14
    r.update(Rbase=Rbase, Dstar=Dstar)
    return r

def show(name, x):
    if isinstance(x, F):
        print("%-8s %.15e" % (name, float(x)))
    else:
        print("%-8s %d  (%.10e)" % (name, x, float(x)))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "old"
    if mode == "old":
        r = chain(F("1.6416e-14"), F("1.64160217e-14"), 16747199999999, 3, 15000015, 50)
    else:
        r = chain(F("1.6747e-17"), F("1.67475e-17"), 910000000000000, 3, 15000015, 50)
    for k, x in r.items():
        show(k, x)

def finish(r, epsK, De):
    """De: decimal upper bound for the first line (checked > FL)."""
    assert De > r['FL'], (float(De), float(r['FL']))
    out = {}
    Cs = r['c0']
    Llt, Lgt, Rb, Kbar, Clev, Ilev, T12, Rbase, dPhi = (r[k] for k in
        ('Llt', 'Lgt', 'Rb', 'Kbar', 'Clev', 'Ilev', 'T12', 'Rbase', 'dPhi'))
    De = int(De) if De == int(De) else De
    Mc = 3*Llt + Lgt + 6
    out['Mc'] = Mc
    out['Dcrude'] = De + Mc*Cs
    out['Dflat'] = De + Kbar*Clev + 469*Rb + 466*(Rb+1) + Cs
    out['Dnat'] = De + 497*Llt + Lgt*Clev + 469*Rb + 466*(Rb+1) + Cs
    Alt = 2 + 497 + 23524832 + 20541783006
    out['Alt'] = Alt
    out['Dstar'] = T12 + 14
    out['Dpflat'] = T12 + 18 + Kbar*(Clev + Ilev - 9) + 2*Rbase
    out['Dpnat'] = T12 + 18 + Llt*Alt + Lgt*(Clev + Ilev - 9) + 2*Rbase
    for tag, D in (('flat', out['Dflat']), ('nat', out['Dnat'])):
        out['b'+tag] = D + out['Dstar'] + dPhi
        out['c'+tag] = D + (out['Dpflat'] if tag == 'flat' else out['Dpnat']) + dPhi
    # lower bound at the choice
    R = (1 - 3*epsK - 2*DHAT - DBAR)/(epsK*DHAT)
    out['3R'] = 3*R
    out['De/3R'] = De/(3*R)
    return out

def kstar(D):
    kb = 22*D + 340
    return 4*kb*kb + 48*kb + 109

if __name__ == "__main__" and len(sys.argv) > 2:
    pass
