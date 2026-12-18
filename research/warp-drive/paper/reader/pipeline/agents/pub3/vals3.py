"""All values of the chain at the final choice, exact, with decimal bounds rounded outward (asserted)."""
from fractions import Fraction as F
import math
from chain3 import chain, D1_LO, DHAT, DBAR, EPS_UPS, ILEV
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def com(n): return f"{n:,}"
def _dec(x, sig, up):
    x = F(x); e = 0
    while x >= 10**(e+1): e += 1
    while x < F(10)**e: e -= 1
    m = x*F(10)**(sig-1-e); k = math.floor(m)
    if up: k += 1
    elif k == m: k -= 1
    return k, e
def decval(x, sig=6, up=True):
    k, e = _dec(x, sig, up); return F(k)*F(10)**(e-(sig-1))
def fmt(v, style="dot"):
    """print an exact decimal v = k·10^e without loss"""
    v = F(v); assert v > 0
    e = 0
    while v >= 10**(e+1): e += 1
    while v < F(10)**e: e -= 1
    m = v/F(10)**e
    s = None
    for d in range(0, 40):
        if (m*10**d).denominator == 1:
            k = int(m*10**d); s = str(k); s = s[0] + ("." + s[1:] if len(s) > 1 else ""); break
    assert s is not None
    if e == 0: return s
    return s + ("·10" if style == "dot" else " × 10") + str(e).translate(SUP)
def dec(x, sig=6, up=True, style="dot"):
    """decimal bound with sig significant digits, strictly above (up) or below x; trailing zeros dropped"""
    return fmt(decval(x, sig, up), style)
def lead(n, k=7): s = str(n); return s[0] + "." + s[1:k]

def values(eK, eP, NL):
    r0 = chain(eK, eP, NL)
    v = {'_r0': r0}
    db0, dt0 = r0['db0'], r0['dt0']
    Llt, Lgt, Rb = r0['Llt'], r0['Lgt'], r0['Rb']
    v['EPSK'] = fmt(eK); v['EPSP'] = fmt(eP); v['DB0'] = fmt(db0)
    E = 0
    while (db0*10**E).denominator != 1: E += 1
    A = int(db0*10**E); v['DB0A'] = com(A); v['DB0E'] = str(-E).translate(SUP)
    assert A*Llt < 10**E < A*(Llt+1)
    ONE = 10**E + int(eK*10**E); assert (eK*10**E).denominator == 1
    assert A*(Lgt-1) <= ONE < A*Lgt and Lgt == Llt + 2 and Rb == Lgt
    v.update(LLT=com(Llt), LGT=com(Lgt), RB=com(Rb), LLTp1=com(Llt+1), LGTm1=com(Lgt-1),
             ALLT=com(A*Llt), ALLT1=com(A*(Llt+1)), ALGT1=com(A*Lgt), ONEPLUS=com(ONE), TENE="10" + str(E).translate(SUP))
    # prop:uc-explicit decimals
    u = 1/db0; U8 = decval(u, 8); v['U8'] = fmt(U8); assert db0*U8 > 1
    v['U8M'] = v['U8'].split('·')[0]; v['DB0M'] = v['DB0'].split('·')[0]
    Y = 1/(2*db0*dt0); Y8 = decval(Y, 8); v['Y8'] = fmt(Y8)
    invd1 = 1/D1_LO; assert invd1 < F("3.0000026e6") and F("0.4901")*invd1 < F("1470301.27")
    assert 1/dt0 < F("6.847261e9")
    NX = decval(u + 3, 6); v['NX'] = fmt(NX); assert (1+eK)/db0 + 1 < u + 3 < NX
    SQ1 = decval(db0 + db0**2/4, 2); SQ2 = decval(2*(eK + db0/2) + (eK + db0/2)**2, 2)
    v['SQ1'] = fmt(SQ1); v['SQ2'] = fmt(SQ2)
    assert (1 + db0/2)**2 < 1 + SQ1 and (1 + eK + db0/2)**2 < 1 + SQ2
    UB1 = decval(u, 3); UB2 = decval(2*(1+eK)/db0 + 2, 4); v['UB1'] = fmt(UB1); v['UB2'] = fmt(UB2)
    TX = decval(max(Y8*(1+SQ1) + UB1, Y8*(1+SQ2) + UB2), 6); v['TX'] = fmt(TX)
    Tlt = (1 + db0/2)**2*Y + u; Tgt = (1 + eK + db0/2)**2*Y + 2*(1+eK)/db0 + 2
    assert Tlt < Y8*(1+SQ1) + UB1 < TX and Tgt < Y8*(1+SQ2) + UB2 < TX
    assert eP < F("1e-9") and (1 + F("1e-9"))*F("3.0000026e6") + 2 < F("3.000005e6")
    T2X = decval(NX*F("3.000005e6"), 6); v['T2X'] = fmt(T2X)
    S3X = decval(3*NX + 3, 7); v['S3X'] = fmt(S3X)
    WINX = decval(16*F("1470302.27")*S3X, 6); v['WINX'] = fmt(WINX)
    FL1v = decval(3*(2*TX + T2X), 8); v['FL1'] = fmt(FL1v)
    De = decval(FL1v + WINX + F("2.74e10"), 6); v['DE'] = fmt(De)
    assert De > FL1v + WINX + F("2.74e10") > r0['F1']
    v['DEint'] = com(int(De))
    v['EPS0'] = fmt((eP - eK)/2); assert (eP - eK)/2 < F(1, 1000)*eK
    r = chain(eK, eP, NL, De=De)
    v['_r'] = r
    assert r['cond'] and r['Ts'] == r['T12']   # T11 < T12 at the choice
    # Fourier counts
    v['NL'] = com(NL); assert NL % 2 == 1; v['NLp1h'] = com((NL+1)//2)
    v['NI'] = com(r['Ni']); v['NIx'] = dec(r['Ni'])
    v['KMAX'] = com(r['kmax']); v['DPHI'] = com(r['dphi']); v['DPHI8'] = com(r['dphi']+8); v['NL62'] = com(62*NL)
    v['CLEV'] = com(r['Clev']); v['CLEVx'] = dec(r['Clev'])
    v['IBASE'] = com(r['Ibase']); v['X12'] = com(r['X12']); v['X12_2'] = com(2*r['X12'])
    v['T12'] = com(r['T12']); v['T11'] = com(r['T11']); v['RBASE'] = com(r['Rbase']); v['RBASE2'] = com(2*r['Rbase'])
    v['RBASE216'] = com(2*r['Rbase']+16); assert 2*r['Rbase']+16 < r['T12'] and r['X12'] > r['Rbase'] + 22
    k0s = 20602 + 466*Rb; v['K0S'] = com(k0s); assert k0s == r['khat0'] and k0s + 5 < r['Rbase']
    v['DSTAR'] = com(r['Dstar']); v['DSTARx'] = dec(r['Dstar'])
    six = 6*r['Ni']; three = 3*NL
    rest7 = 1587 + 44227 + 3*ILEV + 2*r['X12'] + r['Ibase'] + r['dphi'] + (NL+2)*(r['dphi']+30)
    assert six + three + rest7 == r['Cst'] and 3*ILEV == 102806489556
    v['SIXNI'] = com(six); v['THREENL'] = com(three); v['REST7'] = com(rest7)
    prod = (NL+2)*(r['dphi']+30); v['PROD'] = com(prod); v['PRODx'] = dec(prod, 4)
    v['NLP2'] = com(NL+2); v['DPHI30'] = com(r['dphi']+30)
    v['CS'] = com(r['Cst']); v['CSx'] = dec(r['Cst'])
    v['CSREST'] = dec(r['Cst'] - six, 3)
    # check: (N+2)(dphi+30) is the second largest term of Cst - 6Ni
    others = [three, 3*ILEV, 8*r['kmax'], r['Ibase'], r['dphi'], 45862]
    assert prod > max(others)
    Cs = r['Cst']; Clev = r['Clev']; T12 = r['T12']; Rbase = r['Rbase']; dphi = r['dphi']
    De_i = int(De); assert De_i == De
    a497 = 497*Llt; aLC = Lgt*Clev; a469 = 469*Rb; a466 = 466*(Rb+1)
    Dacc = De_i + a497 + aLC + a469 + a466 + Cs; assert Dacc == r['Dacc']
    v.update(A497=com(a497), ALC=com(aLC), A469=com(a469), A466=com(a466), A469466=com(a469+a466))
    v['DACC'] = com(Dacc); v['DACCx'] = dec(Dacc); v['DACCxx'] = dec(Dacc, style="x"); v['DACClead'] = lead(Dacc)
    v['RESTD'] = dec(Dacc - aLC, 3)
    pLt = 20565308337*Llt; pGt = (Clev + ILEV - 9)*Lgt
    Dp = T12 + 18 + pLt + pGt + 2*Rbase; assert Dp == r['Dps']
    v.update(PLT=com(pLt), PGT=com(pGt), T1218=com(T12+18), DP=com(Dp), DPx=dec(Dp))
    Db = Dacc + r['Dstar'] + dphi; Dc = Dacc + Dp + dphi; assert Dc == r['DNM'] and Db == r['Db']
    v['DACCDSTAR'] = com(Dacc + r['Dstar']); v['DACCDP'] = com(Dacc + Dp)
    v['DB'] = com(Db); v['DBx'] = dec(Db); v['DBlead'] = lead(Db)
    v['DNM'] = com(Dc); v['DNMx'] = dec(Dc); v['DNMxx'] = dec(Dc, style="x"); v['DNMlead'] = lead(Dc)
    NNMb = 21*Db + 6; NNM = 21*Dc + 6
    v['NNMB'] = com(NNMb); v['NNMBx'] = dec(NNMb, 5); v['NNMBlead'] = lead(NNMb)
    v['NNM'] = com(NNM); v['NNMx'] = dec(NNM); v['NNMxx'] = dec(NNM, style="x"); v['NNMlead'] = lead(NNM)
    K = 22*Dc + 345; Kb = 22*Db + 345
    v['K'] = com(K); v['Kx'] = dec(K); v['Kxx'] = dec(K, style="x"); v['Klead'] = lead(K, 8)
    v['KB'] = com(Kb); v['KBx'] = dec(Kb, 5); v['22DNM'] = com(22*Dc)
    kb = 22*Dc + 340
    e = len(str(kb)) - 1
    v['KBE'] = "10" + str(e).translate(SUP); v['KBF'] = "10" + str(-(e-2)).translate(SUP)
    assert kb > 10**e and 48*kb + 109 < F(kb*kb, 10**(e-2))
    kbU = decval(kb, 11); v['KBAR'] = fmt(kbU); kb2 = decval(kbU**2, 10); v['KBAR2'] = fmt(kb2)
    assert kb < kbU and kbU**2 < kb2
    Ks = decval((4 + F(1, 10**(e-2)))*kb2, 6); v['KSTARx'] = fmt(Ks)
    assert 4*kb*kb + 48*kb + 109 < (4 + F(1, 10**(e-2)))*kb2 < Ks
    # lower bound at the choice
    numb = decval(3*eK + 2*DHAT + DBAR, 4); v['NUMB'] = fmt(numb); assert 3*eK + 2*DHAT + DBAR < numb
    eKd = eK*DHAT; v['EKD'] = fmt(eKd); eKdU = decval(eKd, 6); v['EKDU'] = fmt(eKdU)
    R3 = 3*(1 - numb)/eKdU; R3x = decval(R3, 6, up=False); v['R3x'] = fmt(R3x)
    assert R3x < R3 <= r['R3']
    for t in range(10001, 10200):
        if F(t, 10000)*R3x > De: ratio = F(t, 10000); break
    v['RATIO'] = fmt(ratio)
    # data order: K > 22d > 22 R3x
    K22 = 22*R3x; v['K22'] = fmt(K22); K22SQ = K22*K22; v['K22SQ'] = fmt(K22SQ)
    KSlo = decval(F(4, 3)*K22SQ, 6, up=False); v['KSTARlo'] = fmt(KSlo); assert KSlo < F(4,3)*K22SQ
    # rem:ec-lb-unbounded threshold: 0.3168 h^-2 > DNMx for h <= H0
    DNMxv = decval(Dc)
    hx = decval(F(math.sqrt(float(F("0.3168")/DNMxv))), 3, up=False)
    while F("0.3168")/(hx*hx) <= DNMxv: hx = decval(hx, 3, up=False)
    v['H0'] = fmt(hx); assert F("0.3168")/(hx*hx) > DNMxv
    # prop:tr-fail: threshold t with 3(1-2.1e-8)/t^2 > X > DNMx, X printed with 5 digits
    t = decval(F(math.sqrt(float(3*(1 - F("2.1e-8"))/DNMxv))), 3, up=False)
    while 3*(1 - F("2.1e-8"))/(t*t) <= DNMxv: t = decval(t, 3, up=False)
    X = decval(3*(1 - F("2.1e-8"))/(t*t), 5, up=False); assert X > DNMxv
    v['TFAIL'] = fmt(t); v['XFAIL'] = fmt(X)
    hd = decval(t/1002001, 4, up=False); assert 1002001*hd < t; v['HFAIL'] = fmt(hd)
    assert 5*t < F("1e-18") and F("1e-18") + DBAR < F("2.1e-8")
    return v

if __name__ == "__main__":
    v = values(F("1.4589e-10"), F("1.459e-10"), 3683190611)
    for k, x in v.items():
        if not k.startswith('_'): print(k, x)
