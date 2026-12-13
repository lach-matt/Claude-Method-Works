from fractions import Fraction as Fr
import math
def chain(eK, eP, N, k0=3, Js=15000015, ls=50, show=True):
    J = (Js+1)*(ls+1)
    db0 = Fr(998001,10**6)*eK
    dt0 = Fr(999,1000)*Fr(14619,10**14)
    d1lo = Fr(3333330462964850822194855,10**31)   # lower bound for d1, so 1/d1 < 1/d1lo
    inv_d1 = 1/d1lo
    Ll = math.floor(1/db0); Lg = math.floor((1+eK)/db0)+1; Rb = Ll+2
    Nio = (k0+1)*N + J*N*(N+1)//2
    kmax = k0 + J*N
    dphi = 62*N+2
    Clev = 2*Nio + N + 529
    Ilev = 34268829852
    Ibase = 935*Rb + 466 + 23524832*(Rb+3)
    T12 = Clev + Ilev + 4*kmax + 24
    Rbase = 22097 + Ibase
    F1 = 3*((1+db0/2)**2 + (1+eK+db0/2)**2)/(2*db0*dt0) + 3*(3+2*eK)/db0 + 6 + 4/dt0 + 8 \
         + 3*((1+eK)/db0 + 1)*((1+eP)*inv_d1 + 2) + 16*(Fr(4901,10000)*inv_d1 + 1)*((3+eK)/db0 + 5)
    De = F1
    Cst = 6*Nio + 3*N + 3*Ilev + 8*kmax + Ibase + dphi + (N+2)*(dphi+30) + 45862
    Dps = T12 + 18 + 20565308337*Ll + (Clev + Ilev - 9)*Lg + 2*Rbase
    Dacc = De + 497*Ll + Lg*Clev + 935*Rb + 466 + Cst
    DNM = Dacc + Dps + dphi
    cond = 4*kmax + 24 > Ibase + 22119
    if show:
        print('eK', float(eK), 'eP', float(eP), 'N', N)
        print(' Dbeta0', db0, float(db0))
        print(' L<', Ll, 'L>', Lg, 'Rb', Rb)
        print(' F1 ~ %.6e' % float(F1))
        print(' kmax', kmax, ' Ibase', Ibase, ' T11<T12 condition:', cond)
        print(' N_iota', Nio, ' Clev ~ %.6e' % Clev)
        print(' D_acc ~ %.6e' % float(Dacc), ' D_NM ~ %.6e' % float(DNM), ' 21D_NM+6 ~ %.6e' % float(21*DNM+6))
    return DNM, cond
# reproduce the chapter at the merged choice
chain(Fr(16747,10**21), Fr(167478,10**22), 909507124095312)
eK = Fr(999,10**16); eP = Fr(9995,10**17)
chain(eK, eP, 3683190611)
# least N with condition
J=765000816; db0 = Fr(998001,10**6)*eK; Ll=math.floor(1/db0); Rb=Ll+2
Ibase = 935*Rb + 466 + 23524832*(Rb+3)
Nmin = (Ibase + 22119 - 24 - 4*3)//(4*J) + 1
print('Nmin', Nmin)
chain(eK, eP, Nmin)
chain(eK, eP, Nmin-1)
