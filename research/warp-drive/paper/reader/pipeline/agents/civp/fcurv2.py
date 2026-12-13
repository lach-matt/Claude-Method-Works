import sympy as sp, pickle
exec(open('fcurv.py').read().split("# Ric(T,T) pieces")[0])
chi=[D(k,v),D(A,v),D(B,v)]
Lb=lambda f: D(f,u)+b*D(f,th)
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
ka=[k,A,B]
Q1=sp.simplify(gg(Riem(E['V'],E['Lb'],E['V']),E['Lb']))
Q2=sp.simplify(gg(Riem(E['T'],E['Lb'],E['V']),E['T'])/gam)
Q3=[sp.simplify(gg(Riem(E['K%d'%i],E['Lb'],E['V']),E['K%d'%i])*sp.exp(-2*ka[i])) for i in (1,2)]
# guesses
for i in (1,2):
    gq=-(D(Lb(ka[i]),v)*0)  # placeholder
    G=-(D(chib[i],v)+chi[i]*chib[i]) + 2*sp.exp(2*L)*sp.exp(-2*k)*D(L,th)*D(ka[i],th)
    print('K%d piece check'%i, sp.simplify(sp.expand(Q3[i-1]-G)))
G2 = -(D(chib[0],v)+chi[0]*chib[0]) + sp.Rational(1,2)*sp.exp(-k)*D(sp.exp(k)*D(b,v),th) + 2*sp.exp(2*L-2*k)*(D(L,th,2)+D(L,th)**2-D(k,th)*D(L,th)) - gam/(4*Om2)*D(b,v)**2 + D(b,v)*D(L,th)
print('T piece check', sp.simplify(sp.expand(Q2-G2)))
G1 = Om2*(4*D(Lb(L),v)) 
print('V piece minus guess:', sp.simplify(sp.expand(Q1-G1)))
