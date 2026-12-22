from sympy import *
import pickle
k,i,kk=symbols('kappa iota k')
pi={6:-64+0*k,5:-255998991+0*k,4:192*k-319994650002515,3:511997982*k-127994763015010999375,
2:-192*k**2+319992327003268*k+895982956005094002579,1:-255998991*k**2-3218988513000625*k-2047993994985531001634,
0:64*k**3+2322999247*k**2+5157998188999183*k+1536019389993366000000}
PP=sum(pi[j]*i**j for j in range(7))
P51=expand(PP.subs(i,51))
claim=64*k**3-10733448686*k**2+673357544904696250*k-14753258230942677244890000
print('P(51) ok', expand(P51-claim)==0)
d=diff(claim,k); print(d)
print('disc of derivative <0:', 21466897372**2 < 4*192*673357544904696250, 21466897372**2-4*192*673357544904696250)
print(claim.subs(k,49002580)<0, claim.subs(k,49002581)>0)
print([N(r,15) for r in Poly(claim,k).real_roots()])
Sp=pickle.load(open('S.pkl','rb'))
S51=Poly(expand(Sp.subs(kk,51)),k)
print(8040*8042, 8041*8043, S51.eval(64657680)>0, S51.eval(64673763)<0, [N(r,12) for r in S51.real_roots()])
print('kappa0',8365*8367, 8365*8367*Rational(1,10**6), N(8365*8367/10**6,10))
print('8364*8366*1e-6', 8364*8366/1e6)
