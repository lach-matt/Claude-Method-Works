import sympy as sp, pickle
u,v,x=sp.symbols('u v x')
h,hi,Gam,Ric,out=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric3.pkl','rb'))
V=sp.Function('V')(u,v,x); r=sp.Function('rho')(u,v,x); b=sp.Function('beta')(u,v,x)
D=sp.diff
Eu=lambda f: D(f,u)+b*D(f,x)
Z=r**3*sp.exp(-2*V)*D(b,v)
th=(Eu(r)+r*D(b,x))/r
cand={
'vv': -(D(r,v,2)-2*D(V,v)*D(r,v))/r,
'vx': D(Z,v)/(4*r) - r*D(D(V,x)/r,v),
'Ux': -(Eu(Z)+2*D(b,x)*Z)/(4*r) - r*Eu(D(V,x)/r),
'xx': r*sp.exp(-2*V)/2*(2*Eu(D(r,v))+2*D(b,x)*D(r,v)+D(r*D(b,v),x)) - r**4*sp.exp(-4*V)*D(b,v)**2/8 - 2*(D(V,x,2)+D(V,x)**2-D(V,x)*D(r,x)/r),
'Uv': -2*Eu(D(V,v)) - (Eu(D(r,v))+D(b,x)*D(r,v))/r - D(r*sp.exp(2*V)*D(b,v),x)/(2*r*sp.exp(2*V)) - r**2*sp.exp(-2*V)*D(b,v)**2/4 + 2*sp.exp(2*V)/r**2*(D(V,x,2)+2*D(V,x)**2-D(V,x)*D(r,x)/r),
'UU': -Eu(th) - th**2 + 2*Eu(V)*th,
}
for k,e in cand.items():
    print(k, sp.simplify(sp.expand(e-out[k])))
# wave operator
f=sp.Function('f')(u,v,x)
X=[u,v,x]
sq=sp.sqrt(-h.det())
sq=2*sp.exp(2*V)*r
box=sum(D(sq*sum(hi[m,nn]*D(f,X[nn]) for nn in range(3)),X[m]) for m in range(3))/sq
cb=-sp.exp(-2*V)*(Eu(D(f,v))+D(b,v)*D(f,x)/2+th/2*D(f,v)+D(r,v)/(2*r)*Eu(f)) + sp.exp(-2*V)/r*D(sp.exp(2*V)*D(f,x)/r,x)
print('box', sp.simplify(sp.expand(box-cb)))
print('deth', sp.simplify(h.det()))
