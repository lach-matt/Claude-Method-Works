import sympy as sp, pickle
u,v,th=sp.symbols('u v theta')
comp=pickle.load(open('comp.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
Lb=lambda f: sp.diff(f,u)+b*sp.diff(f,th)
D=sp.diff
chi=[D(k,v),D(A,v),D(B,v)]
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
trchi=sum(chi); trchib=sum(chib)
Om2=sp.exp(2*L)
def wave(f):  # 5D box
    V=sp.exp(k+A+B)
    return -(1/Om2)*(D(Lb(f),v)+sp.Rational(1,2)*(trchib*D(f,v)+trchi*Lb(f)-D(b,v)*D(f,th)))+ (1/(Om2*V))*D(Om2*V*sp.exp(-2*k)*D(f,th),th)
# check R11 = -e^{2A} box A
print('11 check', sp.simplify(sp.expand(comp['11'] + sp.exp(2*A)*wave(A))))
print('22 check', sp.simplify(sp.expand(comp['22'] + sp.exp(2*B)*wave(B))))
# tt guess
zeta=sp.exp(2*k)/(4*Om2)*D(b,v)
tt_guess = sp.exp(2*k)/Om2*(D(chib[0],v)+sp.Rational(1,2)*(trchi*chib[0]+chi[0]*trchib) - sp.Rational(1,2)*sp.exp(-k)*D(sp.exp(k)*D(b,v),th)) \
   - sp.exp(4*k)/(8*Om2**2)*D(b,v)**2 \
   - (D(A,th)**2 - D(A,th)*D(k,th) + D(A,th,2) + D(B,th)**2 - D(B,th)*D(k,th) + D(B,th,2) + 2*D(L,th)**2 - 2*D(L,th)*D(k,th) + 2*D(L,th,2))
print('tt check', sp.simplify(sp.expand(comp['tt']-tt_guess)))
