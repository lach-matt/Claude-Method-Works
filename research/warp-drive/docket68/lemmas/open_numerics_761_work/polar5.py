# reduce on the constraints: free functions H1, HL, b ; H2, HT from the integrated momentum constraints (growing modes only)
import sympy as sp, pickle
out,con=pickle.load(open('polar_ops.pkl','rb')); R,W,x=sp.symbols('R W x'); L=sp.Symbol('L'); c=sp.Symbol('c',positive=True)
f={n:sp.Function(n)(x) for n in ('H1','HL','b')}; Rf=sp.Function('R')(x)
def cl(e):  # R'=W, R''=2c/R^5, W^2=1-c/R^4 
    e=e.subs(sp.Derivative(Rf,(x,3)),-10*c*W/R**6).subs(sp.Derivative(Rf,(x,2)),2*c/R**5).subs(sp.Derivative(Rf,x),W).subs(Rf,R)
    e=sp.expand(e); 
    p=sp.Poly(e,W); o=0
    for (k,),co in p.terms(): o+=co*(1-c/R**4)**(k//2)*W**(k%2)
    return sp.expand(o)
Wf=sp.diff(Rf,x); S=lambda e:e.subs({R:Rf,W:Wf})
def app(d,F): return sum(S(co)*sp.diff(F[m],x,k) for (m,k),co in d.items())
q1=con['c01']; q2=con['c02']
F=dict(f)
F['H2']=-app({k:v for k,v in q1.items() if k[0]!='H2'},F)/S(q1[('H2',0)])
F['HT']=-app({k:v for k,v in q2.items() if k[0]!='HT'},F)/S(q2[('HT',0)])
red={}
for n in ('H1','HL','b'):
    e=sp.expand(app(out[n],F).doit()); e=cl(e); red[n]={}
    for m in f:
        for k in range(4):
            a=e.coeff(sp.Derivative(f[m],(x,k)) if k>1 else (sp.Derivative(f[m],x) if k==1 else f[m])); a=sp.factor(sp.simplify(a))
            if a!=0: red[n][(m,k)]=a
    print(n,red[n])
# the third constraint must then vanish by itself; and the two unused evolution equations hold
e=cl(sp.expand(app(con['c00'],F).doit())); print('c00 on the reduced set:',sp.simplify(e))
pickle.dump(red,open('polar_red.pkl','wb')); 
FF={n:{(m,k):sp.simplify(cl(sp.expand(F[n])).coeff(sp.Derivative(f[m],(x,k)) if k>1 else (sp.Derivative(f[m],x) if k==1 else f[m]))) for m in f for k in range(4)} for n in ('H2','HT')}
pickle.dump(FF,open('polar_FF.pkl','wb'))
