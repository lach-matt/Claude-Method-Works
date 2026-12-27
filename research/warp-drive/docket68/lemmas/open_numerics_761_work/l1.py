# l=1 (L=3): HT absent; b from the integrated momentum constraint; unknowns D=H1+6HL and HL
import sympy as sp, pickle
exec(open('polar2.py').read().split("tt=[syms")[0])
L3={L:3}
e_HL=sp.expand((jets(parts['HL'])-jets(parts['HT'])).subs(L3).subs({s:0 for s in syms['HT']}))
eqs={'H1':jets(parts['H1']).subs(L3),'H2':jets(parts['H2']).subs(L3),'HL':e_HL,'b':jets(parts['b']).subs(L3)}
sol={}
for n in ('H1','H2','HL','b'):
    e=sp.expand(eqs[n].subs({s:0 for s in syms['HT']})); s=syms[n][3]; sol[n]=sp.expand(sp.solve(e,s)[0]) if n!='H1' else None
# HL eq gives HLtt ; H1 from (11)
e=sp.expand(eqs['H1']); sol['H1']=sp.expand(sp.solve(e.subs(syms['HL'][3],sol['HL']),syms['H1'][3])[0])
Rf=sp.Function('R')(x); X=x
def cl(e):
    for k in (4,3,2):
        dd={2:2*c/Rf**5,3:-10*c*sp.Derivative(Rf,x)/Rf**6,4:sp.diff(-10*c*sp.Derivative(Rf,x)/Rf**6,x).subs(sp.Derivative(Rf,(x,2)),2*c/Rf**5)}[k]
        e=e.subs(sp.Derivative(Rf,(x,k)),dd).doit()
    e=sp.expand(e.subs(sp.Derivative(Rf,x),W).subs(Rf,R)); p=sp.Poly(e,W); return sp.expand(sum(co*(1-c/R**4)**(k//2)*W**(k%2) for (k,),co in p.terms()))
D_,H_=sp.Function('D')(x),sp.Function('HL')(x)
F={'H1':D_-6*H_,'HL':H_}
S=lambda e:e.subs({R:Rf,W:sp.diff(Rf,x)})
c1=jets(parts['c01']).subs(L3); c2=jets(parts['c02']).subs(L3).subs({s:0 for s in syms['HT']})
def ap(e,F):
    o=0
    for m in F:
        for k in range(3): o+=S(e.coeff(syms[m][k]))*sp.diff(F[m],x,k)
    return o
F['H2']=sp.expand(-ap(sp.expand(c1),F)/S(sp.expand(c1).coeff(syms['H2'][0])))
F['b']=sp.expand(-ap(sp.expand(c2),F)/S(sp.expand(c2).coeff(syms['b'][0])))
rr={}
for n,e in (('D',sol['H1']+6*sol['HL']),('HL',sol['HL']),('b',sol['b'])):
    z=cl(sp.expand(ap(sp.expand(e),F).doit())); rr[n]=z
def coefs(z):
    o={}
    for nm,ff in (('D',D_),('HL',H_)):
        for k in range(5):
            a=sp.factor(sp.simplify(z.coeff(sp.Derivative(ff,(x,k)) if k>1 else (sp.Derivative(ff,x) if k==1 else ff))))
            if a!=0:o[(nm,k)]=a
    return o
out={n:coefs(rr[n]) for n in ('D','HL')}
bb=coefs(cl(F['b'].doit())); out['bdef']=bb; out['btt']=coefs(rr['b'])
for k,v in out.items(): print(k,v)
# consistency: btt from its own equation equals b(D_tt,HL_tt)
chk=cl(sp.expand(sum((S(co)*sp.diff({'D':sum(S(q)*sp.diff({'D':D_,'HL':H_}[m2],x,k2) for (m2,k2),q in out['D'].items()),'HL':sum(S(q)*sp.diff({'D':D_,'HL':H_}[m2],x,k2) for (m2,k2),q in out['HL'].items())}[m],x,k)) for (m,k),co in bb.items()).doit())-rr['b'])
print('b equation holds by itself:',sp.simplify(chk))
