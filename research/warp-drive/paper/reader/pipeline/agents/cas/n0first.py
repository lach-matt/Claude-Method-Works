import sympy as sp, pickle
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
g,gi,Ric=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric.pkl','rb'))
F={n:sp.Function(n)(u,v,x) for n in ['R','P','Q','W','beta']}
b=F['beta']
Ruu_f = sp.expand(Ric[0,0]+2*b*Ric[0,2]+b**2*Ric[2,2])
Rux_f = sp.expand(Ric[0,2]+b*Ric[2,2])
def vderivs(e):
    out=[]
    for d in e.atoms(sp.Derivative):
        vs=[s for s,k in d.variable_count for _ in range(k)]
        if v in vs: out.append(str(d.expr.func)+'_'+''.join(map(str,vs)))
    return sorted(set(out))
print('UU frame v-derivs:',vderivs(Ruu_f))
print('Ux frame v-derivs:',vderivs(Rux_f))
