#include <math.h>
#include <string.h>
#include <stdlib.h>
/* layers of negative dust + lines c + two light streams (5D, comoving time). label R uniform, spacing h.
   y: 7 blocks of n: r,U,W,X,K,pp,pm */
typedef struct {int n; double h,c; const double*D;} P_;
static double prof(double t,double T,double e){ if(t<=0||t>=T) return 0; return e*(1-cos(2*M_PI*t/T))/T; }
static void adv(const double*q,double*d,int n,double h,int s){ /* s=1: info from low index */
#define Q(i) q[s>0?(i):n-1-(i)]
#define DD(i) d[s>0?(i):n-1-(i)]
  double k=s/(12*h);
  DD(0)=0; DD(1)=k*(-3*Q(0)-10*Q(1)+18*Q(2)-6*Q(3)+Q(4)); DD(2)=k*(Q(0)-8*Q(1)+8*Q(3)-Q(4));
  for(int i=3;i<n-1;i++) DD(i)=k*(3*Q(i+1)+10*Q(i)-18*Q(i-1)+6*Q(i-2)-Q(i-3));
  DD(n-1)=k*(25*Q(n-1)-48*Q(n-2)+36*Q(n-3)-16*Q(n-4)+3*Q(n-5));
}
static void rhs(const P_*p,const double*y,double*o,double*wk){
  int n=p->n; double c=p->c; const double*r=y,*U=y+n,*W=y+2*n,*X=y+3*n,*K=y+4*n,*pp=y+5*n,*pm=y+6*n; double*a=wk,*b=wk+n,*da=wk+2*n,*db=wk+3*n;
  for(int i=0;i<n;i++){a[i]=pp[i]/X[i]; b[i]=pm[i]/X[i];}
  adv(a,da,n,p->h,1); adv(b,db,n,p->h,-1);
  for(int i=0;i<n;i++){ double r2=r[i]*r[i],r3=r2*r[i],v=1/(X[i]*r3),Pq=(pp[i]+pm[i])*v,q=(pp[i]-pm[i])*v,g=(1+U[i]*U[i]-W[i]*W[i])/r2;
    double Ud=-g*r[i]+c/(r2*r3)-r[i]*Pq/3;
    o[i]=U[i]; o[n+i]=Ud; o[2*n+i]=r[i]*q/3; o[3*n+i]=K[i]*X[i];
    o[4*n+i]=-K[i]*K[i]-2*Ud/r[i]+g-(2./3)*(p->D[i]*v+Pq)-5*c/(r3*r3);
    o[5*n+i]=-da[i]-K[i]*pp[i]; o[6*n+i]=db[i]*-1*-1-K[i]*pm[i]; }
  /* note adv with s=-1 returns d/dR already */
}
/* light entering: at low edge e1 over T1 starting t1 (E as mass), at high edge e2 */
static void bc(const P_*p,double t,double*y,const double*L){ int n=p->n; 
  double W0=-(y[2*n]-(-0.0)),X0=y[3*n],U0=y[n]; double g=prof(t-L[2],L[1],L[0]); y[5*n]= g==0?0:1.5*g*X0/(W0-U0);
  double W1=y[3*n-1],X1=y[4*n-1],U1=y[2*n-1]; g=prof(t-L[5],L[4],L[3]); y[7*n-1]= g==0?0:1.5*g*X1/(W1-U1); }
int run(int n,double h,double c,const double*D,double*y,double*t,double T,double cfl,const double*L,double xmin){
  P_ p={n,h,c,D}; int m=7*n; double*k1=malloc((9*m+4*n)*sizeof(double)),*k2=k1+m,*k3=k2+m,*k4=k3+m,*z=k4+m,*wk=k1+9*m; int st=0;
  while(*t<T-1e-12){ double xm=1e300; for(int i=0;i<n;i++) if(y[3*n+i]<xm) xm=y[3*n+i];
    if(!(xm>xmin)){st=1;break;}
    double dt=cfl*h*xm; if(dt>0.05) dt=0.05; if(dt>T-*t) dt=T-*t;
    rhs(&p,y,k1,wk); for(int i=0;i<m;i++) z[i]=y[i]+dt/2*k1[i]; bc(&p,*t+dt/2,z,L);
    rhs(&p,z,k2,wk); for(int i=0;i<m;i++) z[i]=y[i]+dt/2*k2[i]; bc(&p,*t+dt/2,z,L);
    rhs(&p,z,k3,wk); for(int i=0;i<m;i++) z[i]=y[i]+dt*k3[i]; bc(&p,*t+dt,z,L);
    rhs(&p,z,k4,wk); for(int i=0;i<m;i++) y[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]); *t+=dt; bc(&p,*t,y,L); }
  free(k1); return st; }
