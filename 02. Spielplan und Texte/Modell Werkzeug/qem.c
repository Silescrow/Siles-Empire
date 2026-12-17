// Siles Empire: Mesh-Verkleinerung (Quadric Error, Endpunkt-Kollaps, Textur-Nähte bleiben erhalten)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct { double q[10]; } Q;
static int NV,NF,*F,*fal; static float *P,*UV; static Q *QV; static int *ver;
static int **adj,*an,*ac;
static void addadj(int v,int f){ if(an[v]==ac[v]){ ac[v]=ac[v]?ac[v]*2:8; adj[v]=realloc(adj[v],ac[v]*sizeof(int)); } adj[v][an[v]++]=f; }
static void remadj(int v,int f){ for(int i=0;i<an[v];i++) if(adj[v][i]==f){ adj[v][i]=adj[v][--an[v]]; return; } }
static void qadd(Q*a,const Q*b){ for(int i=0;i<10;i++) a->q[i]+=b->q[i]; }
static double qerr(const Q*q,const float*p){ double x=p[0],y=p[1],z=p[2]; const double*a=q->q;
  return a[0]*x*x+2*a[1]*x*y+2*a[2]*x*z+2*a[3]*x+a[4]*y*y+2*a[5]*y*z+2*a[6]*y+a[7]*z*z+2*a[8]*z+a[9]; }
static void fnorm(int f,const float*a,const float*b,const float*c,double*n){ double u[3],v[3]; for(int i=0;i<3;i++){u[i]=b[i]-a[i];v[i]=c[i]-a[i];}
  n[0]=u[1]*v[2]-u[2]*v[1]; n[1]=u[2]*v[0]-u[0]*v[2]; n[2]=u[0]*v[1]-u[1]*v[0]; }
typedef struct { double c; int u,v,vu,vv; } H; static H*hp; static int hn,hc;
static void hpush(H h){ if(hn==hc){hc=hc?hc*2:1024;hp=realloc(hp,hc*sizeof(H));} int i=hn++; while(i>0){int p=(i-1)/2; if(hp[p].c<=h.c) break; hp[i]=hp[p]; i=p;} hp[i]=h; }
static H hpop(void){ H r=hp[0],x=hp[--hn]; int i=0; for(;;){int l=2*i+1; if(l>=hn) break; int s=l; if(l+1<hn&&hp[l+1].c<hp[l].c) s=l+1; if(hp[s].c>=x.c) break; hp[i]=hp[s]; i=s;} hp[i]=x; return r; }
static int cidx(int f,int v){ for(int k=0;k<3;k++) if(F[f*3+k]==v) return k; return -1; }
static int ueq(const float*a,const float*b){ return fabsf(a[0]-b[0])<1e-6f && fabsf(a[1]-b[1])<1e-6f; }
static int boundaryV(int v){ // offene Kante?
  for(int i=0;i<an[v];i++){ int f=adj[v][i]; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w==v) continue; int c=0; for(int j=0;j<an[v];j++){ int g=adj[v][j]; if(cidx(g,w)>=0) c++; } if(c<2) return 1; } } return 0; }
// prüft Kollaps u->v, liefert in nuv die neuen UVs (pro Fläche von u, die bleibt)
static long FU=0,FF=0; static int NOUV=0; static float *tmpuv; static int *tmpf;
static int check(int u,int v,int *nk){
  int k=0;
  for(int i=0;i<an[u];i++){ int f=adj[u][i]; if(cidx(f,v)>=0) continue; int cu=cidx(f,u); float*uu=&UV[(f*3+cu)*2];
    int ok=0; for(int j=0;j<an[u];j++){ int g=adj[u][j]; int gv=cidx(g,v); if(gv<0) continue; int gu=cidx(g,u); if(ueq(&UV[(g*3+gu)*2],uu)){ tmpuv[k*2]=UV[(g*3+gv)*2]; tmpuv[k*2+1]=UV[(g*3+gv)*2+1]; ok=1; break; } }
    if(!ok && NOUV){ tmpuv[k*2]=uu[0]; tmpuv[k*2+1]=uu[1]; ok=1; }
    if(!ok){ FU++; return 0; }
    // Umklappen?
    float*a=&P[F[f*3]*3],*b=&P[F[f*3+1]*3],*c=&P[F[f*3+2]*3]; double n0[3],n1[3]; fnorm(f,a,b,c,n0);
    const float*q[3]={a,b,c}; q[cu]=&P[v*3]; fnorm(f,q[0],q[1],q[2],n1);
    double l0=sqrt(n0[0]*n0[0]+n0[1]*n0[1]+n0[2]*n0[2]),l1=sqrt(n1[0]*n1[0]+n1[1]*n1[1]+n1[2]*n1[2]);
    if(l1<1e-12){ FF++; return 0; } if((n0[0]*n1[0]+n0[1]*n1[1]+n0[2]*n1[2])/(l0*l1+1e-30)<0.2){ FF++; return 0; }
    tmpf[k]=f; k++; }
  // jede u-Ecke in den gemeinsamen Flächen muss eine passende v-Ecke haben (Naht-Treue)
  *nk=k; return 1; }
static int *mark,*mark2; static int stamp=1;
static int linkok(int u,int v){ stamp++; int nc=0;
  for(int i=0;i<an[u];i++){ int f=adj[u][i]; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w!=u&&w!=v) mark[w]=stamp; } }
  int sh=0; stamp++;
  for(int i=0;i<an[v];i++){ int f=adj[v][i]; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w!=u&&w!=v&&mark[w]==stamp-1){ mark[w]=stamp; nc++; } } }
  for(int i=0;i<an[u];i++){ int f=adj[u][i]; if(cidx(f,v)>=0) sh++; }
  return nc==2 && sh==2; }
static void pushpair(int u,int v){ double c1=qerr(&QV[u],&P[v*3])+qerr(&QV[v],&P[v*3]); H h={c1,u,v,ver[u],ver[v]}; hpush(h);
  double c2=qerr(&QV[v],&P[u*3])+qerr(&QV[u],&P[u*3]); H h2={c2,v,u,ver[v],ver[u]}; hpush(h2); }
int main(int argc,char**argv){
  FILE*fi=fopen(argv[1],"rb"); int target=atoi(argv[3]); NOUV=argc>4; fread(&NV,4,1,fi); fread(&NF,4,1,fi);
  P=malloc(NV*12); F=malloc(NF*12); UV=malloc(NF*24); fread(P,12,NV,fi); fread(F,12,NF,fi); fread(UV,24,NF,fi); fclose(fi);
  fal=calloc(NF,4); for(int i=0;i<NF;i++) fal[i]=1; QV=calloc(NV,sizeof(Q)); ver=calloc(NV,4); adj=calloc(NV,sizeof(int*)); an=calloc(NV,4); ac=calloc(NV,4);
  tmpuv=malloc(4096*8); mark=calloc(NV,4); tmpf=malloc(4096*4);
  for(int f=0;f<NF;f++){ for(int k=0;k<3;k++) addadj(F[f*3+k],f);
    double n[3]; float*a=&P[F[f*3]*3]; fnorm(f,a,&P[F[f*3+1]*3],&P[F[f*3+2]*3],n); double l=sqrt(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]); if(l<1e-20) continue;
    double A=n[0]/l,B=n[1]/l,C=n[2]/l,D=-(A*a[0]+B*a[1]+C*a[2]); double w=l*0.5; Q q={{A*A*w,A*B*w,A*C*w,A*D*w,B*B*w,B*C*w,B*D*w,C*C*w,C*D*w,D*D*w}};
    for(int k=0;k<3;k++) qadd(&QV[F[f*3+k]],&q); }
  // offene Ränder stark bestrafen
  for(int v=0;v<NV;v++) if(an[v] && boundaryV(v)) for(int i=0;i<10;i++) QV[v].q[i]*=1; 
  char *bnd=calloc(NV,1); for(int v=0;v<NV;v++) if(an[v]) bnd[v]=boundaryV(v);
  for(int f=0;f<NF;f++) for(int k=0;k<3;k++){ int a=F[f*3+k],b=F[f*3+(k+1)%3]; if(a<b) pushpair(a,b); }
  int alive=NF; long fb=0,fu=0,fc=0; int nb=0; for(int v=0;v<NV;v++) nb+=bnd[v];
  while(alive>target && hn>0){ H h=hpop(); int u=h.u,v=h.v; if(ver[u]!=h.vu||ver[v]!=h.vv||!an[u]||!an[v]) continue; if(bnd[u]){fb++; continue;}
    // noch verbunden?
    int sh=0; for(int i=0;i<an[u];i++) if(cidx(adj[u][i],v)>=0){ sh=1; break; } if(!sh) continue;
    if(an[u]>4000) continue; if(!linkok(u,v)){ fc++; continue; } int nk; if(!check(u,v,&nk)){ fc++; continue; }
    // ausführen: gemeinsame Flächen löschen
    for(int i=an[u]-1;i>=0;i--){ int f=adj[u][i]; if(cidx(f,v)>=0){ fal[f]=0; alive--; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w!=u) remadj(w,f);} } }
    for(int i=0;i<nk;i++){ int f=tmpf[i]; int cu=cidx(f,u); F[f*3+cu]=v; UV[(f*3+cu)*2]=tmpuv[i*2]; UV[(f*3+cu)*2+1]=tmpuv[i*2+1]; addadj(v,f); }
    an[u]=0; qadd(&QV[v],&QV[u]); ver[v]++; ver[u]++;
    // Nachbarn neu bewerten
    for(int i=0;i<an[v];i++){ int f=adj[v][i]; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w!=v){ ver[w]++; } } }
    for(int i=0;i<an[v];i++){ int f=adj[v][i]; for(int k=0;k<3;k++){ int w=F[f*3+k]; if(w!=v) pushpair(v,w); } }
  }
  FILE*fo=fopen(argv[2],"wb"); fwrite(&alive,4,1,fo); for(int f=0;f<NF;f++) if(fal[f]){ fwrite(&F[f*3],12,1,fo); fwrite(&UV[f*6],24,1,fo);} fclose(fo);
  fprintf(stderr,"Flächen %d -> %d  (Rand-Ecken %d, abgelehnt Rand %ld, Prüfung %ld: UV %ld, Kippen %ld)\n",NF,alive,nb,fb,fc,FU,FF); return 0; }
