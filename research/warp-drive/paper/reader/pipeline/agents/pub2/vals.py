#!/usr/bin/env python3
"""All values of the upper-bound chain at given inputs, exact, with the decimal bounds the texts print."""
from fractions import Fraction as F
import math, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pub2')
from chain import chain, D1_LO, DHAT, DBAR

SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")

def com(n):
    return f"{n:,}"

def _dec(x, sig, up):
    x = F(x)
    e = 0
    while x >= 10**(e+1): e += 1
    while x < 10**e: e -= 1
    scale = F(10)**(sig-1-e)
    m = x*scale
    k = math.floor(m)
    if up:
        k = k + 1                     # strictly above x
    else:
        if k == m: k -= 1             # strictly below x
    return k, e, sig

def dec(x, sig=6, up=True, style="dot"):
    k, e, sig = _dec(x, sig, up)
    s = str(k)
    mant = s[0] + ("." + s[1:] if len(s) > 1 else "")
    if len(s) > sig:      # carry, e.g. 9.99 -> 10.0
        mant = s[0] + "." + s[1:sig]; e += 1
    mant = mant.rstrip("0").rstrip(".") if "." in mant else mant
    if e == 0: return mant
    sep = "·10" if style == "dot" else " × 10"
    return mant + sep + str(e).translate(SUP)

def decval(x, sig=6, up=True):
    k, e, sig = _dec(x, sig, up)
    return F(k) * F(10)**(e - (sig-1))

def values(epsK, epsP, NL, kb0=3, Js=15000015, ls=50, De=None):
    r = chain(epsK, epsP, NL, kb0, Js, ls)
    v = {}
    u, dB0 = r['u'], r['dB0']
    v['EPSK'] = dec(epsK, 6, up=False) if False else None
    # exact decimal forms of the inputs
    def exact(x, style="dot"):
        x = F(x)
        for sig in range(1, 30):
            k, e, _ = _dec(x, sig, True)
            if F(k-1)*F(10)**(e-(sig-1)) == x:
                return dec(x - F(1, 10**40), sig, up=True, style=style)
        raise ValueError(x)
    v['EPSK'] = exact(epsK); v['EPSP'] = exact(epsP); v['DB0'] = exact(dB0)
    # Δβ_0 = A·10^-E with A integer
    E = 0
    while (dB0*10**E).denominator != 1: E += 1
    A = int(dB0*10**E)
    v['DB0A'] = com(A); v['DB0E'] = str(E).translate(SUP)
    Llt, Lgt, Rb = r['Llt'], r['Lgt'], r['Rb']
    assert A*Llt <= 10**E < A*(Llt+1)
    epsKE = epsK*10**E; assert epsKE.denominator == 1
    assert A*(Lgt-1) <= 10**E + int(epsKE) < A*Lgt
    v['LLT'] = com(Llt); v['LGT'] = com(Lgt); v['RB'] = com(Rb)
    v['LLTp1'] = com(Llt+1); v['LGTm1'] = com(Lgt-1)
    v['ALLT'] = com(A*Llt); v['ALLT1'] = com(A*(Llt+1))
    v['ALGT'] = com(A*(Lgt-1)); v['ALGT1'] = com(A*Lgt)
    v['TENE'] = "10" + str(E).translate(SUP)
    v['ONEPLUS'] = com(10**E + int(epsKE))
    v['KSUM'] = com(Llt+Lgt)
    v['KSUMx'] = dec(Llt+Lgt, 6)
    # decimals of prop:uc-explicit
    U8 = decval(u, 8); v['U8'] = dec(u, 8)
    assert dB0*U8 > 1
    Y8 = decval(u*r['v']/2, 8); v['Y8'] = dec(u*r['v']/2, 8)
    NX = decval(u+3, 6); v['NX'] = dec(u+3, 6)
    assert dB0 + dB0**2/4 < F(2, 10**17) and 2*epsK + dB0 + (epsK+dB0/2)**2 < F(6, 10**17)
    assert 2*(1+epsK)*u + 2 < F(13)*10**16 and u < 6*10**16
    TX = decval(max(Y8*(1+F(2, 10**17)) + 6*10**16, Y8*(1+F(6, 10**17)) + 13*10**16), 7)
    v['TX'] = dec(TX - F(1, 10**40), 7)
    assert TX > r['Tlt'] and TX > r['Tgt']
    T2X = decval(NX*F("3.000005e6"), 6); v['T2X'] = dec(NX*F("3.000005e6"), 6)
    assert T2X > r['T2']
    S3X = decval(3*NX + 3, 7); v['S3X'] = dec(3*NX + 3, 7)
    WINX = decval(16*F("1470302.27")*S3X, 6); v['WINX'] = dec(16*F("1470302.27")*S3X, 6)
    assert WINX > r['win']
    FLX = 3*(2*TX + T2X) + F("2.74e10") + WINX
    v['FL1'] = dec(3*(2*TX + T2X), 8)
    if De is None:
        De = decval(FLX, 6)
    assert De > FLX > r['FL']
    v['DE'] = dec(De - F(1, 10**40), 6); v['DEint'] = com(int(De))
    # Fourier counts
    v['NL'] = com(NL); v['NLx'] = dec(NL, 4); v['NLh'] = com((NL+1)//2) if (NL+1) % 2 == 0 else None
    v['NLp1h'] = com((NL+1)//2) if (NL+1) % 2 == 0 else com(NL//2)
    v['JP'] = com(r['Jp'])
    v['NI'] = com(r['Niota']); v['NIx'] = dec(r['Niota'], 6)
    v['KMAX'] = com(r['kmax']); v['KMAXx'] = dec(r['kmax'], 6)
    v['DPHI'] = com(r['dPhi']); v['DPHI8'] = com(r['dPhi']+8); v['DPHI8x'] = dec(r['dPhi']+8, 3)
    v['CLEV'] = com(r['Clev']); v['CLEVx'] = dec(r['Clev'], 6)
    v['IBASE'] = com(r['Ibase']); v['X12'] = com(r['X12']); v['X12_2'] = com(2*r['X12'])
    v['T12'] = com(r['T12']); v['RBASE'] = com(r['Rbase']); v['RBASE2'] = com(2*r['Rbase'])
    v['RBASE216'] = com(2*r['Rbase']+16)
    assert 2*r['Rbase']+16 < r['T12'] and r['X12'] > r['Rbase'] + 22
    k0s = 20602 + 466*Rb; v['K0S'] = com(k0s); assert k0s + 5 < r['Rbase'] and 20183 < r['Rbase']
    v['DSTAR'] = com(r['Dstar']); v['DSTARx'] = dec(r['Dstar'], 6)
    NLb = NL
    six = 6*r['Niota']; three = 3*NLb
    rest7 = 1587 + 44227 + 3*r['Ilev'] + 2*r['X12'] + r['Ibase'] + r['dPhi'] + (NLb+2)*(r['dPhi']+30)
    assert six + three + rest7 == r['c0']
    v['SIXNI'] = com(six); v['THREENL'] = com(three); v['REST7'] = com(rest7)
    v['PROD'] = com((NLb+2)*(r['dPhi']+30)); v['PRODx'] = dec((NLb+2)*(r['dPhi']+30), 4)
    v['NLP2'] = com(NLb+2); v['DPHI30'] = com(r['dPhi']+30)
    v['CS'] = com(r['c0']); v['CSx'] = dec(r['c0'], 6)
    v['CSREST'] = dec(r['c0'] - six, 3)
    v['CSOVER6'] = dec(r['c0'] - six, 3)
    # sharp bound
    Cs = r['c0']; Clev = r['Clev']; Ilev = r['Ilev']; T12 = r['T12']; Rbase = r['Rbase']; dPhi = r['dPhi']
    De_i = int(De)
    a497 = 497*Llt; aLC = Lgt*Clev; a469 = 469*Rb; a466 = 466*(Rb+1)
    Dacc = De_i + a497 + aLC + a469 + a466 + Cs
    v['A497'] = com(a497); v['ALC'] = com(aLC); v['A469'] = com(a469); v['A466'] = com(a466)
    v['A469466'] = com(a469 + a466)
    v['DACC'] = com(Dacc); v['DACCx'] = dec(Dacc, 6); v['DACCxx'] = dec(Dacc, 6, style="x")
    v['DACClead'] = str(Dacc)[0] + "." + str(Dacc)[1:7]
    Alt = 20565308337
    pLt = Alt*Llt; pGt = (Clev + Ilev - 9)*Lgt
    Dp = T12 + 18 + pLt + pGt + 2*Rbase
    v['PLT'] = com(pLt); v['PGT'] = com(pGt); v['CLEVI9'] = com(Clev + Ilev - 9)
    v['T1218'] = com(T12+18)
    v['DP'] = com(Dp); v['DPx'] = dec(Dp, 6)
    Db = Dacc + r['Dstar'] + dPhi; Dc = Dacc + Dp + dPhi
    v['DACCDSTAR'] = com(Dacc + r['Dstar']); v['DACCDP'] = com(Dacc + Dp)
    v['DB'] = com(Db); v['DBx'] = dec(Db, 6); v['DBlead'] = str(Db)[0] + "." + str(Db)[1:7]
    v['DNM'] = com(Dc); v['DNMx'] = dec(Dc, 6); v['DNMxx'] = dec(Dc, 6, style="x")
    v['DNMlead'] = str(Dc)[0] + "." + str(Dc)[1:7]
    NNMb = 21*Db + 6; NNM = 21*Dc + 6
    v['NNMB'] = com(NNMb); v['NNMBx'] = dec(NNMb, 5); v['NNMBlead'] = str(NNMb)[0] + "." + str(NNMb)[1:7]
    v['NNM'] = com(NNM); v['NNMx'] = dec(NNM, 6); v['NNMxx'] = dec(NNM, 6, style="x")
    v['NNMlead'] = str(NNM)[0] + "." + str(NNM)[1:7]
    K = 22*Dc + 345; Kb = 22*Db + 345
    v['K'] = com(K); v['Kx'] = dec(K, 6); v['Kxx'] = dec(K, 6, style="x"); v['Klead'] = str(K)[0]+"."+str(K)[1:8]
    v['KB'] = com(Kb); v['KBx'] = dec(Kb, 5)
    v['22DNM'] = com(22*Dc)
    kb = 22*Dc + 340
    kbU = decval(kb, 11); v['KBAR'] = dec(kb, 11)
    kb2 = decval(kbU**2, 10); v['KBAR2'] = dec(kbU**2, 10)
    ek = len(str(kb)) - 1
    Ks = (4 + F(1, 10**(ek - 2)))*kb2; v['KSTARx'] = dec(Ks, 6)
    assert kb > 10**ek and 48*kb + 109 < F(1, 10**(ek - 2))*kb*kb
    assert 4*kb*kb + 48*kb + 109 < decval(Ks, 6)
    # lower bound at the choice
    eKd = epsK*DHAT; v['EKD'] = dec(eKd - F(1, 10**60), 10); eKdU = decval(eKd, 6); v['EKDU'] = dec(eKd, 6)
    assert 3*epsK + 2*DHAT + DBAR < F("1.98e-8")
    R3 = 3*(1 - F("1.98e-8"))/eKdU
    R3x = decval(R3, 5, up=False); v['R3x'] = dec(R3, 5, up=False)
    ratio = None
    for t in range(10001, 10200):
        if F(t, 10000)*R3x > De: ratio = F(t, 10000); break
    v['RATIO'] = str(float(ratio))
    # threshold of rem:ec-lb-unbounded: 0.3168 h^-2 > Dc for h <= h0
    h0 = F(1)
    hx = decval((F("0.3168")/Dc)**0.5 if False else F(math.sqrt(F("0.3168")/Dc)), 3, up=False)
    while F("0.3168")/(hx*hx) <= Dc: hx = hx*F(999, 1000)
    v['H0'] = dec(hx + F(1, 10**80), 3, up=False)
    assert F("0.3168")/(decval(hx + F(1,10**80), 3, up=False)**2) > Dc
    # crude and level-by-level variants for the report
    Mc = 3*Llt + Lgt + 6
    v['Dcrude'] = dec(De_i + Mc*Cs, 6); v['Dflat'] = dec(De_i + r['Kbar']*Clev + a469 + a466 + Cs, 6)
    Dpflat = T12 + 18 + r['Kbar']*(Clev + Ilev - 9) + 2*Rbase
    v['Dflatc'] = dec(De_i + r['Kbar']*Clev + a469 + a466 + Cs + Dpflat + dPhi, 6)
    v['Kcrude'] = dec(22*(De_i + Mc*Cs) + 345, 6)
    v['Kflatc'] = dec(22*(De_i + r['Kbar']*Clev + a469 + a466 + Cs + Dpflat + dPhi) + 345, 6)
    v['_r'] = r
    return v

if __name__ == "__main__":
    v = values(F("1.6747e-17"), F("1.67475e-17"), 910000000000000)
    for k, x in v.items():
        if k != '_r': print(k, x)
