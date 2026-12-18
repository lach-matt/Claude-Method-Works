import sympy as sp, numpy as np
p,a,b,rho,t=sp.symbols('p a b rho t',real=True)
exec(open('sym1.py').read().split("G=sp.expand")[0].split("p,a,b,rho=")[1].split('\n',1)[1])
G=sp.expand(P1**2-8*p**2*(U2*V2+uv**2))
c2,c1,c0=sp.Poly(G,rho).all_coeffs()
c0=sp.expand(c0/4)
# min over t of c0(a=t,b=1)
f=sp.lambdify((t,p),c0.subs({a:t,b:1}))
for pp in [0.5,0.45,0.4,0.3,0.2,0.1,0.01,0.001]:
    ts=np.linspace(-50,50,200001); v=f(ts,pp); i=np.argmin(v)
    # also a^4 coefficient behavior at infinity
    print(pp, v[i], ts[i], f(1e6,pp)/1e24)
# in terms of v0,v1 coordinates?
v0,v1=sp.symbols('v0 v1',real=True)
c0v=sp.expand(c0.subs({a:(v0+v1)/sp.sqrt(2),b:(v0-v1)/sp.sqrt(2)}))
print(sp.factor(c0v))
print(sp.collect(c0v,[v0,v1]))
