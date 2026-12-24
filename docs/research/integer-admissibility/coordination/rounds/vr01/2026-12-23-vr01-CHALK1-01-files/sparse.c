/* Exact least s_2(N)+s_3(N) on [2^k,2^(k+1)) by two one-sided lists. CHALK1, VR01, item 5.
   If s2+s3<=a+b+1 then s2<=a or s3<=b, so after listing every N with s2<=a and every N with s3<=b the least value
   found is exact when <=a+b+2 and its count is exact when <=a+b+1 (N with s2<=a are taken from the first list only).
   a,b chosen by estimated cost.  gcc -O3 -march=native -fopenmp sparse.c -o sparse ; ./sparse k0 k1 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 W; typedef uint64_t u64; typedef uint32_t u32;
#define Q 59049u
#define R 3486784401ull   /* 3^20 */
static unsigned char s3t[Q];
static inline int s20(u32 r){return s3t[r%Q]+s3t[r/Q];}
static inline int s3w(W n){int s=0;while(n>>64){s+=s20((u64)(n%R));n/=R;}u64 m=n;while(m){s+=s20(m%R);m/=R;}return s;}
static inline int pc(W n){return __builtin_popcountll((u64)n)+__builtin_popcountll((u64)(n>>64));}
static W p3[82]; static int k; static W A,B;
typedef struct{int best;u64 cnt;W mn;u64 seen;char pad[64];}Acc;
static inline void hit(Acc*r,int s,W n){if(s<r->best){r->best=s;r->cnt=1;r->mn=n;}else if(s==r->best){r->cnt++;if(n<r->mn)r->mn=n;}}
/* binary: add exactly 'left' more ones below position pos */
static void bin(Acc*r,W n,int pos,int left,int ones){
  r->seen++; hit(r,ones+s3w(n),n);
  if(!left)return;
  for(int p=pos-1;p>=0;p--)bin(r,n|((W)1<<p),p,left-1,ones+1);
}
static int acap;
static void ter(Acc*r,W n,int pos,int left,int nz){
  /* digits at places >=pos fixed; place more nonzero digits below pos */
  if(n>=A){ r->seen++; int o=pc(n); if(o>acap)hit(r,nz+o,n);}
  if(!left)return;
  for(int p=pos-1;p>=0;p--)for(int d=1;d<=2;d++){
    W m=n+d*p3[p]; if(m>=B)continue; if(m+p3[p]-1<A)continue; ter(r,m,p,left-1,nz+1);}
}
static double cost(int a,int b){ double s=0,c=1; for(int i=0;i<a;i++){s+=c;c=c*(k-i)/(i+1);} s*=12;
  int D=0;while(p3[D+1]<B&&D<80)D++; double t=0;c=1; for(int j=0;j<b;j++){t+=c*2;c=c*2*(D-j)/(j+1);} return s+t*2.5; }
int main(int c,char**v){
  for(u32 i=0;i<Q;i++){u32 n=i;while(n){s3t[i]+=n%3!=0;n/=3;}}
  p3[0]=1;for(int i=1;i<=80;i++)p3[i]=p3[i-1]*3;
  for(k=atoi(v[1]);k<=atoi(v[2]);k++){
    A=(W)1<<k;B=A<<1; Acc tot; int T=2;
    for(;;T++){ /* a+b=T */
      int ba=1;double bc=1e300;for(int a=1;a<T;a++)if(cost(a,T-a)<bc){bc=cost(a,T-a);ba=a;}
      int a=ba,b=T-ba;
      if(T>2 && bc<0) break;
      acap=a; memset(&tot,0,sizeof tot);tot.best=999;tot.mn=~(W)0;
      #pragma omp parallel
      { Acc r;memset(&r,0,sizeof r);r.best=999;r.mn=~(W)0;
        #pragma omp single nowait
        { hit(&r,1+s3w(A),A); r.seen++; }
        #pragma omp for schedule(dynamic,1) collapse(2) nowait
        for(int p=k-1;p>=0;p--)for(int q=k-1;q>=-1;q--){ if(q>=p)continue; if(a<2)continue;
          W n=A|((W)1<<p); if(q<0){r.seen++;hit(&r,2+s3w(n),n);} else if(a>=3)bin(&r,n|((W)1<<q),q,a-3,3); }
        #pragma omp for schedule(dynamic,1) collapse(4) nowait
        for(int p=80;p>=0;p--)for(int d=1;d<=2;d++)for(int q=79;q>=-1;q--)for(int e=1;e<=2;e++){
          if(q>=p||p3[p]>=B)continue; W n=d*p3[p]; if(n>=B||n+p3[p]-1<A)continue;
          if(q<0){ if(e==1&&n>=A){r.seen++;int o=pc(n);if(o>acap)hit(&r,1+o,n);} continue; }
          if(b<2)continue; W m=n+e*p3[q]; if(m>=B||m+p3[q]-1<A)continue; ter(&r,m,q,b-2,2); }
        #pragma omp critical
        { tot.seen+=r.seen; if(r.best<tot.best){tot.best=r.best;tot.cnt=r.cnt;tot.mn=r.mn;}else if(r.best==tot.best){tot.cnt+=r.cnt;if(r.mn<tot.mn)tot.mn=r.mn;} }
      }
      if(tot.best<=T+1){ printf("k %d min %d count %llu smallest %llu:%llu a %d b %d listed %llu\n",k,tot.best,(unsigned long long)tot.cnt,(unsigned long long)(tot.mn>>64),(unsigned long long)tot.mn,a,b,(unsigned long long)tot.seen);fflush(stdout);break;}
    }
  }
}
