# steady_760_equations/first.py: where the ripple equations of STEADY-760.md section 3 come from, as the helper wrote it
# (item 760). Run derive.py, first.py and shell.py in that order; derive.py writes a pickle beside itself.
# Lines are left as they were handed in, some longer than the record's 121.
import sympy as sp, pickle
t,r,x,th,ph,eps,c,M,k2=sp.symbols('t r x theta phi epsilon c M k2')
Eq,Mx=pickle.load(open('eqs.pkl','rb'))
S=sp.Function('S')(x)
A,B,C,D,al,be=[sp.Function(n)(t,r) for n in ('A','B','C','D','al','be')]
lam=sp.symbols('lam')
a,b,d,cc,u,w=[sp.Function(n)(r) for n in ('a','b','d','cc','u','w')]
def red(z,ell1=False):
    E=sp.exp(lam*t)
    z=z.subs({A:a*E,B:lam*b*E,C:(cc if ell1 else a-d)*E,D:(0 if ell1 else d)*E,al:u*E,be:lam*w*E}).doit()
    return sp.simplify(z/E)
res={}
for ell1 in (False,True):
    ti,ri,tr=[red(z,ell1) for z in (Eq[0,2],Eq[1,2],Eq[0,1])]
    Mr,Mi=red(Mx[1],ell1),red(Mx[2],ell1)
    ti=sp.simplify(ti/lam); tr=sp.simplify(tr/lam); Mr=sp.simplify(Mr/lam); Mi=sp.simplify(Mi/lam)
    if not ell1:
        un=[a.diff(r),d.diff(r),b.diff(r),u.diff(r),w.diff(r)]
        sol=sp.solve([ti,ri,tr,Mr,Mi],un,dict=True)[0]; ccs=None
    else:
        ccs=sp.solve(tr,cc)[0]
        eqs=[sp.simplify(z.subs(cc,ccs).doit()) for z in (ti,ri,Mr,Mi)]
        un=[a.diff(r),b.diff(r),u.diff(r),w.diff(r)]
        sol=sp.solve(eqs,un,dict=True)[0]
    sol={k:sp.simplify(v) for k,v in sol.items()}
    def second(z):
        z=red(z,ell1)
        if ell1: z=z.subs(cc,ccs).doit()
        s2={sp.diff(k,r):sp.diff(v,r).subs(sol) for k,v in sol.items()}
        return sp.simplify(z.subs(s2).subs(sol))
    rem=[second(Eq[0,0]),second(Eq[1,1]),second(Eq[2,2]),second(Mx[0])]
    for z in rem:
        n=sp.numer(sp.together(z)); n=n.subs(k2,3) if ell1 else n
        print(ell1, str(sp.collect(sp.expand(n),[a,b,d,u,w],sp.factor))[:1500]); print()
    res[ell1]=(sol,rem,ccs)
    pickle.dump(res,open('first.pkl','wb'))
