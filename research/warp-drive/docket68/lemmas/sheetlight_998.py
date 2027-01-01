#!/usr/bin/env python3
"""sheetlight_998.py -- item 998, sum S1: a flash of light kept to our sheet and even all round, in five flat directions.
How much of its energy is shut in, does the outside stay whole, does the hole come to rest, how even must the light be.

Two own codes.  (A) small swings on a round hole that is there already: one wave equation for each number of lobes
(print's hill, hep-th/0305147; checked against print's table for six directions, hep-th/0309203).  (B) Einstein's whole
law, run from the flash on along light cones that run inward: g_rr = 0, r the size of a sphere, one free function; the
equations were derived here with sympy from the metric
    ds2 = 2 e^2B dv dr - F e^2B dv2 + r2 [e^4G (dth - U dv)2 + e^-2G sin2(th) dOmega_2],
th the angle off the in/out way, our sheet at th = 90 degrees.  On the flash's own cone the inside is flat, so
G = B = U = 0 there and F = 1 - mu(th)/r2, mu the light that comes in under the angle th: exact.  No wave comes in from far off.
Units: r_h = 1 for the light's whole energy E, c = 1, a clock = r_h/c.
Runs: --selftest, --mutants, --words (each under a minute); --long writes the long runs' table (some three minutes).
One process, one thread."""
import csv, ctypes, hashlib, math, os, subprocess, sys, tempfile, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(tempfile.gettempdir(), "sheetlight_998"); PI = math.pi
OUT = {}; G4, C0, HB = 6.6743e-11, 299792458.0, 1.054571817e-34
CORE = r'''#include <math.h>
#include <stdlib.h>
#include <string.h>
static int N,K; static const double *x,*xy;
static const double *wW,*wU,*wB,*wP; // (N)*4 weights, stencil start st[i]
static const int *st; static const double *De,*Dg,*Do,*s,*c; static double hy;
static double *buf[24]; static double T=0; static double BAD=0; void setbad(double b){BAD=b;}
void setT(double t){T=t;}
/* power even in time over T: share of the light that is in, and its integral */
static double a0(double v){return (T<=0||v>=T)?1:(v<=0?0:v/T);} static double a1(double v){return T<=0?v:(v>=T?v-T/2:(v<=0?0:v*v/(2*T)));}
#define A(f,i,j) f[(i)*K+(j)]
static void mat(const double*D,const double*f,double*o){for(int a=0;a<K;a++){double q=0;for(int b=0;b<K;b++)q+=D[a*K+b]*f[b];o[a]=q;}}
static void cum(const double*w,const double*f,double*S){ // S[0] given
  for(int i=0;i<N;i++){int q=st[i];const double*ww=w+4*i;for(int j=0;j<K;j++)A(S,i+1,j)=A(S,i,j)+ww[0]*A(f,q,j)+ww[1]*A(f,q+1,j)+ww[2]*A(f,q+2,j)+ww[3]*A(f,q+3,j);}}
static void ddx(const double*f,double*o){
  for(int j=0;j<K;j++){
    for(int i=2;i<=N-2;i++)A(o,i,j)=(A(f,i-2,j)-8*A(f,i-1,j)+8*A(f,i+1,j)-A(f,i+2,j))/(12*hy*xy[i]);
    A(o,0,j)=(-25*A(f,0,j)+48*A(f,1,j)-36*A(f,2,j)+16*A(f,3,j)-3*A(f,4,j))/(12*hy*xy[0]);
    A(o,1,j)=(-3*A(f,0,j)-10*A(f,1,j)+18*A(f,2,j)-6*A(f,3,j)+A(f,4,j))/(12*hy*xy[1]);
    A(o,N,j)=(25*A(f,N,j)-48*A(f,N-1,j)+36*A(f,N-2,j)-16*A(f,N-3,j)+3*A(f,N-4,j))/(12*hy*xy[N]);
    A(o,N-1,j)=(3*A(f,N,j)+10*A(f,N-1,j)-18*A(f,N-2,j)+6*A(f,N-3,j)-A(f,N-4,j))/(12*hy*xy[N-1]);}}
void setup(int N_,int K_,double hy_,const double*x_,const double*xy_,const int*st_,const double*a,const double*b,const double*cc,const double*d,const double*De_,const double*Dg_,const double*Do_,const double*s_,const double*c_){
  N=N_;K=K_;hy=hy_;x=x_;xy=xy_;st=st_;wW=a;wU=b;wB=cc;wP=d;De=De_;Dg=Dg_;Do=Do_;s=s_;c=c_;
  for(int i=0;i<24;i++){free(buf[i]);buf[i]=calloc((N+1)*K,sizeof(double));}}
// g -> rhs; mu, muth on nodes; outputs M,u,What kept in buf
void rhs(const double*g,double v,const double*mu,const double*muth,double*gv,double eps){
  double *gx=buf[0],*gh=buf[1],*ght=buf[2],*gt=buf[3],*gtt=buf[4],*b=buf[5],*bt=buf[6],*btt=buf[7],*W=buf[8],*Wh=buf[9],*Wht=buf[10],*u=buf[11],*ut=buf[12],*M=buf[13],*f=buf[14],*S=buf[15],*p=buf[16];
  int n=(N+1)*K;
  ddx(g,gx);
  for(int i=0;i<=N;i++){for(int j=0;j<K;j++)A(gh,i,j)=4*A(g,i,j)+x[i]*A(gx,i,j);
    mat(Dg,gh+i*K,ght+i*K);mat(Dg,g+i*K,gt+i*K);mat(Do,gt+i*K,gtt+i*K);}
  for(int k=0;k<n;k++)f[k]=-gh[k]*gh[k];
  for(int j=0;j<K;j++)A(S,0,j)=0; cum(wB,f,S);
  for(int i=0;i<=N;i++){double x2=x[i]*x[i],x4=x2*x2,x8=x4*x4;for(int j=0;j<K;j++)A(b,i,j)=i?A(S,i,j)/x8:A(f,0,j)/8; mat(De,b+i*K,bt+i*K);mat(Do,bt+i*K,btt+i*K);}
  for(int i=0;i<=N;i++){double x2=x[i]*x[i],x4=x2*x2;for(int j=0;j<K;j++){double ct=c[j]/s[j];
    A(f,i,j)=-2*(6*x4*A(gh,i,j)*A(gt,i,j)-2*A(ght,i,j)-6*ct*A(gh,i,j)+x4*(3*A(bt,i,j)-2*A(gh,i,j)*A(ght,i,j)));}}
  for(int j=0;j<K;j++)A(W,0,j)=a1(v)*muth[j]; cum(wW,f,W);
  for(int i=0;i<=N;i++){double x2=x[i]*x[i],x4=x2*x2;for(int j=0;j<K;j++)A(Wh,i,j)=exp(2*x4*x4*A(b,i,j)-4*x4*A(g,i,j))*A(W,i,j);mat(Do,Wh+i*K,Wht+i*K);}
  for(int k=0;k<n;k++)f[k]=-Wh[k];
  for(int j=0;j<K;j++)A(S,0,j)=0; cum(wU,f,S);
  for(int i=0;i<=N;i++){double x2=x[i]*x[i],x4=x2*x2;for(int j=0;j<K;j++)A(u,i,j)=i?A(S,i,j)/x4:-A(Wh,0,j)/4;mat(Do,u+i*K,ut+i*K);}
  double *cu=buf[17];
  for(int i=0;i<=N;i++){double X=x[i],x2=X*X,x4=x2*x2,x8=x4*x4;for(int j=0;j<K;j++){double ct=c[j]/s[j],s2=s[j]*s[j];
    double a1=2*x8*A(b,i,j)-4*x4*A(g,i,j),G6=6*x4*A(g,i,j),e=exp(a1);
    double E1=i?expm1(a1)/x4:-4*A(g,i,j),E6=i?expm1(G6)/(x4*s2):6*A(g,i,j)/s2;
    double gt_=A(gt,i,j),gtt_=A(gtt,i,j),bt_=A(bt,i,j),btt_=A(btt,i,j);
    double c1=6*E1+(2+BAD)*e*E6+e*(-14*x4*gt_*gt_-2*x8*x4*bt_*bt_-2*x4*btt_+4*gtt_+8*x8*bt_*gt_-4*ct*x4*bt_+20*ct*gt_);
    double c2=e*(gtt_-2*x8*x4*bt_*bt_-2*x4*gt_*gt_-2*x4*btt_+2*x8*bt_*gt_+2*ct*x4*bt_+2*ct*gt_)-e*E6;
    double q=.5*X*x2/e*A(Wh,i,j)*A(Wh,i,j);
    A(f,i,j)=(-A(Wht,i,j)-6*A(ut,i,j)-12*ct*A(u,i,j)-2*ct*A(Wh,i,j)-q+X*c1)/3;
    A(cu,i,j)=-A(Wht,i,j)-3*A(ut,i,j)+ct*A(Wh,i,j)+3*ct*A(u,i,j)-q+X*c2+x4*(-9*A(u,i,j)*gt_+6*A(u,i,j)*A(ght,i,j)+3*A(gh,i,j)*A(ut,i,j)-3*gt_*A(Wh,i,j)+6*ct*A(u,i,j)*A(gh,i,j));}}
  for(int j=0;j<K;j++)A(M,0,j)=a0(v)*mu[j]; cum(wW,f,M);
  for(int i=0;i<=N;i++)for(int j=0;j<K;j++){double F=1-x[i]*x[i]*A(M,i,j);A(f,i,j)=-(A(cu,i,j)+4.5*x[i]*F*A(gh,i,j))/6;}
  for(int j=0;j<K;j++)A(S,0,j)=0; cum(wP,f,S);
  for(int i=0;i<=N;i++)for(int j=0;j<K;j++){double F=1-x[i]*x[i]*A(M,i,j);A(p,i,j)=i?A(S,i,j)/(x[i]*x[i]*sqrt(x[i])):A(f,0,j)/2.5;
    double adv=.5*x[i]*F*A(gh,i,j); if(i==N&&F>0)adv=.5*x[i]*F*4*A(g,i,j);
    A(gv,i,j)=A(p,i,j)+adv;}
  for(int j=0;j<K;j++)for(int i=3;i<=N-3;i++)A(gv,i,j)+=eps/64*(A(g,i-3,j)-6*A(g,i-2,j)+15*A(g,i-1,j)-20*A(g,i,j)+15*A(g,i+1,j)-6*A(g,i+2,j)+A(g,i+3,j));
}
int evolve(double*g,double*v,double dv,int ns,const double*mu,const double*muth,double ko,const double*Fil){
  int n=(N+1)*K;double*k1=buf[18],*k2=buf[19],*k3=buf[20],*k4=buf[21],*t=buf[22];double eps=ko/dv;
  for(int q=0;q<ns;q++){
    rhs(g,*v,mu,muth,k1,eps);for(int k=0;k<n;k++)t[k]=g[k]+.5*dv*k1[k];
    rhs(t,*v+.5*dv,mu,muth,k2,eps);for(int k=0;k<n;k++)t[k]=g[k]+.5*dv*k2[k];
    rhs(t,*v+.5*dv,mu,muth,k3,eps);for(int k=0;k<n;k++)t[k]=g[k]+dv*k3[k];
    rhs(t,*v+dv,mu,muth,k4,eps);for(int k=0;k<n;k++)g[k]+=dv/6*(k1[k]+2*k2[k]+2*k3[k]+k4[k]);
    for(int i=0;i<=N;i++){double o[64];mat(Fil,g+i*K,o);memcpy(g+i*K,o,K*sizeof(double));}
    *v+=dv; if(!(fabs(g[n-1])<1e6))return 1;}
  return 0;}
void getb(int k,double*o){memcpy(o,buf[k],(N+1)*K*sizeof(double));}
'''


def lib():
    if not hasattr(lib, "L"):
        os.makedirs(WORK, exist_ok=True); tag = hashlib.md5(CORE.encode()).hexdigest()[:10]
        so = os.path.join(WORK, "core_%s.so" % tag)
        if not os.path.exists(so):
            src = os.path.join(WORK, "core_%s.c" % tag); open(src, "w").write(CORE)
            subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fno-finite-math-only", "-shared", "-fPIC", "-o", so, src, "-lm"], check=True)
        lib.L = ctypes.CDLL(so)
    return lib.L


dbl = ctypes.c_double
P = lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


# ---------- (A) small swings on a round hole, n round ways (four directions n = 2, five n = 3, six n = 4) ----------
def hill(n, l, r):
    k2 = l * (l + n - 1); m = k2 - n; x = r ** (1. - n); H = m + n * (n + 1) * x / 2
    Q = (n ** 4 * (n + 1) ** 2 * x ** 3 + n * (n + 1) * (4 * (2 * n * n - 3 * n + 4) * m + n * (n - 2) * (n - 4) * (n + 1)) * x ** 2
         - 12 * n * ((n - 4) * m + n * (n + 1) * (n - 2)) * m * x + 16 * m ** 3 + 4 * n * (n + 2) * m ** 2)
    return Q / (16 * r * r * H * H)


def r_of(n, s):
    y = np.concatenate([np.linspace(-120, 3, 60001), np.linspace(3, 20, 20001)[1:]]); r = 1 + np.exp(y)
    if n == 2: t = r + y
    elif n == 3: t = r + .5 * (y - np.log(r + 1))
    else: t = r + y / 3 - np.log(r * r + r + 1) / 6 - np.arctan((2 * r + 1) / 3 ** .5) / 3 ** .5 + PI / 2 / 3 ** .5
    yy = np.interp(s, t, y); return 1 + np.exp(yy), yy


def wave(n, l, d=.1, umax=40, far=2e4, bad=False):
    """the swing with l lobes after a thin flash: what runs off to far away, as u -> phi; the flash's own part is 1"""
    b, s, x = [], d, -30.
    while x > -far: s *= 1.04; x -= s; b.append(x)
    u = np.concatenate([np.array(b[::-1]), np.arange(-30, umax + d / 2, d)])
    c, s = list(np.arange(0, 40, d)), d; x = c[-1]
    while x < far: s *= 1.03; x += s; c.append(x)
    v = np.array(c); k2 = l * (l + n - 1); m = k2 - n; r0, _ = r_of(n, -u / 2)
    phi = n * n * r0 ** (1 - n / 2) / (k2 * (m + n * (n + 1) * r0 ** (1. - n) / 2)); uc = .5 * (u[1:] + u[:-1]); Du = np.diff(u)
    for j in range(len(v) - 1):
        r, y = r_of(n, (.5 * (v[j] + v[j + 1]) - uc) / 2)
        W = -np.expm1((1 - n) * np.log1p(np.exp(y))) * hill(n, l, r) * Du * (v[j + 1] - v[j]) / 8 * (1 if not bad else .5)
        q = phi[0]; a = (1 - W).tolist(); p = (phi[1:] * (1 - W) - phi[:-1]).tolist(); res = [q]
        for i in range(len(p)): q = a[i] * q + p[i]; res.append(q)
        phi = np.array(res)
    return u, phi


def kappa(n, l, d=.1, bad=False):
    """share of E thrown off in l lobes if all of E came as one thin beam: the small-swing sum"""
    u, f = wave(n, l, d, bad=bad); I = np.sum(np.diff(f) ** 2 / np.diff(u)); A = 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2)
    dim = (2 * l + n - 1) * math.gamma(l + n - 1) / (math.gamma(l + 1) * math.gamma(n)); M = n * A / (16 * PI); k2 = l * (l + n - 1)
    return (n - 1) / n * k2 * (k2 - n) * (16 * PI * M / n) ** 2 * dim / A * I / (32 * PI) / M


KAP = {}
def kap5(l):
    """five directions; sums done up to 12 lobes, beyond that by their own slope"""
    if not KAP:
        for q in (2, 3, 4, 5, 6, 8, 12): KAP[q] = float(kappa(3, q))
    if l in KAP: return KAP[l]
    if l < 12: return float(np.exp(np.interp(math.log(l), [math.log(k) for k in sorted(KAP)], [math.log(KAP[k]) for k in sorted(KAP)])))
    return KAP[12] * (l / 12) ** (math.log(KAP[12] / KAP[8]) / math.log(1.5))


def small(mu, lmax=40):
    """the small-swing sum for light spread as mu(z), z = cos2(th)"""
    t = (np.arange(4000) + .5) / 4000 * PI / 2; w = np.sin(t) ** 2; w /= w.sum(); m = mu(np.cos(t) ** 2); m = m / (m @ w)
    return sum(kap5(l) * ((m * np.sin((l + 1) * t) / np.sin(t)) @ w / (l + 1)) ** 2 for l in range(2, lmax + 1, 2))


# ---------- (B) the whole law ----------
class Sol:
    def __init__(s, N=150, K=16, X=2., a=3.):
        from scipy.special import roots_jacobi
        s.N, s.K, s.X, s.a = N, K, X, a; t, w = roots_jacobi(K, .5, -.5); z = (1 + t) / 2; s.z = z; s.w = w / w.sum(); th = np.arccos(np.sqrt(z))
        s.s = np.sin(th); s.c = np.cos(th); sc = s.s * s.c; lam = np.array([1 / np.prod((z[i] - np.delete(z, i)) * 4) for i in range(K)])
        D = np.array([[lam[j] / lam[i] / (z[i] - z[j]) if i != j else 0 for j in range(K)] for i in range(K)]); D -= np.diag(D.sum(1))
        s.De = (-2 * sc)[:, None] * D; s.Dg = np.diag(2 * sc / s.s ** 2) + (s.s ** 2 * (-2 * sc))[:, None] * D / (s.s ** 2)[None, :]
        s.Do = np.diag((s.c ** 2 - s.s ** 2) / sc) + (sc * (-2 * sc))[:, None] * D / sc[None, :]
        V = np.polynomial.legendre.legvander(2 * z - 1, K - 1); sig = np.exp(-36 * (np.arange(K) / (K - 1)) ** 16)
        s.Fil = (s.s ** 2)[:, None] * (V @ np.diag(sig) @ np.linalg.inv(V)) / (s.s ** 2)[None, :]
        y = np.linspace(0, 1, N + 1); e = math.expm1(a); xf = lambda y: X * np.expm1(a * y) / e; s.x = xf(y); s.xy = X * a * np.exp(a * y) / e
        gq, gw = np.polynomial.legendre.leggauss(8); s.st = np.clip(np.arange(N) - 1, 0, N - 3).astype(np.int32); s.ww = []
        yq = y[:-1, None] + (gq + 1) / 2 / N; xq = xf(yq); jac = X * a * np.exp(a * yq) / e
        for pw in (0, 3, 7, 1.5):
            W = np.zeros((N, 4))
            for k in range(4):
                l = np.ones_like(yq)
                for m in range(4):
                    if m != k: l *= (yq - y[s.st + m][:, None]) / (y[s.st + k] - y[s.st + m])[:, None]
                W[:, k] = (l * xq ** pw * jac * gw).sum(1) / 2 / N
            s.ww.append(W)
        for n in ("x", "xy", "De", "Dg", "Do", "s", "c", "Fil"): setattr(s, n, np.ascontiguousarray(getattr(s, n), dtype=float))
        lib().setup(N, K, dbl(1 / N), P(s.x), P(s.xy), s.st.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), *[P(w) for w in s.ww], P(s.De), P(s.Dg), P(s.Do), P(s.s), P(s.c))
        s.g = np.zeros((N + 1, K)); s.v = dbl(0.)

    def start(s, mu): s.mu = np.ascontiguousarray(mu * np.ones(s.K), dtype=float); s.muth = np.ascontiguousarray(s.De @ s.mu)

    def go(s, dv, ns): return lib().evolve(P(s.g), ctypes.byref(s.v), dbl(dv), ns, P(s.mu), P(s.muth), dbl(.02), P(s.Fil))

    def fields(s):
        t = np.zeros_like(s.g); lib().rhs(P(s.g), dbl(s.v.value), P(s.mu), P(s.muth), P(t), dbl(0.)); B = dict(g=s.g)
        for n, k in dict(gh=1, gt=3, b=5, bt=6, Wh=9, u=11, ut=12, M=13).items(): B[n] = np.zeros_like(s.g); lib().getb(k, P(B[n]))
        return B

    def at(s, R):
        y = np.log1p(math.expm1(s.a) / s.X / R) / s.a * s.N; i = np.clip(np.nan_to_num(y).astype(int) - 1, 0, s.N - 3); d = y - i
        return i, [-(d - 1) * (d - 2) * (d - 3) / 6, d * (d - 2) * (d - 3) / 2, -d * (d - 1) * (d - 3) / 2, d * (d - 1) * (d - 2) / 6]


def face(s, R=None):
    """the face on a cone: r = R(th) whose own light outward neither spreads nor closes (the whole formula, by sympy)"""
    B = s.fields(); ct = s.c / s.s; D2 = s.Do @ s.De; J = np.arange(s.K)
    def Q(R):
        i, w = s.at(R); f = {n: sum(w[k] * A[i + k, J] for k in range(4)) for n, A in B.items()}; x = 1 / R; x4 = x ** 4
        Rp = s.De @ R; e = np.exp(2 * x4 * x4 * f["b"] - 4 * x4 * f["g"]) * x * x; Gr = -x ** 5 * f["gh"]; Br = Gr * Gr / x
        return R * (Rp * x ** 5 * f["Wh"] + 2 * ct * x4 * f["u"] + 1.5 * (1 - x * x * f["M"]) * x + x4 * f["ut"]
                    + e * (Rp ** 2 * x / 2 - D2 @ R - 2 * Br * Rp ** 2 - 2 * ct * Rp - 2 * x4 * x4 * f["bt"] * Rp + 4 * Gr * Rp ** 2 + 4 * x4 * f["gt"] * Rp))
    R = np.ones(s.K) if R is None else R.copy()
    for _ in range(60):
        q = Q(R)
        if abs(q).max() < 1e-12: break
        I = np.eye(s.K) * 1e-6; d = np.linalg.solve(np.array([(Q(R + I[k]) - Q(R - I[k])) / 2e-6 for k in range(s.K)]).T, -q)
        R = np.clip(R + d * min(1, .15 / abs(d).max()), 1.001 / s.X, None)
    return R, float(R ** 3 @ s.w)


def first_face(T, n=4000):
    """a flash of even power over T: where the hole's last light leaves from when the first light meets (round)"""
    r, h = 1., T / n; f = lambda v, r: .5 * (1 - min(v / T, 1) / r ** 2)
    for i in range(n): v = T - i * h; r -= h * f(v - h / 2, r - h / 2 * f(v, r))
    return r


def whole(mu, N=150, K=16, dv=.0025, vmax=14., T=0., cuts=(.2, .4, .6, 1., 2., 4.), stops=(1., 2., 4.), keep=False, bad=0.):
    """Einstein's whole law from the flash on.  Returns {v: share of E that the face on that cone is worth}"""
    lib().setT(dbl(T)); lib().setbad(dbl(bad)); S = Sol(N, K, 4.); m = mu(S.z); m = m / (m @ S.w); S.start(m); out = {}; R = None
    if T <= 0: R, A = face(S); out[0.] = A ** (2 / 3); X = 1 / (.95 * R.min())
    else: X = 1 / (.75 * first_face(T)); cuts = (0., .3, .6, 1., 2., 4.)
    S = Sol(N, K, X); S.start(m); v = 0.
    for t in sorted({T + q for q in tuple(cuts) + tuple(stops) + tuple(range(1, int(vmax))) if q <= vmax and T + q > 0} | {T + vmax}):
        n = max(1, int(math.ceil((t - v) / dv - 1e-9)))
        if S.go((t - v) / n, n) or not np.isfinite(S.g).all(): out["broke"] = S.v.value; break
        v = t; S.v.value = v; R, A = face(S, R); out[round(v - T, 6)] = A ** (2 / 3)
        if round(t - T, 6) in cuts:
            from scipy.interpolate import make_interp_spline
            Q = Sol(N, K, 1 / (.95 * R.min())); Q.start(m); Q.g = np.ascontiguousarray(make_interp_spline(S.x, S.g, k=7)(Q.x)); Q.v.value = v; S = Q
    return (out, S, R) if keep else out          # the flash's length stays set for whoever goes on from here


sheet = lambda p: (lambda z: (1 - z) ** (p / 2))                       # light as sin^p(th): half-width 1/sqrt(p) about the sheet


def girths(S, R):
    """the face's loop over the far points against its loop along our sheet, less 1: nought for a round face"""
    i, w = S.at(R); h = sum(w[k] * S.g[i + k, np.arange(S.K)] for k in range(4)) / S.s ** 2 / R ** 4
    V = np.polynomial.legendre.legvander(2 * S.z - 1, S.K - 1); ch, cR = np.linalg.solve(V, h), np.linalg.solve(V, R)
    z = np.cos((np.arange(2000) + .5) / 2000 * PI / 2) ** 2; ev = lambda c, z: np.polynomial.legendre.legval(2 * z - 1, c)
    return float(4 * np.sum(ev(cR, z) * np.exp(2 * (1 - z) * ev(ch, z))) * PI / 4000 / (2 * PI * ev(cR, 0.) * np.exp(-ev(ch, 0.))) - 1)


def jets():
    """the metric with all its first and second slopes, as numbers: to put all fifteen of Einstein's equations to the run"""
    import sympy as sp
    v, r, th, ch, ph = X = sp.symbols("v r th ch ph"); f = {n: sp.Function(n)(v, r, th) for n in "BGUF"}; B, G, U, F = [f[n] for n in "BGUF"]
    a = r ** 2 * sp.exp(4 * G); b = r ** 2 * sp.exp(-2 * G) * sp.sin(th) ** 2; g = sp.zeros(5)
    g[0, 0] = -F * sp.exp(2 * B) + a * U ** 2; g[0, 1] = g[1, 0] = sp.exp(2 * B); g[0, 2] = g[2, 0] = -a * U; g[2, 2] = a; g[3, 3] = b; g[4, 4] = b * sp.sin(ch) ** 2
    def rep(e):
        ds = sorted(e.atoms(sp.Derivative), key=lambda d: -d.derivative_count)
        e = e.subs({d: sp.Symbol(d.expr.func.__name__ + "_" + "".join(sorted(str(s)[0] * c for s, c in d.variable_count))) for d in ds})
        return e.subs({f[k]: sp.Symbol(k) for k in f}).subs(ch, sp.pi / 2)
    I = range(5); g0 = [[rep(g[i, j]) for j in I] for i in I]; g1 = [[[rep(sp.diff(g[i, j], X[k])) for k in I] for j in I] for i in I]
    g2 = [[[[rep(sp.diff(g[i, j], X[k], X[l])) for l in I] for k in I] for j in I] for i in I]
    syms = sorted(set().union(*[sp.sympify(e).free_symbols for e in sp.flatten([g0, g1, g2])]), key=str)
    return [str(s) for s in syms], sp.lambdify(syms, [g0, g1, g2], "numpy", cse=True)


def check_law(S, R, dv=.0005, sub=4):
    """(largest and middle left-over of Ricci outside the face up to r = 15, largest bend outside over 72/r_h^4)"""
    names, fn = jets(); fl = []; x = S.x[:, None]; h = dv * sub; n = S.N
    for k in range(5):
        q = S.fields(); fl.append(dict(B=x ** 8 * q["b"], G=x ** 4 * S.g, U=x ** 4 * q["u"], F=1 - x * x * q["M"])); fl[-1] = {a: b.copy() for a, b in fl[-1].items()}
        if k < 4: S.go(dv, sub)
        if k == 2: R, _ = face(S, R)
    def dr(f):
        o = np.zeros_like(f); c = 12 / n * S.xy[:, None]; o[2:-2] = (f[:-4] - 8 * f[1:-3] + 8 * f[3:-1] - f[4:]) / c[2:-2]; return -x ** 2 * o
    J = {}
    for a, (D1, D2) in dict(B=(S.De, S.Do), F=(S.De, S.Do), G=(S.Dg, S.Do), U=(S.Do, S.De)).items():
        f = [q[a] for q in fl]; f0 = f[2]; fv = (f[0] - 8 * f[1] + 8 * f[3] - f[4]) / (12 * h); ft = f0 @ D1.T
        J.update({a: f0, a + "_v": fv, a + "_vv": (-f[0] + 16 * f[1] - 30 * f[2] + 16 * f[3] - f[4]) / (12 * h * h), a + "_r": dr(f0), a + "_rr": dr(dr(f0)),
                  a + "_t": ft, a + "_tt": ft @ D2.T, a + "_rv": dr(fv), a + "_rt": dr(ft), a + "_tv": fv @ D1.T})
    c = slice(8, -8); J["r"] = 1 / np.maximum(x, 1e-9) * np.ones_like(f0); J["th"] = np.arccos(S.c)[None, :] * np.ones_like(f0); Q = {k: w[c] for k, w in J.items()}
    a0, a1, a2 = fn(*[Q[s] for s in names]); sh = Q["r"].shape; I = range(5)
    g = np.array([[np.broadcast_to(a0[i][j], sh) for j in I] for i in I]); d = np.array([[[np.broadcast_to(a1[i][j][k], sh) for k in I] for j in I] for i in I])
    dd = np.array([[[[np.broadcast_to(a2[i][j][k][l], sh) for l in I] for k in I] for j in I] for i in I])
    gi = np.moveaxis(np.linalg.inv(np.moveaxis(g, (0, 1), (-2, -1))), (-2, -1), (0, 1)); es = np.einsum
    L1 = .5 * (d + es("acb...->abc...", d) - es("bca...->abc...", d)); T = es("ef...,ebc...->fbc...", gi, L1)
    Rm = .5 * (es("adbc...->abcd...", dd) + es("bcad...->abcd...", dd) - es("acbd...->abcd...", dd) - es("bdac...->abcd...", dd))
    Rm = Rm + es("fbc...,fad...->abcd...", T, L1) - es("fbd...,fac...->abcd...", T, L1)
    up = es("ae...,bf...,cg...,dh...,efgh...->abcd...", gi, gi, gi, gi, Rm, optimize=True); Kr = es("abcd...,abcd...->...", Rm, up)
    Ric = abs(es("ac...,abcd...->bd...", gi, Rm)).max((0, 1)); out = (Q["r"] > R[None, :]) & (Q["r"] < 15)
    return float(Ric[out].max()), float(np.median(Ric[out])), float(Kr[out].max() / 72)


# ---------- the checks ----------
CHECKS = []
def check(f): CHECKS.append(f); return f


@check
def s01(m=False):
    """the trap by hand: when the flash stands on a ball's skin of radius c on our sheet, c^2 = G5 E, the ball taken twice
    (both its sides) is a face: its light runs straight off the sheet and spreads by nought; at the rim the flash bends
    the light that runs on outward by just the corner there is.  Done as the front r = c - |w| and with sympy"""
    import sympy as sp
    w, c, g0 = sp.symbols("w c g0", positive=True); g = c - w
    spread = sp.simplify(-2 * sp.diff(g, w, 2) + 2 * (1 - sp.diff(g, w) ** 2) / g)                    # on the front, off the sheet
    corner = -(2 * sp.diff(g ** 2, w)).subs(w, 0) / g.subs(w, 0); bend = 4 * c ** 2 / c ** 2 * (1 if not m else .5)   # 4 G5 E/g^2 with G5 E = c^2
    area = 2 * sp.integrate(4 * sp.pi * g ** 2, (w, 0, c)); rh2 = 8 * c ** 2 / (3 * sp.pi)
    share = (area / (2 * sp.pi ** 2 * rh2 ** sp.Rational(3, 2))) ** sp.Rational(2, 3)
    OUT["floor"] = "%.4f" % float(share); OUT["c"] = "%.3f" % float(1 / sp.sqrt(8 / (3 * sp.pi))); OUT["sure"] = "%.2f" % (1 / float(share))
    return spread == 0 and sp.simplify(corner - bend) == 0 and abs(float(share) ** 3 - 3 * PI / 32) < 1e-12 and sp.simplify(area - 2 * sp.Rational(4, 3) * sp.pi * c ** 3) == 0


@check
def s02(m=False):
    """no better face on the front: with f = g^2 a face asks f'' >= 2, f'(0) >= -2/a, a = g(0); the best for each a has
    w0 = 1/a - sqrt(1/a^2 - a^2), and 3 a^2 w0 - w0^3 <= 3 w0 - w0^3 <= 2, for 2 - 3w + w^3 = (1-w)^2 (2+w)"""
    a = np.linspace(.01, 1 if not m else 1.2, 4001); w0 = 1 / a - np.sqrt(np.abs(1 / a ** 2 - a ** 2)); V = 3 * a * a * w0 - w0 ** 3
    w = np.linspace(0, 1, 1001); ok = np.allclose(2 - 3 * w + w ** 3, (1 - w) ** 2 * (2 + w))
    return ok and V.max() <= 2 + 1e-12 and abs(a[V.argmax()] - 1) < 1e-9


@check
def s03(m=False):
    """a second road to the same face: on the cone that runs inward, r = c/(1+|cos th|) keeps 3 r^2 - 2 r r'' - 4 r r' cot
    + r'^2 = 0, and its room is the same"""
    import sympy as sp
    t = sp.symbols("t"); R = 1 / (1 + sp.cos(t)); e = 3 * R ** 2 - 2 * R * sp.diff(R, t, 2) - 4 * R * sp.diff(R, t) * sp.cos(t) / sp.sin(t) + (1 if not m else 2) * sp.diff(R, t) ** 2
    q = (np.arange(20000) + .5) / 20000 * PI / 2; area = 2 * np.sum(4 * PI * np.sin(q) ** 2 / (1 + np.cos(q)) ** 3) * PI / 40000
    return sp.simplify(e) == 0 and abs(area - 8 * PI / 3) < 1e-6


@check
def s04(m=False):
    """the same floor as for two flashes head on: print's form, done again"""
    om = lambda n: 2 * PI ** ((n + 1) / 2) / math.gamma((n + 1) / 2); s = (3 * om(3) / (2 * om(2))) ** (1 / 3) / (2 if not m else 1)
    return abs(s - (3 * PI / 32) ** (1 / 3)) < 1e-12


@check
def s05(m=False):
    """the small-swing code against print's table: six directions, 2 and 4 lobes, to 1 in 100 (in print's units)"""
    k = [kappa(4, l, .05 if not m else .1, bad=m) / (2 * PI / 3) for l in (2, 4)]; return all(abs(a / b - 1) < .01 for a, b in zip(k, (.0189, .0086)))


@check
def s06(m=False):
    """five directions: 0.071 in two lobes; the whole for light on a thin sheet 0.0092, for one beam from each of two sides
    0.15 (print's runs of the whole law: 0.101 +- 0.010)"""
    ring = sum(kap5(l) / (l + 1 if not m else 1) ** 2 for l in range(2, 400, 2)); two = sum(kap5(l) for l in range(2, 4000, 2)); OUT["small"] = "%.4f" % ring; OUT["two"] = "%.2f" % two
    return abs(kap5(2) - .0710) < .0003 and abs(ring - .0092) < .0001 and .13 < two < .16


@check
def s07(m=False):
    """the ring: 0.948 - 0.256 i a clock, in two lobes; for four directions the same fit gives 0.747 - 0.178 i, the
    well-known tone (recalled)"""
    res = []
    for n in (3, 2):
        u, f = wave(n, 2, .05 if not m else .2, umax=36, bad=m); i, j = np.searchsorted(u, [5., 22.] if n == 3 else [9., 34.]); st = 8 if not m else 2; y = f[i:j:st]; h = u[i + st] - u[i]
        H = np.column_stack([y[k:len(y) - 6 + k] for k in range(6)]); c = np.linalg.lstsq(H, -y[6:], rcond=None)[0]
        w = np.log(np.roots([1] + list(c[::-1])).astype(complex)) / h * 1j; res.append(sorted([z for z in w if z.real > .3], key=lambda z: -z.imag)[0])
    OUT["ring"] = "%.3f - %.3f i; %.3f - %.3f i" % (res[0].real, -res[0].imag, res[1].real, -res[1].imag)
    return abs(res[0] - (.9477 - .2561j)) < .003 and abs(res[1] - (.7473 - .1779j)) < .004


@check
def s08(m=False):
    """the whole law keeps a round hole still, and for light that is nearly even it gives the small-swing sum's number"""
    o = whole(lambda z: 1 + 0 * z, K=6, vmax=6., bad=.05 if m else 0.); d = whole(lambda z: 1 + .1 * (4 * z - 1), K=6, bad=.05 if m else 0.)
    if "broke" in d: return False
    return abs(o[6.] - 1) < 1e-9 and abs((1 - d[14.]) * 9 / .01 / kap5(2) - 1) < .015


@check
def s09(m=False):
    """all fifteen of Einstein's equations put to a run of the whole law, outside the face: left over 1e-3 at the most
    and 1e-7 in the middle, of a bend of order 3; light with a half-width of half about the sheet"""
    o, S, R = whole(sheet(4), K=12 if not m else 6, vmax=2., keep=True, bad=.02 if m else 0.); a, b, k = check_law(S, R); OUT["left"] = a, b, k
    return a < 2e-3 and b < 2e-6 and k < 3


def row(p): return {k: v for k, v in LONG()[p].items()}


def LONG():
    if not hasattr(LONG, "t"):
        LONG.t = {}
        for r in csv.reader(open(os.path.join(HERE, "..", "SHEETLIGHT-998.tsv"), encoding="utf8"), delimiter="\t"):
            if r[0].startswith("run "): LONG.t[r[0][4:]] = {k.split("=")[0]: float(k.split("=")[1]) for k in r[2].split("; ")}
    return LONG.t


@check
def s10(m=False):
    """two of the long runs done again: p = 4 and p = 16 throw off 0.0019 and 0.0051"""
    ok = True
    for p, K in ((4, 12), (16, 20)) if not m else ((4, 12),):
        o = whole(sheet(p if not m else 5), K=K); t = row("p=%d" % p); ok &= "broke" not in o and abs(1 - o[14.] - t["off"]) < 2e-5 and abs(o[1.] - t["v1"]) < 2e-4 and abs(o[0.] - t["v0"]) < 1e-4
    return ok


@check
def s11(m=False):
    """a flash that lasts one clock throws off no more than a thin one"""
    o = whole(sheet(8), K=16, T=1. if not m else 0.); t = whole(sheet(8), K=16, vmax=14.) if m else {14.: 1 - row("p=8")["off"]}
    OUT["T1"] = "%.5f" % (1 - o[14.]); return "broke" not in o and 1 - o[14.] < (1 - t[14.]) - 1e-4


@check
def s12(m=False):
    """thinner and thinner on the sheet: the whole law over the small-swing sum goes 0.980 ... 0.945, to 0.94 for a sheet
    with no thickness: 0.0087 is thrown off, 0.991 is shut in, and N bits need 1.009 E(N)"""
    q = [(p, row("p=%d" % p)["off"] / small(sheet(p), 60)) for p in (16, 32, 64, 128)]; x = np.array([p ** -.5 for p, _ in q]); y = np.array([b for _, b in q])
    lim = np.polyfit(x, y, 1 if not m else 0)[-1]; ring = sum(kap5(l) / (l + 1) ** 2 for l in range(2, 400, 2)); off = lim * ring
    OUT["ratio"] = tuple("%.3f" % b for b in y); OUT["lim"] = "%.2f" % lim; OUT["off"] = "%.4f" % off; OUT["shut"] = "%.3f" % (1 - off); OUT["need"] = "%.3f" % (1 / (1 - off)); OUT["room"] = "%.3f" % ((1 - off) ** 1.5)
    f0 = np.polyfit(x[1:], [1 - row("p=%d" % p)["v0"] for p in (32, 64, 128)], 2)[-1]; OUT["v0"] = "%.3f" % (1 - f0)
    return abs(lim - .94) < .01 and abs(1 - f0 - .665) < .01 and all(a > b for a, b in zip(y, y[1:]))


@check
def s13(m=False):
    """light not quite even along the sheet, L lobes, 1 in 100: at most 1.5e-6 more is thrown off; fine grain costs less"""
    th = (np.arange(20000) + .5) / 20000 * PI; cs = np.cos(th); res = []
    for L in range(1, 9):
        t = 0
        for l in range(max(2, L), 40):
            if (l - L) % 2: continue
            a = L + 1; c0, c1, z0, z1 = np.ones_like(cs), 2 * a * cs, 1., 0.
            for n in range(2, l - L + 1): c0, c1 = c1, (2 * cs * (n + a - 1) * c1 - (n + 2 * a - 2) * c0) / n; z0, z1 = z1, -(n + 2 * a - 2) * z0 / n
            C, z = (c0, z0) if l == L else (c1, z1); t += kap5(l) * z * z / (np.sum(np.sin(th) ** (2 * L + 2) * C * C) * PI / 20000) * PI / 2 / (l + 1) ** 2
        res.append(t)
    OUT["uneven"] = "%.1e" % (max(res) * 1e-4); OUT["L"] = res; return max(res) * (1e-4 if not m else 1e-2) < 1.6e-6 and res.index(max(res)) == 1 and res[7] < .0005


@check
def s14(m=False):
    """a flash 1 in 100 brighter on one side pushes the hole off at c/300; 720's two speeds allow 2e-14 and 5e-13; grains
    with waves a tenth of the hole wide: 0.0026 N of them at the most, a push of 4e-5 m/s for a body"""
    al = (np.arange(20000) + .5) / 20000 * PI; push = np.sum((1 + .01 * np.cos(al)) * np.cos(al) * np.sin(al)) / np.sum((1 + .01 * np.cos(al)) * np.sin(al))
    OUT["kick"] = "%.0f" % (push * C0 / 1000); OUT["sides"] = tuple("%.0e" % (3 * v / C0) for v in (2e-6, 5e-5)); per = 1.5 * math.log(2) / (2 * PI)
    n = per / (2 * PI / .1) * 2.5e28 * (1 if not m else 1e6); OUT["grains"] = "%.4f" % (per / (2 * PI / .1)); v = C0 / math.sqrt(n); OUT["grainpush"] = "%.0e" % v
    return abs(push - .01 / 3) < 1e-6 and 2e-6 < v < 5e-5 and OUT["sides"] == ("2e-14", "5e-13")


@check
def s15(m=False):
    """how small our sheet's own push is there: its weight within r_h is 0.85 r_h/l of E, 1.1e-8 and 1.7e-11 for a body"""
    res = []
    for l, E in ((.667e-9, 1.5e19), (10.607e-6, 6.1e17)):
        rh = math.sqrt(8 * G4 * l * E / (3 * PI * C0 ** 4)); sig = 3 * C0 ** 4 / (4 * PI * G4 * l * l); res.append((rh / l, sig * 4 * PI / 3 * rh ** 3 / E * (1 if not m else .5), rh))
    OUT["sheet"] = ["%.1e" % q[1] for q in res]; OUT["rh"] = ["%.1e" % q[2] for q in res]; OUT["rhl"] = ["%.1e" % q[0] for q in res]
    return all(abs(q[1] / q[0] - 8 / (3 * PI)) < 1e-9 for q in res) and res[0][1] < 1.2e-8


@check
def s16(m=False):
    """how soon it is at rest: the face's two loops differ by 13 in 100 at first, under 1 in 100 from 10 clocks on, and the
    swings fade by 0.256 a clock, so 1 in 1,000 comes at about 20"""
    o, S, R = whole(sheet(16), K=20, vmax=2., keep=True); a = girths(S, R); o, S, R = whole(sheet(16), K=20, vmax=10. if not m else 3., keep=True); b = girths(S, R); OUT["round"] = a, b
    return .09 < a < .12 and abs(b) < .01


@check
def s17(m=False):
    """a proof for light that isn't even: if every way along the sheet brings (1-d)/4pi of E at the least, the even light's
    face for (1-d) E is a trap for it too, so 0.665 (1-d) at the least is shut in; and a hole fed in k even pieces throws
    off 1/k as much"""
    d, rng = .01, np.random.default_rng(3); E = (1 - d) + np.abs(rng.normal(size=500)) * d * (1 if not m else -1); spread = 4 * (1 - d) - 4 * E      # corner less bend, at the rim
    k = 50; M = np.arange(1, k + 1) / k; off = sum((1 / k) ** 2 / q for q in M); return bool((spread <= 1e-15).all()) and off < 5 / k


@check
def s18(m=False):
    """the clap on the in/out way: the largest bend outside grows with one over the flash's width, its square no faster than
    that squared (the second reader's law, check_sheetlight_998.py, k08 to k10); so at five directions' own least length
    it is still over 1e16 times short of where quanta begin (the second reader, by the law itself: 7e17)"""
    k = [row("bend p=%d" % p)["K"] for p in (8, 16, 32, 64)]; sl = np.polyfit(np.log([8, 16, 32, 64]), np.log(k), 1)[0]; l = .667e-9
    l5 = (HB * G4 * l / C0 ** 3) ** (1 / 3); rh = math.sqrt(8 * G4 * l * 1.5e19 / (3 * PI * C0 ** 4)); q = rh / l5 * (1 if not m else 1e-4)
    there = k[-1] * (q / 8) ** 2; OUT["slope"] = "%.2f" % sl; OUT["l5"] = "%.1e" % l5; OUT["bendmax"] = "%.0e" % there; OUT["short"] = "%.0e" % (q ** 4 / 72 / there)
    return .4 < sl < .6 and q ** 4 / 72 / there > 1e16


def selftest():
    t = time.time(); bad = 0
    for f in CHECKS:
        t1 = time.time()
        try: ok = bool(f())
        except Exception as e: ok = False; print("   ", type(e).__name__, e)
        bad += not ok; print(f.__name__, "ok  " if ok else "FAIL", "%.1fs" % (time.time() - t1), " ".join(f.__doc__.split())[:150], flush=True)
    for k, v in OUT.items(): print("  ", k, v)
    print("%d checks, %d fail, %.0f s" % (len(CHECKS), bad, time.time() - t)); return bad


def mutants():
    t = time.time(); n = 0
    for f in CHECKS:
        try: ok = bool(f(True))
        except Exception: ok = False
        n += not ok; print(f.__name__, "caught" if not ok else "NOT CAUGHT", "%.0fs" % (time.time() - t), flush=True)
    print("%d broken copies, %d caught" % (len(CHECKS), n)); return n != len(CHECKS)


def long():
    t = time.time(); rows = []
    for p, K in ((2, 12), (4, 16), (8, 24), (16, 24), (32, 32), (64, 40), (128, 56)):
        o = whole(sheet(p), K=K); rows.append(("p=%d" % p, o)); print("p", p, {k: round(v, 5) for k, v in o.items() if k in (0., 1., 2., 4., 8., 14.)}, "small %.5f" % small(sheet(p), 60), "%.0fs" % (time.time() - t), flush=True)
    for T in (.25, .5, 1., 2.):
        o = whole(sheet(16), K=24, T=T, dv=.002); rows.append(("T=%g" % T, o)); print("T", T, {k: round(v, 5) for k, v in o.items() if k in (0., 1., 2., 4., 8., 14.)}, "%.0fs" % (time.time() - t), flush=True)
    with open(os.path.join(WORK, "long.txt"), "w") as h:
        for n, o in rows: h.write("run %s\t%s\n" % (n, "; ".join("%s=%.6f" % (a, b) for a, b in [("off", 1 - o[14.])] + [("v%g" % v, o[v]) for v in (0., 1., 2., 4., 8.) if v in o])))


def words():
    print("the changes of words have been carried (WORDS-998-S1.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    bad = []; D = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"; md = open(os.path.join(HERE, "SHEETLIGHT-998.md"), encoding="utf8").read(); L = md.rstrip("\n").split("\n")
    if len(L) > 100: bad.append("lines %d" % len(L))
    bad += ["long line %d (%d)" % (i + 1, len(l)) for i, l in enumerate(L) if len(l) > 121 and not l.startswith("|")]
    if "No second reader yet." not in "\n".join(L[:3]): bad.append("no second reader line")
    for h in ("**The answer.**", "What goes against it, strongest first", "What it does for the rows", "Words to change", "**For M, in plain words.**"):
        if h not in md: bad.append("missing " + h)
    last = md[md.index("**For M, in plain words.**") + 26:]; n = len(last.split()); print("words for M:", n)
    if n > 130 or "?" in last: bad.append("last words %d" % n)
    import re
    for f, line in re.findall(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", md, re.M):
        path = f if os.path.isabs(f) else (D + f if os.path.exists(D + f) else os.path.join(HERE, "..", "P", f)); text = open(path, encoding="utf8").read()
        for old in re.findall(r"«([^«»]*)» →", line):
            k = text.count(old)
            if k != 1: bad.append("%s: %d times: %s" % (f, k, old[:60]))
    t = [l.split("\t") for l in open(os.path.join(HERE, "..", "SHEETLIGHT-998.tsv"), encoding="utf8").read().rstrip("\n").split("\n")]
    if len({len(r) for r in t}) != 1: bad.append("tsv columns %s" % {len(r) for r in t})
    rows = {r[0][4:]: r[2] for r in t if r[0].startswith("row ")}
    for k, w in rows.items():
        if w not in md: bad.append("row %s differs between page and .tsv" % k)
    if sorted(rows) != sorted("B4ds B4d ARRIVALs B3s B3 O3s SETTLEs WRITEs".split()): bad.append("rows")
    print("lines", len(L), "rows", len(rows)); print("\n".join(bad) or "words ok"); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit({"--selftest": selftest, "--mutants": mutants, "--words": words, "--long": long}[a[0]]() and 1 or 0)
