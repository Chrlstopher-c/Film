/* occultation ambiante par lancer de rayons : gcc -O3 -march=x86-64-v3 -fopenmp -shared -fPIC -o ao.so ao.c -lm */
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct { float lo[3], hi[3]; int a, n; } N;
typedef struct { float v[3], e1[3], e2[3]; } T;
static N *nd; static T *tr; static int nn; static float *ce; static int *id;
static int cmpax; 
static void build(int k, int a, int n, const float *P, const int *F){
  N *b=&nd[k]; for(int c=0;c<3;c++){b->lo[c]=1e30f;b->hi[c]=-1e30f;} float cl[3]={1e30f,1e30f,1e30f},ch[3]={-1e30f,-1e30f,-1e30f};
  for(int i=a;i<a+n;i++) for(int q=0;q<3;q++) for(int c=0;c<3;c++){ float x=P[3*F[3*id[i]+q]+c]; if(x<b->lo[c])b->lo[c]=x; if(x>b->hi[c])b->hi[c]=x; if(!q){float y=ce[3*id[i]+c]; if(y<cl[c])cl[c]=y; if(y>ch[c])ch[c]=y;} }
  int ax=0; for(int c=1;c<3;c++) if(ch[c]-cl[c]>ch[ax]-cl[ax]) ax=c;
  if(n<=4||ch[ax]-cl[ax]<1e-7f){ b->a=a; b->n=n; return; }
  float m=.5f*(cl[ax]+ch[ax]); int i=a,j=a+n-1; while(i<=j){ if(ce[3*id[i]+ax]<m) i++; else { int t=id[i]; id[i]=id[j]; id[j]=t; j--; } }
  if(i==a||i==a+n) i=a+n/2; int l=nn; nn+=2; b->a=l; b->n=0; build(l,a,i-a,P,F); build(l+1,i,a+n-i,P,F);
}
static float hit(const float *o,const float *d,float tmax){
  float iv[3]={1/(fabsf(d[0])<1e-9f?1e-9f:d[0]),1/(fabsf(d[1])<1e-9f?1e-9f:d[1]),1/(fabsf(d[2])<1e-9f?1e-9f:d[2])}; int st[64],sp=0; st[sp++]=0; float best=tmax;
  while(sp){ N *b=&nd[st[--sp]]; float t0=0,t1=best; for(int c=0;c<3;c++){ float x=(b->lo[c]-o[c])*iv[c],y=(b->hi[c]-o[c])*iv[c]; if(x>y){float z=x;x=y;y=z;} if(x>t0)t0=x; if(y<t1)t1=y; } if(t0>t1) continue;
    if(b->n){ for(int i=b->a;i<b->a+b->n;i++){ T *q=&tr[i]; float p[3]={d[1]*q->e2[2]-d[2]*q->e2[1],d[2]*q->e2[0]-d[0]*q->e2[2],d[0]*q->e2[1]-d[1]*q->e2[0]}; float de=q->e1[0]*p[0]+q->e1[1]*p[1]+q->e1[2]*p[2]; if(fabsf(de)<1e-12f) continue; de=1/de; float s[3]={o[0]-q->v[0],o[1]-q->v[1],o[2]-q->v[2]}; float u=(s[0]*p[0]+s[1]*p[1]+s[2]*p[2])*de; if(u<0||u>1) continue; float r[3]={s[1]*q->e1[2]-s[2]*q->e1[1],s[2]*q->e1[0]-s[0]*q->e1[2],s[0]*q->e1[1]-s[1]*q->e1[0]}; float v=(d[0]*r[0]+d[1]*r[1]+d[2]*r[2])*de; if(v<0||u+v>1) continue; float t=(q->e2[0]*r[0]+q->e2[1]*r[1]+q->e2[2]*r[2])*de; if(t>1e-4f&&t<best) best=t; } }
    else { st[sp++]=b->a; st[sp++]=b->a+1; } }
  return best;
}
void ao(const float *P,const int *F,int nf,const float *Q,const float *Nn,int nq,int rays,float dist,float eps,float sol,float *out){
  nd=malloc(sizeof(N)*(2*nf+2)); tr=malloc(sizeof(T)*(nf+1)); ce=malloc(sizeof(float)*3*(nf+1)); id=malloc(sizeof(int)*(nf+1)); nn=1;
  for(int i=0;i<nf;i++){ id[i]=i; for(int c=0;c<3;c++) ce[3*i+c]=(P[3*F[3*i]+c]+P[3*F[3*i+1]+c]+P[3*F[3*i+2]+c])/3; }
  build(0,0,nf,P,F); for(int i=0;i<nf;i++) for(int c=0;c<3;c++){ float a=P[3*F[3*id[i]]+c]; tr[i].v[c]=a; tr[i].e1[c]=P[3*F[3*id[i]+1]+c]-a; tr[i].e2[c]=P[3*F[3*id[i]+2]+c]-a; }
  #pragma omp parallel for schedule(dynamic,256)
  for(int i=0;i<nq;i++){ const float *n=Nn+3*i; float t[3],b[3]; if(fabsf(n[2])<.9f){ float l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+1e-12f); t[0]=-n[1]*l;t[1]=n[0]*l;t[2]=0; } else { float l=1/sqrtf(n[1]*n[1]+n[2]*n[2]+1e-12f); t[0]=0;t[1]=-n[2]*l;t[2]=n[1]*l; }
    b[0]=n[1]*t[2]-n[2]*t[1]; b[1]=n[2]*t[0]-n[0]*t[2]; b[2]=n[0]*t[1]-n[1]*t[0]; float o[3]={Q[3*i]+n[0]*eps,Q[3*i+1]+n[1]*eps,Q[3*i+2]+n[2]*eps}; float s=0; unsigned h=(unsigned)i*2654435761u; float j0=(h&0xffff)/65536.f;
    for(int k=0;k<rays;k++){ float u=(k+.5f)/rays,ph=6.2831853f*(k*.61803399f+j0),r=sqrtf(u),z=sqrtf(1-u),x=r*cosf(ph),y=r*sinf(ph); float d[3]={t[0]*x+b[0]*y+n[0]*z,t[1]*x+b[1]*y+n[1]*z,t[2]*x+b[2]*y+n[2]*z}; float l=hit(o,d,dist); if(d[2]<-1e-4f&&sol>-1e8f){ float g=(sol-o[2])/d[2]; if(g>0&&g<l) l=g; } float w=l/dist; s+=w>=1?1:w*w*.0f+sqrtf(w)*.55f*w+.45f*w; }
    out[i]=s/rays; }
  free(nd);free(tr);free(ce);free(id);
}
