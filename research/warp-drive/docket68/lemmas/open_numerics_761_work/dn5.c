#include <math.h>
#include <stdlib.h>
/* five dimensions, double-null: ds^2=-e^a du dv + r^2 (e^{2B}(s1^2+s2^2)+e^{-4B}s3^2)/4 ; lines c, light P (plain), ghost G
   row march in u. rows: r,a,B,P,G each nv+1. u0[],v0[] coordinates. left[]: values on v=0 for each u (5*(nu+1)).
   out: every 'ks' rows, every 'js' columns */
int march(int nu,int nv,const double*u,const double*v,double c,double*row,const double*left,double*out,int ks,int js,double rmin){
  int m=nv+1; double*r=row,*a=row+m,*B=row+2*m,*P=row+3*m,*G=row+4*m; int no=0; int mj=nv/js+1;
  for(int f=0;f<5;f++) for(int j=0;j<mj;j++) out[f*mj+j]=row[f*m+j*js]; no=1; int stop=m;
  for(int i=0;i<nu;i++){ double du=u[i+1]-u[i];
    double Sr=r[0],Sa=a[0],SB=B[0],SP=P[0],SG=G[0];
    r[0]=left[5*(i+1)];a[0]=left[5*(i+1)+1];B[0]=left[5*(i+1)+2];P[0]=left[5*(i+1)+3];G[0]=left[5*(i+1)+4];
    for(int j=0;j<nv;j++){ if(j+1>=stop){break;}
      double dv=v[j+1]-v[j],h=du*dv, Wr=r[j],Wa=a[j],WB=B[j],WP=P[j],WG=G[j], Er=r[j+1],Ea=a[j+1],EB=B[j+1],EP=P[j+1],EG=G[j+1];
      double Nr=Er+Wr-Sr,Na=Ea+Wa-Sa,NB=EB+WB-SB,NP=EP+WP-SP,NG=EG+WG-SG; double Nr0=Nr;
      double SR=Sr*Sr*Sr,WR=Wr*Wr*Wr,ER=Er*Er*Er;
      for(int it=0;it<4;it++){
        double rc=.25*(Nr+Er+Wr+Sr),ac=.25*(Na+Ea+Wa+Sa),Bc=.25*(NB+EB+WB+SB),O=exp(ac);
#define DU(X) ((N##X-E##X+W##X-S##X)/(2*du))
#define DV(X) ((N##X-W##X+E##X-S##X)/(2*dv))
        double ru=DU(r),rv=DV(r),Bu=DU(B),Bv=DV(B),Pu=DU(P),Pv=DV(P),Gu=DU(G),Gv=DV(G); double e2=exp(-2*Bc),e8=e2*e2*e2*e2, r2=rc*rc,r3=r2*rc;
        double Ruv=-(O/2)*(rc*(4*e2-e8)-3*c/r3); double NR=ER+WR-SR+h*Ruv; if(!(NR>0)){Nr=-1;break;}
        Nr=cbrt(NR); double ruv=(Ruv-6*rc*ru*rv)/(3*r2);
        Na=Ea+Wa-Sa+h*(-3*ruv/rc-6*(Bu*Bv+Pu*Pv-Gu*Gv)-2*c*O/(r3*r3));
        NB=EB+WB-SB+h*(-1.5/rc*(ru*Bv+rv*Bu)-O/(3*r2)*(e2-e8));
        NP=EP+WP-SP+h*(-1.5/rc*(ru*Pv+rv*Pu)); NG=EG+WG-SG+h*(-1.5/rc*(ru*Gv+rv*Gu)); }
      if(!(Nr>rmin)||!isfinite(Na)||Nr>1e6){ stop=j+1; for(int k=j+1;k<m;k++){r[k]=a[k]=B[k]=P[k]=G[k]=NAN;} break; }
      Sr=Er;Sa=Ea;SB=EB;SP=EP;SG=EG; r[j+1]=Nr;a[j+1]=Na;B[j+1]=NB;P[j+1]=NP;G[j+1]=NG; }
    if((i+1)%ks==0){ for(int f=0;f<5;f++) for(int j=0;j<mj;j++) out[(size_t)no*5*mj+f*mj+j]=row[f*m+j*js]; no++; }
    if(stop<=1) break; }
  return no; }

/* a hole: inner edge u=r0-r, e^a=2, nothing on it. the step in u is chosen so that the far end of each ray moves in by dr */
int hole(int nv,const double*v,double c,double r0,double*row,double dr,double du0,int nmax,double*u,double*out,int js){
  int m=nv+1,mj=nv/js+1; double*tmp=malloc(10*m*sizeof(double)); double left[10]; double uu[2],du=du0; int no=0; uu[0]=0;
  for(int f=0;f<5;f++)for(int j=0;j<mj;j++)out[f*mj+j]=row[f*m+j*js]; u[0]=0; no=1;
  double*o1=malloc(20*sizeof(double));
  while(no<nmax){ uu[1]=uu[0]+du; if(uu[1]>r0-0.05)break; for(int k=0;k<2;k++){left[5*k]=r0-uu[k];left[5*k+1]=log(2.);left[5*k+2]=left[5*k+3]=left[5*k+4]=0;}
    for(int k=0;k<5*m;k++)tmp[k]=row[k]; march(1,nv,uu,v,c,tmp,left,o1,2,nv,1e-2);
    double d=row[nv]-tmp[nv]; if(!isfinite(d)||d>2*dr){du*=isfinite(d)?0.5:0.25; if(du<1e-15)break; continue;}
    for(int k=0;k<5*m;k++)row[k]=tmp[k]; uu[0]=uu[1]; u[no]=uu[1]; for(int f=0;f<5;f++)for(int j=0;j<mj;j++)out[(size_t)no*5*mj+f*mj+j]=row[f*m+j*js]; no++;
    double q=dr/(d>1e-300?d:1e-300); if(q>1.3)q=1.3; if(q<0.6)q=0.6; du*=q; }
  free(tmp);free(o1); return no; }
