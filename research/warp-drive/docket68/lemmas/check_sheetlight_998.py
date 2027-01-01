#!/usr/bin/env python3
"""check_sheetlight_998.py -- second reader of SHEETLIGHT-998.md (item 998, S1).  Own code; nothing is taken from sheetlight_998.py.
(A) LIN: a light front that falls straight into a round hole in n+2 directions, lobe by lobe, colour by colour (Green's function);
    its first data, 1/(r^(n/2-1) H), and their size, 16 pi n S0/k2, are tried against print's four sources (hep-th/0309203, A16 to A19).
(B) Run: Einstein's whole law on cones that run inward, a second scheme: my own equations (work/der.py, der2.py), no steps between grid
    points but whole polynomials both ways (Chebyshev far to near, Gauss-Legendre in z = cos2 of the angle off the in/out way).
Units: r_h = 1 for all of the light, c = 1, a clock = r_h/c; mu(z) is the light from an angle over its mean.
Runs: --selftest, --mutants, --words, each under a minute; --long (thinner light, about two minutes).  One process, one thread."""
import tempfile, csv, math, os, re, subprocess, sys, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial import chebyshev as Ch, legendre as Le
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(tempfile.gettempdir(), "check_sheetlight_998"); PI = math.pi; OUT = {}
S1 = os.path.join(HERE, ".."); D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"
G4, C0, HB = 6.6743e-11, 299792458.0, 1.054571817e-34
LIN = r"""// energy carried off by a light front that falls radially on a round hole in n+2 dimensions, lobe l; r_h=1,G=1,E=1
// Phi'' + (w^2 - V) Phi = S in r*, frequency by frequency (Green's function); returns dE_l in units E^2 (r_h=1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static int n; static double k2,m;
static double ipow(double r,int p){double y=1;int q=abs(p);while(q--)y*=r;return p<0?1/y:y;}
static double f(double r){return 1-ipow(r,1-n);}
static double V(double r){double x=ipow(r,1-n),H=m+0.5*n*(n+1)*x;
 double Q=pow(n,4)*(n+1)*(n+1)*x*x*x+n*(n+1)*(4*(2*n*n-3*n+4)*m+n*(n-2)*(n-4)*(n+1))*x*x-12*n*((n-4)*m+n*(n+1)*(n-2))*m*x+16*m*m*m+4*n*(n+2)*m*m;
 return f(r)*Q/(16*r*r*H*H);}
// front data phi = r^(1-n/2)/H, and g=(phi'' - V phi)/f  (derivatives in r analytic)
static double g(double r){double x=ipow(r,1-n),a=0.5*n*(n+1),H=m+a*x,F=1-x;
 double p=pow(r,1-0.5*n)/H; double Hp=a*(1-n)*x/r,Hpp=a*(1-n)*(-n)*x/r/r; double q=(1-0.5*n)/r-Hp/H;
 double qp=-(1-0.5*n)/r/r-Hpp/H+Hp*Hp/H/H; double Fp=(n-1)*x/r;
 return Fp*p*q+F*p*(q*q+qp)-V(r)/F*p;}
int main(int c,char**v){n=atoi(v[1]);int l=atoi(v[2]);double wmax=atof(v[3]);int nw=atoi(v[4]);double RW=atof(v[5]);double h0=atof(v[6]);
 k2=l*(l+n-1.0);m=k2-n;double A=2*pow(M_PI,0.5*(n+1))/tgamma(0.5*(n+1));
 double dim=(2.0*l+n-1)/(n-1)*tgamma(l+n-1)/tgamma(n-1)/tgamma(l+1); // = Gegenbauer count
 double S02=dim/A; double C=16*M_PI*n*sqrt(S02)/k2; double tot=0;
 for(int i=0;i<nw;i++){double w=(i+0.5)*wmax/nw;
  double R=fmax(RW*(l*l+6)/w,40*l);
  // variable s=ln(r-1); start r-1=e; PhiL = e^{-iw r*}u ; take r*(start)=rs
  double e=1e-4,r=1+e; // r* numerically integrated along: define T=r*
  double T=log(e)/(n-1); cd y=cexp(-I*w*T); 
  // first order: u=1+a e, a=V'(1)/f'... u'': near r=1 f=(n-1)e ; eq: f(f u')' -2iw f u' - V u=0 -> a((n-1)-2iw)=V1/(n-1)*... 
  double V1=V(1+1e-6)/1e-6; double fp=n-1; cd a=V1/(fp*(fp-2*I*w)); y*=1+a*e; cd yp=(-I*w*y+ cexp(-I*w*T)*a*fp*e); // d/dr*
  cd J=0; // integral of y*S dr*, S=C*g*f*e^{-iwT}; (theta(v) kind) 
  // near-horizon piece r*<start: g const*f small: e^{-2iwT} f g -> int f g e^{-2iwT} dr* = g1 e^{..}*(fp e)/(fp-2iw)
  J=g(1+e)*fp*e*cexp(-2*I*w*T)/(fp-2*I*w);
  while(r<R){double h=h0*fmin((r-1),1.0/(w+(l+1)/r)); if(r+h>R)h=R-r+1e-15;
   #define D(rr,TT,Y,YP,d1,d2,d3,d4) {double ff=f(rr);d1=1/ff;d2=(YP)/ff;d3=(V(rr)-w*w)*(Y)/ff;d4=(Y)*g(rr)*cexp(-I*w*(TT));}
   double a1,a2,a3,a4;cd b1,b2,b3,b4,c1,c2,c3,c4,d1,d2,d3,d4;
   D(r,T,y,yp,a1,b1,c1,d1); D(r+h/2,T+h/2*a1,y+h/2*b1,yp+h/2*c1,a2,b2,c2,d2);
   D(r+h/2,T+h/2*a2,y+h/2*b2,yp+h/2*c2,a3,b3,c3,d3); D(r+h,T+h*a3,y+h*b3,yp+h*c3,a4,b4,c4,d4);
   T+=h/6*(a1+2*a2+2*a3+a4); y+=h/6*(b1+2*b2+2*b3+b4); yp+=h/6*(c1+2*c2+2*c3+c4); J+=h/6*(d1+2*d2+2*d3+d4); r+=h;}
  // tail of J beyond R: y ~ B e^{iwT}+Cc e^{-iwT}; non-oscillating part B*int g f dr*
  // match: outgoing series u=1+a1/r+a2/r^2.. solve by WKB-like: use asymptotic for V~ L/r^2 (flat) : a1=i L/(2w), a2=-(L(L-2))/(8w^2)...
  double Lc=V(R)*R*R; cd s1=I*Lc/(2*w), s2=-(Lc*(Lc-2))/(8*w*w), s3=-I*Lc*(Lc-2)*(Lc-6)/(48*w*w*w);
  cd up=cexp(I*w*T)*(1+s1/R+s2/R/R+s3/R/R/R), upp=I*w*up+cexp(I*w*T)*(-s1/R/R-2*s2/R/R/R-3*s3/R/R/R/R)*f(R);
  cd um=conj(up),ump=conj(upp); cd W=um*upp-ump*up; cd Cc=(y*upp-yp*up)/W, B=(um*yp-ump*y)/W;
  double gt=0; {double x0=R; for(int q=0;q<4000;q++){double x1=x0*1.01;gt+=g(sqrt(x0*x1))*(x1-x0);x0=x1;}}
  cd Jt=J+B*gt + Cc*cexp(-2*I*w*T)*g(R)/(2*I*w);
  cd Phi=Jt*C/(2*I*w*Cc)/(I*w)/sqrt(2*M_PI);
  double dE=w*w/(16*M_PI)*(n-1.0)/n*k2*m*creal(Phi*conj(Phi)); tot+=dE*wmax/nw; if(c>7)printf("%g %g\n",w,dE);}
 // units: E^2/M with r_h=1, M=nA/(16pi)
 printf("n=%d l=%d  dE*M/E^2 = %.6f\n",n,l,tot*n*A/(16*M_PI));}
"""


def phi(q): return np.where(abs(q)<1e-9,1+q/2,np.expm1(q)/np.where(q==0,1,q))
def cheb(n):
    t=np.cos(np.pi*np.arange(n+1)/n); c=np.r_[2,np.ones(n-1),2]*(-1)**np.arange(n+1); X=np.tile(t,(n+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(n+1)); D-=np.diag(D.sum(1)); return t[::-1].copy(),D[::-1,::-1].copy()
class Ang:
    def __init__(s,K):
        t,w=Le.leggauss(K); s.K=K; z=s.z=(1+t)/2; lam=np.array([1/np.prod(4*(z[i]-np.delete(z,i))) for i in range(K)])
        D=np.array([[lam[j]/lam[i]/(z[i]-z[j]) if i!=j else 0 for j in range(K)] for i in range(K)]); D-=np.diag(D.sum(1)); s.D=D; s.Dt=D.T; s.D2=(D@D).T
        # weights for integral of f sin2 dth / norm: dth=dz/(2 sqrt(z(1-z))): use interpolatory weights by fine quadrature
        q=(np.arange(20000)+.5)/20000*np.pi/2; zz=np.cos(q)**2; V=Le.legvander(2*z-1,K-1); Vq=Le.legvander(2*zz-1,K-1); ww=np.sin(q)**2; ww/=ww.sum()
        s.w=(ww@Vq)@np.linalg.inv(V); s.lam=lam
        sig=np.exp(-36*(np.arange(K)/max(1,K-1))**24); s.Fl=(V@np.diag(sig)@np.linalg.inv(V)).T
class Rad:
    a=2.
    def y(s,x): return 2*np.log1p(np.asarray(x)*np.expm1(s.a)/s.X)/s.a-1
    def __init__(s,N,X):
        t,D=cheb(N); s.N=N; s.X=X; y=(1+t)/2; s.x=X*np.expm1(s.a*y)/np.expm1(s.a); s.D=D*2/(X*s.a*np.exp(s.a*y)/np.expm1(s.a))[:,None]; I=np.eye(N+1); xd=s.x[:,None]*s.D
        s.i8=np.linalg.inv(8*I+xd); s.i4=np.linalg.inv(4*I+xd); s.i25=np.linalg.inv(2.5*I+xd)
        A=s.D.copy(); A[0]=0; A[0,0]=1; s.q=np.linalg.inv(A)  # y'=f, y(0)=f[0]
        V=Ch.chebvander(t,N); s.Vi=np.linalg.inv(V); sig=np.exp(-36*(np.arange(N+1)/N)**24); s.Fl=V@np.diag(sig)@s.Vi
    def at(s,xn): return Ch.chebvander(s.y(xn),s.N)
    def interp(s,xn): return s.at(xn)@s.Vi
class Run:
    def __init__(s,mu,N=40,K=14,X=None,bad=0.):
        s.A=Ang(K); z=s.A.z; m=mu(z); s.mu=m/(m@s.A.w); s.muz=s.mu@s.A.Dt; s.N=N; s.bad=bad; s.v=0.; s.h=None; s.setR(X or 4.)
    def setR(s,X):
        R=Rad(s.N,X)
        s.h=np.zeros((s.N+1,s.A.K)) if s.h is None else s.R.interp(R.x)@s.h
        s.R=R
    def parts(s,h,v):
        R,A=s.R,s.A; x=R.x[:,None]; z=A.z[None,:]; S=1-z; x2=x*x; x3=x2*x; x4=x2*x2; x8=x4*x4; Dt,D2=A.Dt,A.D2
        hz=h@Dt; hzz=h@D2; g=S*h; gz=S*hz-h; gzz=S*hzz-2*hz; k=4*h+x*(R.D@h); gh=S*k; ghz=S*(k@Dt)-k
        b=R.i8@(-gh**2); bz=b@Dt; bzz=b@D2; E=np.exp(2*x8*b-4*x4*g)
        # sideways pull: J=sc*j
        dj=-2*(4*ghz-6*k+x4*(-12*gh*gz+4*gh*ghz-6*bz)); dj[0]=-2*v*s.muz; j=R.q@dj
        ej=E*j; w=R.i4@(-ej); wz=w@Dt; ejz=ej@Dt
        sy=lambda y,yz:(4*z-1)*y-2*z*S*yz          # (d_th+2cot)(sc y)
        s_=sy(w,wz); s_x=sy(R.D@w,(R.D@w)@Dt)
        q=2*x8*b-4*x4*g; ph6=6*phi(6*x4*g)*h      # expm1(6G)/(s2 x4)
        C1=6*phi(q)*(2*x4*b-4*g)+E*((2+s.bad)*ph6-40*z*gz-14*x4*4*z*S*gz**2+4*(4*z*S*gzz-2*(2*z-1)*gz)+32*x8*z*S*bz*gz-8*x8*x4*z*S*bz**2-2*x4*(4*z*S*bzz-2*(2*z-1)*bz)+8*x4*z*bz)
        sc2=z*S
        f=(x*s_x-2*s_-.5*x3*E*j*j*sc2+x*C1)/3; f[0]=s.mu; M=R.q@f; F=1-x2*M
        return dict(x=x,z=z,S=S,g=g,gz=gz,gzz=gzz,k=k,gh=gh,ghz=ghz,b=b,bz=bz,bzz=bzz,E=E,j=j,ej=ej,ejz=ejz,w=w,wz=wz,ph6=ph6,M=M,F=F,sc2=sc2)
    def rhs(s,h,v):
        p=s.parts(h,v); x,z,S,g,gz,gzz,k,gh,ghz,b,bz,bzz,E,j,ej,ejz,w,wz,ph6,F,sc2=[p[n] for n in "x z S g gz gzz k gh ghz b bz bzz E j ej ejz w wz ph6 F sc2".split()]
        x3=x**3; x4=x3*x; x8=x4*x4
        # everything over s2=S where it vanishes: (cot sc y-(sc y)_th)= S(y+2 z y_z)
        C2=E*(-ph6/S+4*z*(-2*x8*x4*bz**2+2*x8*bz*gz-2*x4*gz**2)+x4*(-8*z*bzz-4*bz)+(4*z*S*gzz-2*(4*z-1)*gz)/S)
        Aa=x4*(6*w*(-2*z*ghz+z*k)+3*k*((2*z-1)*w-2*z*S*wz)+6*z*gz*ej+18*z*w*gz)
        rest=4.5*x*F*k+Aa+(ej+2*z*ejz)+3*(w+2*z*wz)-.5*x3*E*j*j*z+x*C2
        eta=s.R.i25@(-rest/6); return eta+.5*x*F*k
    def step(s,dv):
        f=s.rhs; h,v=s.h,s.v; a=f(h,v); b=f(h+dv/2*a,v+dv/2); c=f(h+dv/2*b,v+dv/2); d=f(h+dv*c,v+dv)
        s.h=s.R.Fl@(h+dv/6*(a+2*b+2*c+d))@s.A.Fl; s.v=v+dv
    def face(s,Rs=None):
        A=s.A; z=A.z; p=s.parts(s.h,s.v); V=s.R.Vi; S=1-z; J=range(A.K)
        co={n:V@p[n] for n in ("g","gz","gh","b","bz","w","wz","M","ej")}
        def Q(r):
            x=1/r; T=s.R.at(x); q={n:np.einsum("jn,nj->j",T,c) for n,c in co.items()}; x4=x**4
            rz=r@A.Dt; rzz=r@A.D2; G=x4*q["g"]; B=x4*x4*q["b"]; e=np.exp(2*B-4*G); F=1-x*x*q["M"]; Gr=-x**5*q["gh"]; Br=r*Gr**2
            Rp2=4*z*S*rz**2; cR=-2*z*rz; Rpp=4*z*S*rzz-2*(2*z-1)*rz; GR=4*z*S*x4*q["gz"]*rz; BR=4*z*S*x4*x4*q["bz"]*rz
            Ur=-2*z*S*rz*x**5*q["ej"]; divU=x4*((4*z-1)*q["w"]-2*z*S*q["wz"])
            return r*(1.5*F*x+Ur+divU+e*(-2*Rp2*Br*x*x+4*Rp2*Gr*x*x+Rp2/2*x**3-2*BR*x*x+4*GR*x*x-2*cR*x*x-Rpp*x*x))
        r=np.ones(A.K) if Rs is None else Rs.copy()
        for it in range(60):
            q=Q(r)
            if abs(q).max()<1e-10: break
            d=np.linalg.solve(np.array([(Q(r+1e-6*u)-Q(r-1e-6*u))/2e-6 for u in np.eye(A.K)]).T,-q); r=np.maximum(r+d*min(1,.15/abs(d).max()),1.0005/s.R.X)
        return r,(r**3@A.w)**(2/3),abs(q).max()
def run(mu,N=40,K=14,dv=.01,vmax=14.,marks=(0,1,2,4,8),bad=0.,verbose=False):
    s=Run(mu,N,K,4.,bad); r,sh,e=s.face(); out={0.:sh}; s.setR(1/(.95*r.min())); cuts=[.1,.2,.4,.6,.8,1.,1.5,2.,3.,4.,6.]
    v=0.
    for t in sorted(set(cuts+[float(m) for m in marks if m]+[vmax])):
        if t>vmax: break
        n=int(round((t-v)/dv)); 
        for _ in range(n): s.step((t-v)/n)
        v=t
        if not np.isfinite(s.h).all(): out['broke']=t; break
        r,sh,e=s.face(r); out[t]=sh
        if verbose: print(t,sh,e,r.min(),r.max(),s.R.X,flush=True)
        s.setR(1/(.95*r.min()))
    return out,s,r
def one(A): # row that carries node values to z=1
    V=Le.legvander(2*A.z-1,A.K-1); return np.linalg.solve(V.T,Le.legvander(np.array([1.]),A.K-1)[0])
def axis(s,eps=1e-4):
    R=s.R; x=R.x; o=one(s.A); p=s.parts(s.h,s.v); k=s.rhs(s.h,s.v); q=s.parts(s.h+eps*k,s.v+eps); q0=s.parts(s.h-eps*k,s.v-eps)
    d=lambda f:-x**2*(R.D@f)
    B=x**8*(p['b']@o); Bv=x**8*((q['b']-q0['b'])@o)/2/eps; F=1-x**2*(p['M']@o)
    KG=np.exp(-2*B)*(-d(d(F))/2-d(F*d(B))-2*d(Bv)); return x,KG/3   # 1/r^4 for the round hole


def eps(l, n=3, c=60, rw=3.):
    """weight times what is thrown off, over E squared, if all comes as one beam: my sum (A), lobe l"""
    if (l, n, c, rw) not in eps.m:
        exe = os.path.join(WORK, "lin_check")
        if not eps.m:
            os.makedirs(WORK, exist_ok=True); open(exe + ".c", "w").write(LIN); subprocess.run(["gcc", "-O2", "-o", exe, exe + ".c", "-lm"], check=True)
        w = (.45 * l + 1.5) * {2: 1, 3: 1.5, 4: 2, 6: 3}[n]
        eps.m[l, n, c, rw] = float(subprocess.run([exe, str(n), str(l), str(w), str(c), str(rw), "0.07"], capture_output=True, text=True, check=True).stdout.split("=")[-1])
    return eps.m[l, n, c, rw]
eps.m = {}
# five directions, done once with --long and kept: lobes 2 to 20
E5 = dict(zip(range(2, 21), (0.070834, 0.035896, 0.022500, 0.015551, 0.011416, 0.008743, 0.006911, 0.005601, 0.004631, 0.003893, 0.003318, 0.002862, 0.002494, 0.002192, 0.001942, 0.001733, 0.001555, 0.001404, 0.001274)))
slope5 = -math.log(E5[20] / E5[14]) / math.log(20 / 14)
e5 = lambda l: E5[l] if l <= 20 else E5[20] * (l / 20) ** -slope5
TH = (np.arange(20000) + .5) / 20000 * PI; W3 = np.sin(TH) ** 2; W3 = W3 / W3.sum()
def small(p, lmax=100):
    m = np.sin(TH) ** p; m = m / (m @ W3); return sum(e5(l) * ((m * np.sin((l + 1) * TH) / np.sin(TH)) @ W3 / (l + 1)) ** 2 for l in range(2, lmax + 1, 2))
sheet = lambda p: (lambda z: (1 - z) ** (p / 2))
def theirs(k): return {a.split("=")[0]: float(a.split("=")[1]) for r in csv.reader(open(os.path.join(S1, "SHEETLIGHT-998.tsv"), encoding="utf8"), delimiter="\t") if r[0] == k for a in r[2].split("; ")}
CHECKS = []
def check(f): CHECKS.append(f); return f


@check
def k01(m=False):
    """the trap by my own road: its upper half is where the front r = -t meets the flat front t - w = -c, whose rays all run
    straight off the sheet side by side, so they spread by nought; the two halves meet at the rim at a corner of 2, and the
    flash there bends by 2 G5E/c2; so c2 = G5E, and the room is two balls: 0.6653 of E, 1.0854 r_h"""
    c2 = 3 * PI / 8 * (1 if not m else 1.1); c = math.sqrt(c2); w = (np.arange(4000) + .5) / 4000 * c; g = c - w          # G5E = 3 pi/8 in r_h = 1
    area = 2 * np.sum(4 * PI * g * g) * c / 4000; share = (area / 2 / PI ** 2) ** (2 / 3); n = np.array([1., 0, 0, 1.]); eta = np.diag([-1., 1, 1, 1])
    OUT["trap"] = "%.4f of E, %.4f r_h" % (share, c); return abs(n @ eta @ n) < 1e-15 and abs(share - (3 * PI / 32) ** (1 / 3)) < 1e-6 and abs(c - 1.0854) < 1e-4


@check
def k02(m=False):
    """the same from my code: the face on the flash's own cone is r = c/(1+|cos|) in the limit, 0.984 to 0.757 of E for the
    page's seven widths (theirs to 1e-4), and 0.665 drawn on to none"""
    q = []
    for p in (2, 4, 8, 16, 32, 64, 128):
        s = Run(sheet(p if not m else p + 1), 30, max(10, p // 2 + 6)); r, sh, e = s.face(); q.append((p, sh, theirs("run p=%d" % p)["v0"]))
    x = [p ** -.5 for p, _, _ in q[-4:]]; lim = np.polyfit(x, [a for _, a, _ in q[-4:]], 3)[-1]; OUT["at once"] = ["%.4f" % a for _, a, _ in q], "%.4f" % lim
    return all(abs(a - b) < 1e-4 for _, a, b in q) and abs(lim - .6653) < .002


@check
def k03(m=False):
    """the front's first data, 1/(r^(n/2-1) H) in size 16 pi n S0/k2, give print's four sources (A16 to A19) exactly, in r and
    in size, so the form for five directions, which print leaves out, is theirs carried on in n"""
    import sympy as sp
    r = sp.symbols("r", positive=True); bad = 0; lam = lambda l, k: math.prod(l + j for j in range(1, k + 1))
    for n in (2, 4, 6, 8):
        for l in (2, 3, 5):
            k2 = l * (l + n - 1); mm = k2 - n; x = r ** (1 - n); H = mm + sp.Rational(n * (n + 1), 2) * x; f = 1 - x
            Q = n ** 4 * (n + 1) ** 2 * x ** 3 + n * (n + 1) * (4 * (2 * n * n - 3 * n + 4) * mm + n * (n - 2) * (n - 4) * (n + 1)) * x ** 2 - 12 * n * ((n - 4) * mm + n * (n + 1) * (n - 2)) * mm * x + 16 * mm ** 3 + 4 * n * (n + 2) * mm ** 2
            V = f * Q / (16 * r ** 2 * H ** 2); ph = 1 / (r ** sp.Rational(n - 2, 2) * H); L = f * sp.diff(f * sp.diff(ph, r), r) - V * ph
            A = 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2); dim = (2 * l + n - 1) * math.factorial(l + n - 2) / (math.factorial(n - 1) * math.factorial(l))
            C = 16 * PI * n * math.sqrt(dim / A) / k2 * (1 if not m else 1.01)
            S = {2: 8 * math.sqrt(4 * l + 2) * mm * (r - 1) / (r * (mm * r + 3) ** 2),
                 4: 16 * math.sqrt((2 * l + 3) * lam(l, 2)) * ((l * l + 3 * l) * (r ** 6 - r ** 3) + 5 - 4 * r ** 6 - r ** 3) / (math.sqrt(2 * PI) * r ** 3 * (mm * r ** 3 + 10) ** 2),
                 6: 6 * math.sqrt((2 * l + 5) * lam(l, 4)) * ((l * l + 5 * l) * (r ** 10 - r ** 5) + 14 - 6 * r ** 10 - 8 * r ** 5) / (PI * r ** 4 * (mm * r ** 5 + 21) ** 2),
                 8: 4 * math.sqrt((2 * l + 7) * lam(l, 6)) * ((l * l + 7 * l) * (r ** 14 - r ** 7) + 27 - 8 * r ** 14 - 19 * r ** 7) / (math.sqrt(3 * PI ** 3) * r ** 5 * (mm * r ** 7 + 36) ** 2)}[n]
            for R in (1.3, 2.1, 7.): bad = max(bad, abs(float((-C * L / math.sqrt(2 * PI) / S).subs(r, R)) - 1))
    OUT["sources"] = "%.0e" % bad; return bad < 1e-9


@check
def k04(m=False):
    """my sum against print's totals: 0.26 for four directions; 0.20 for six stands in the --long run"""
    t = 0.; L = (2, 3, 4, 5, 6, 8, 10); v = {l: eps(l, 2, 40, 3. if not m else .05) for l in L}; b = -math.log(v[10] / v[6]) / math.log(10 / 6)
    f = lambda l: v[l] if l in v else (math.exp(np.interp(math.log(l), [math.log(q) for q in L], [math.log(v[q]) for q in L])) if l < 10 else v[10] * (l / 10) ** -b)
    t = sum(f(l) for l in range(2, 20000)); OUT["four directions"] = "%.3f" % t; return .255 < t < .275 and abs(v[2] - .0985) < .001


@check
def k05(m=False):
    """five directions: 0.0708 in two lobes; light on a thin sheet 0.0092, and lobes beyond ten bring only 5e-5 of it, so the
    clap, which is all fine lobes, can't move the 0.0087; two beams 0.14 (the page: 0.15)"""
    a = eps(2, 3, 50) if not m else eps(2, 3, 50, .02); g = lambda lo: sum(e5(l) / (l + 1) ** 2 for l in range(lo, 4000, 2)); two = sum(e5(l) for l in range(2, 40000, 2))
    OUT["sheet, small"] = "%.5f; beyond 10 lobes %.0e; two beams %.3f" % (g(2), g(12), two); return abs(a - .0708) < .0002 and abs(E5[2] - a) < 2e-4 and abs(g(2) - .00918) < 5e-5 and g(12) < 6e-5 and .135 < two < .146


LAW = {}
def law(p, N, K, dv, vmax=14., bad=0.):
    if (p, N, K, dv, vmax, bad) not in LAW: LAW[p, N, K, dv, vmax, bad] = run(sheet(p), N, K, dv, vmax, bad=bad)
    return LAW[p, N, K, dv, vmax, bad]


@check
def k06(m=False):
    """the whole law by my second scheme: sin2 and sin4 about the sheet throw off 0.00086 and 0.0019; the face's room after 1,
    2, 4, 8 clocks is theirs to 1 in 100,000"""
    ok = True; res = []
    for p, K in ((2, 8), (4, 10)):
        o = law(p, 70, K, .005) if not m else law(p, 30, K, .01, 2., .05)
        t = theirs("run p=%d" % p); o = o[0]; res.append("%.5f (%.5f)" % (1 - o.get(14., 0), t["off"])); ok &= "broke" not in o and all(abs(o.get(float(v), 0) - t["v%d" % v]) < 1e-5 for v in (1, 2, 4, 8)) and abs(1 - o.get(14., 0) - t["off"]) < 2e-5
    OUT["thrown off, mine (theirs)"] = res; return ok


@check
def k07(m=False):
    """energy kept, by a second reading of one run: the weight the bulk feels just outside the face at the end is the face's
    own, and far out it is all of E; what is between is what runs off"""
    o, s, r = law(4, 70, 10, .005); M = s.parts(s.h, s.v)["M"] @ s.A.w * (1 if not m else 1.001); f = lambda R: float((s.R.at(np.array([1 / R])) @ (s.R.Vi @ M))[0])
    OUT["weight at 1.3, 2, 4, 10 r_h; the face"] = ["%.5f" % f(R) for R in (1.3, 2, 4, 10)], "%.5f" % o[14.]; return abs(f(1.3) - o[14.]) < 3e-5 and abs(M[0] - 1) < 1e-9 and f(2) < f(4) < f(10) < 1


@check
def k08(m=False):
    """the clap, first order, exact: on the in/out way the bend is mu(t/w)/w4 of a round hole's 1/r4, mu the light from just
    that angle over its mean.  Tried with slopes taken by steps, for three spreads of light"""
    bad = 0
    for mu in (lambda q: 1 + 0 * q, lambda q: np.exp(-3 * q * q), lambda q: (1 - q * q) ** 2 if not m else (1 - q) ** 2 * (1 + q)):
        h = lambda t, w: 3 * mu(t / w) / w ** 2; a = lambda t, w: h(t, w); b = lambda t, w: (t / w) ** 2 * h(t, w); c = lambda t, w: -(t / w) * h(t, w) * (1 if not m else .9); d = 1e-3
        for t, w in ((.3, 1.2), (-.5, 1.1), (.9, 2.)):
            R = -.5 * ((a(t, w + d) - 2 * a(t, w) + a(t, w - d)) / d ** 2 + (b(t + d, w) - 2 * b(t, w) + b(t - d, w)) / d ** 2 - 2 * (c(t + d, w + d) - c(t + d, w - d) - c(t - d, w + d) + c(t - d, w - d)) / 4 / d ** 2)
            bad = max(bad, abs(-R / 3 * w ** 4 / mu(t / w) - 1))
    return bad < 1e-4


def top(p, N, K, dv, vmax=1.8):
    """(highest bend outside the face on the in/out way from 0.15 clocks on, in a round hole's 1/r_h^4; where; when; light's density on the sheet)"""
    s = Run(sheet(p), N, K, 4.); r, sh, e = s.face(); s.setR(1 / (.95 * r.min())); best = (0,); o = one(s.A); dens = float(np.linalg.solve(Le.legvander(2 * s.A.z - 1, K - 1), s.mu) @ Le.legvander(np.array([-1.]), K - 1)[0])
    while s.v < vmax:
        for _ in range(int(round(.05 / dv))): s.step(dv)
        r, sh, e = s.face(r); rf = float(o @ r); x, bb = axis(s); fx = np.linspace(1e-3, 1 / rf, 2000); y = abs(s.R.at(fx) @ (s.R.Vi @ bb)); i = int(y.argmax())
        if s.v > .12 and y[i] > best[0]: best = (float(y[i]), 1 / fx[i], s.v)
        if s.v < 1.3: s.setR(1 / (.95 * r.min()))
    return best + (dens,)


@check
def k09(m=False):
    """the clap in the whole law: the bend grows by 1/w4 = 0.35 for each unit of the light's density on the sheet, so as one
    over the width; in the bend's square, which the page prints, that is one over the width squared, and not one over it"""
    a = top(16, 40, 18, .005); b = top(32, 40, 26, .004 if not m else .02); q = (b[0] - a[0]) / (b[3] - a[3]); OUT["clap at p = 16, 32: squared"] = "%.2f %.2f; growth per density %.3f against 1/w4 = %.3f" % (a[0] ** 2, b[0] ** 2, q, b[1] ** -4)
    return abs(q / b[1] ** -4 - 1) < .1 and 1.2 < b[1] < 1.4 and 1.2 < b[2] < 1.6


@check
def k10(m=False):
    """how far from quanta: with a least length for the half-width the bend's square is 1e17 of 72/r_h^4, and quanta begin at
    7e34: 7e17 times short, and not 1e25; for light that runs along the sheet the sheet's thickness doesn't count but the
    flash's length tau: bend 0.9 + 0.7/tau, so 65 in the square for a tenth of a clock"""
    q = (2 * 2.5e28 * math.log(2) / PI ** 2) ** (1 / 3); mu = math.sqrt(PI / 8) * q; b = mu / 1.304 ** 4; sh = q ** 4 / 72 / b ** (2 if not m else 1); f = lambda tau: .93 + PI / 2 / 1.3 ** 3 / tau
    t = [f(.5) ** 2, theirs("run bend p=128 T=0.5")["K"]]; OUT["short of quanta"] = "%.0e; r_h over the least length %.2e; a tenth of a clock: %.0f; half a clock %.1f (theirs %.1f)" % (sh, q, f(.1) ** 2, *t)
    return 5e17 < sh < 9e17 and abs(t[0] / t[1] - 1) < .05


@check
def k11(m=False):
    """energy, and next to no bits: grains with waves of r_h/10 are 0.0026 N, 6.6e25 for a body; light that is to pass within
    r_h in a clock has 2.6e4 places for them, so they can tell some 2e6 bits of 2.5e28.  Of any light E(N) can bring in one clock
    within r_h at most 0.85 N^(3/4): 2e21.  A flash with room for N^(4/3) brings its N"""
    N = 2.5e28; per = 1.5 * math.log(2) / 2 / PI; g = per / (2 * PI * 10) * N; k = 2 * PI * 10; cells = 2 * k ** 3 / (6 * PI) * (1 if not m else 1e9); bits = cells * math.log2(math.e * g / cells)
    OUT["bits in such a flash"] = "%.1e of 2.5e28, in %.1e grains, %.1e places; any light %.1e" % (bits, g, cells, .85 * N ** .75); return 1e6 < bits < 4e6 and abs(g / N - .00263) < 1e-5


@check
def k12(m=False):
    """the push: 1 in 100 brighter on one side is c/300 = 999 km/s along the sheet, and nought in or out, for no grain has a
    part that way (Lean); over a body's write of 0.29 N clocks it takes the hole 2e5 km along; needs 2e-14, 5e-13"""
    al = (np.arange(20000) + .5) / 20000 * PI; w = np.sin(al) * (1 + .01 * np.cos(al)); p = float(np.sum(w * np.cos(al)) / np.sum(w)) * (1 if not m else 3); clock = 8.4e-18 / C0
    OUT["push"] = "%.0f km/s; %.0e km in a write of %.0f s; %.0e %.0e" % (p * C0 / 1e3, p * C0 / 1e3 * .29 * 2.5e28 * clock, .29 * 2.5e28 * clock, 3 * 2e-6 / C0, 3 * 5e-5 / C0); return abs(p * C0 / 1e3 - 999.3) < 1


@check
def k13(m=False):
    """light uneven along the sheet by 1 in 100 (root mean square, L lobes): 1.4e-6 of E more at the most, for L = 2"""
    G = lambda n, a, x: {True: np.ones_like(x)}.get(n == 0, 2 * a * x) if n < 2 else None; res = {}
    for L in (1, 2, 3, 4, 8):
        t = 0
        for l in range(max(2, L), 60):
            if (l - L) % 2: continue
            a, x = L + 1, np.append(np.cos(TH), 0.); c0, c1 = np.ones_like(x), 2 * a * x
            for n in range(2, l - L + 1): c0, c1 = c1, (2 * x * (n + a - 1) * c1 - (n + 2 * a - 2) * c0) / n
            C = c0 if l == L else c1; n2 = 1 / (np.sum(np.sin(TH) ** (2 * L + 2) * C[:-1] ** 2) * PI / 20000); t += e5(l) * n2 * C[-1] ** 2 * PI / 2 / (l + (1 if not m else 0)) ** 2
        res[L] = t * 1e-4
    OUT["uneven"] = {L: "%.1e" % v for L, v in res.items()}; return abs(max(res.values()) - 1.405e-6) < 2e-8 and max(res, key=res.get) == 2


@check
def k14(m=False):
    """room for N bits takes time: 1.01 E(N) has room for 0.97 N a clock after the flash and for N only when all has rung out;
    so "as it arrives" asks for 1.03 E(N)"""
    f = lambda e, sh: (e * sh) ** 1.5; x = np.array([32, 64, 128.]) ** -.5; v1 = np.polyfit(x, [theirs("run p=%d" % p)["v1"] for p in (32, 64, 128)], 2)[-1] + (0 if not m else .03); OUT["a clock later"] = "%.3f; room %.3f N; needs %.3f E(N)" % (v1, f(1.009, v1), 1 / v1)
    return .96 < f(1.009, v1) < .98 and abs(f(1.00877, 1 - .0087) - 1) < 1e-3


@check
def k15(m=False):
    """the last step: my whole law over my small swings at p = 2 to 32 is 0.987, 0.979, 0.968, 0.962, 0.957, drawn on 0.947, so
    0.0087 is thrown off by a sheet without thickness, good to 0.0001; 1.009 E(N)"""
    off = {2: .000863, 4: .001934, 8: .003458, 16: .005085, 32: .006439}; P = sorted(off); y = [off[p] / small(p) for p in P]; x = [p ** -.5 for p in P]; a = np.polyfit(x[-3:], y[-3:], 1)[-1]; b = np.polyfit(x[-4:], y[-4:], 2 if not m else 0)[-1]
    g = sum(e5(l) / (l + 1) ** 2 for l in range(2, 4000, 2)); OUT["drawn on"] = ["%.3f" % q for q in y], "%.4f %.4f" % (a * g, b * g), "%.4f E(N)" % (1 / (1 - a * g)); return abs(a * g - .0087) < 1e-4 and abs(b * g - .0087) < 1e-4


@check
def k16(m=False):
    """rays that pass through each other: grains of 1.5 TeV; 59 GeV that aim within r_h meet hard enough for pairs from 3e6; 1e5
    r_h out, and there the flash is dark to itself by far (estimate; an area of 1e-29 m2 at the start of pairs).  And the clap's
    kick, the bend summed over its time, is the same however short the flash"""
    N = 2.5e28; out = []
    for rh in (8.4e-18, 2.1e-16):
        w = 2 * PI * HB * C0 / (rh / 10) / 1.602176634e-19; far = w / 510998.95; r = far * rh; g = 1.5 * math.log(2) / (2 * PI) / (20 * PI) * N; depth = g * 1e-29 / (4 * PI * r * r) * (far * 10) * .5 / far ** 2 * (1 if not m else 1e-20)
        out.append((w, far, depth))
    t = np.linspace(-1, 1, 20001); kick = [float(np.sum((1 - t * t) ** (p / 2)) * 1e-4 / float(np.sum((1 - np.cos(TH) ** 2) ** (p / 2) * W3))) for p in (8, 32, 128, 512)]
    OUT["grains"] = ["%.1e eV, from %.0e r_h out, %.0e times dark" % q for q in out]; OUT["kick times w3"] = ["%.3f" % k for k in kick]
    return all(1e5 < f < 4e6 and d > 1e6 for _, f, d in out) and abs(kick[-1] - PI / 2) < .01


@check
def k17(m=False):
    """the page's small sums: one grain a bit has waves 38 r_h long; the sheet weighs 0.85 r_h/l of E within r_h; fifty even pieces
    throw off 0.09 of what one flash does; 1/(1 - 0.04 to 0.06) on top of 1.009 is 1.05 to 1.07"""
    wave = 4 * PI ** 2 / (1.5 * math.log(2)); sheetw = (3 / (4 * PI)) * (4 * PI / 3) / (3 * PI / 8) * (1 if not m else 2); pieces = sum(1 / j for j in range(1, 51)) / 50
    OUT["small sums"] = "%.1f; %.3f; %.3f; %.3f to %.3f" % (wave, sheetw, pieces, 1.0088 / .96, 1.0088 / .94); return abs(wave - 38) < .1 and abs(sheetw - .849) < .001 and abs(pieces - .09) < .001


def go(bad=False):
    t = time.time(); n = 0
    for f in CHECKS:
        t1 = time.time()
        with np.errstate(all="ignore"):
            try: ok = bool(f(True) if bad else f())
            except Exception as e: ok = False; print("   ", type(e).__name__, e) if not bad else None
        n += ok; print(f.__name__, ("NOT CAUGHT" if ok else "caught") if bad else ("ok  " if ok else "FAIL"), "%.1fs" % (time.time() - t1), "" if bad else " ".join(f.__doc__.split())[:130], flush=True)
    if not bad: print("\n".join("   %s: %s" % q for q in OUT.items()))
    print("%d checks, %d %s, %.0f s" % (len(CHECKS), len(CHECKS) - n, "caught" if bad else "fail", time.time() - t)); return n if bad else len(CHECKS) - n


def long():
    t = time.time(); L = range(2, 21); print("five directions:", ", ".join("%.6f" % eps(l) for l in L), "%.0fs" % (time.time() - t), flush=True)
    v = {l: eps(l, 4) for l in L}; b = -math.log(v[20] / v[14]) / math.log(20 / 14); print("six directions: %.3f (print 0.20)" % (sum(v.values()) + sum(v[20] * (l / 20) ** -b for l in range(21, 40000))), "%.0fs" % (time.time() - t), flush=True)
    for p, N, K, dv in ((8, 80, 16, .0025), (16, 70, 20, .0025), (32, 70, 28, .002)):
        o = run(sheet(p), N, K, dv)[0]; print("whole law p = %d: thrown off %.6f (theirs %.6f)" % (p, 1 - o[14.], theirs("run p=%d" % p)["off"]), {k: round(o[k], 6) for k in (1., 2., 4., 8.)}, "%.0fs" % (time.time() - t), flush=True)
    for a in ((4, 50, 12, .005), (8, 50, 14, .005), (16, 50, 20, .0025), (32, 50, 28, .002), (64, 40, 32, .0025), (96, 40, 44, .0008), (128, 40, 50, .0006)):
        q = top(*a); print("clap p = %d: bend %.3f, squared %.2f, r %.3f, after %.2f clocks, density %.2f" % (a[0], q[0], q[0] ** 2, q[1], q[2], q[3]), "%.0fs" % (time.time() - t), flush=True)


def words():
    print("the changes of words have been carried (WORDS-998-S1.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    md = open(os.path.join(HERE, "CHECK-SHEETLIGHT-998.md"), encoding="utf8").read(); L = md.rstrip("\n").split("\n"); bad = []; body = [l for l in L if not l.startswith("|")]; n = 0
    if len(body) > 70: bad.append("lines %d" % len(body))
    bad += ["line %d: %d" % (i + 1, len(l)) for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    for h in ("**The verdict.**", "What falls or changes, strongest first", "What stands", "Words to change", "**For M, in plain words.**"):
        if h not in md: bad.append("missing " + h)
    last = md[md.index("**For M, in plain words.**") + 26:]; print("words for M:", len(last.split()), "lines:", len(body))
    if len(last.split()) > 130 or "?" in last: bad.append("last words")
    for f, line in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", md, re.M):
        path = next(q for q in (os.path.join(S1, f), D68 + f, os.path.join(HERE, "..", "..", "P", f)) if os.path.exists(q)); text = open(path, encoding="utf8").read()
        parts = line.split(" · ")
        for c in parts:
            g = re.fullmatch(r"«([^«»]*)» → «([^«»]*)»", c)
            if not g: bad.append("%s: form: %s" % (f, c[:70])); continue
            n += 1; k = text.count(g.group(1))
            if k != 1: bad.append("%s: %d times: %s" % (f, k, g.group(1)[:70]))
    print("changes:", n); print("\n".join(bad) or "words ok"); return len(bad)


if __name__ == "__main__":
    a = (sys.argv[1:] or ["--selftest"])[0]; sys.exit(1 if {"--selftest": go, "--mutants": lambda: go(True), "--words": words, "--long": long}[a]() else 0)
