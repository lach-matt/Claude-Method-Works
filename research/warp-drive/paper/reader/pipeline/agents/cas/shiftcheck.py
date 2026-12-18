import sympy as sp, pickle
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
g,gi,Ric=pickle.load(open('ric.pkl','rb'))
R=sp.Function('R')(u,v,x); P=sp.Function('P')(u,v,x); Q=sp.Function('Q')(u,v,x)
W=sp.Function('W')(u,v,x); b=sp.Function('beta')(u,v,x)
D=sp.diff
Gx=R**2*sp.exp(-2*(P+Q))/(4*(1-x**2))
f=(D(W,x,v)-3*D(R,v)/R*D(W,x)+2*D(sp.log(R),x,v)+D(P+Q,x,v)
   +(D(R,x)/R+D(P,x)+1/(2*(1+x)))*D(2*P+Q,v)+(D(R,x)/R+D(Q,x)-1/(2*(1-x)))*D(P+2*Q,v))
cand=D(R**3*sp.exp(-2*W)*Gx*D(b,v),v)/(4*R**3)-f
print(sp.simplify(sp.expand(cand-Ric[1,2])))
