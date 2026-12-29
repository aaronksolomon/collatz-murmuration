/* BI01 COPPER1/09 run 1.  The control: M(q) for q = 2^a, a = 1..amax (default 5).
   M(q) = min over G in F_2[x] with G(0)=1, deg G < q, of max over 0 <= t < q of weight((1+x)^t G mod x^q).
   A polynomial is a bit mask; (1+x)P = P ^ (P<<1).  Exhaustive over the 2^(q-1) seeds, with a cut as soon as a row
   exceeds the best value so far; then a second pass counts the seeds that reach M(q) and prints the smallest.
   Then upper bounds for 2q, 4q, ... up to q = 2^lmax (default 8) by lifting: from each kept seed G at level q try
   G(x)+x^q*H(x) with H = 0 or H = (1+x)^t G mod x^q, 0 <= t < q, and G(x^2), and G(x^2)(1+x); keep the best 64. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef struct { uint64_t w[4]; } P256;
static inline int wt256(const P256*p){ return __builtin_popcountll(p->w[0])+__builtin_popcountll(p->w[1])+__builtin_popcountll(p->w[2])+__builtin_popcountll(p->w[3]); }
static void mask256(P256*p,int q){ for(int i=0;i<4;i++){ int lo=64*i; if(q<=lo) p->w[i]=0; else if(q<lo+64) p->w[i]&=((1ULL<<(q-lo))-1); } }
static void step256(P256*p,int q){ P256 s; s.w[0]=p->w[0]<<1; for(int i=1;i<4;i++) s.w[i]=(p->w[i]<<1)|(p->w[i-1]>>63); for(int i=0;i<4;i++) p->w[i]^=s.w[i]; mask256(p,q); }
static int maxw256(P256 g,int q,int lim){ int mx=0; for(int t=0;t<q;t++){ int w=wt256(&g); if(w>mx){mx=w; if(mx>lim) return mx;} step256(&g,q);} return mx; }
static void shl256(P256*p,int k){ P256 r={{0,0,0,0}}; int ws=k/64, bs=k%64; for(int i=3;i>=0;i--){ if(i-ws<0) continue; r.w[i]=p->w[i-ws]<<bs; if(bs && i-ws-1>=0) r.w[i]|=p->w[i-ws-1]>>(64-bs); } *p=r; }
static P256 spread(P256 g,int q){ P256 r={{0,0,0,0}}; for(int i=0;i<q;i++) if((g.w[i/64]>>(i%64))&1){ int j=2*i; r.w[j/64]|=1ULL<<(j%64);} return r; }
typedef struct { P256 g; int v; } cand_t;
static int cmpc(const void*a,const void*b){ const cand_t*x=a,*y=b; if(x->v!=y->v) return x->v-y->v; return memcmp(&x->g,&y->g,sizeof(P256)); }
int main(int argc,char**argv){
  int amax=argc>1?atoi(argv[1]):5, lmax=argc>2?atoi(argv[2]):8;
  printf("# run1: a  q  M(q)  seeds reaching it  smallest such seed (x-basis bit mask, hex)  (3/2)^a\n");
  uint64_t keep[64]; int nkeep=0; int Mlast=0; double pw=1;
  for(int a=1;a<=amax;a++){ int q=1<<a; uint64_t mask=(q==64)?~0ULL:((1ULL<<q)-1), half=1ULL<<(q-1); pw*=1.5;
    int best=q;
    #pragma omp parallel
    { int lb=q;
      #pragma omp for schedule(dynamic,1<<14)
      for(uint64_t i=0;i<half;i++){ uint64_t P=2*i+1; int mx=0;
        for(int t=0;t<q;t++){ int w=__builtin_popcountll(P); if(w>mx){mx=w; if(mx>lb) break;} P=(P^(P<<1))&mask; }
        if(mx<lb) lb=mx; }
      #pragma omp critical
      { if(lb<best) best=lb; } }
    uint64_t count=0, smallest=~0ULL; nkeep=0;
    #pragma omp parallel for schedule(dynamic,1<<14) reduction(+:count)
    for(uint64_t i=0;i<half;i++){ uint64_t P=2*i+1; int mx=0;
      for(int t=0;t<q;t++){ int w=__builtin_popcountll(P); if(w>mx){mx=w; if(mx>best) break;} P=(P^(P<<1))&mask; }
      if(mx==best){ count++;
        #pragma omp critical
        { if(2*i+1<smallest) smallest=2*i+1; if(nkeep<64) keep[nkeep++]=2*i+1; } } }
    printf("%d %3d %3d %12llu %12llx %8.3f\n",a,q,best,(unsigned long long)count,(unsigned long long)smallest,pw); fflush(stdout); Mlast=best; }
  /* lifting */
  printf("# lifting (upper bounds only): q  best value found  value/q  a seed (hex, high word first)\n");
  cand_t *cur=malloc(sizeof(cand_t)*64); int ncur=nkeep; for(int i=0;i<ncur;i++){ cur[i].g=(P256){{keep[i],0,0,0}}; cur[i].v=Mlast; }
  for(int a=amax+1;a<=lmax;a++){ int q=1<<(a-1), Q=1<<a; int cap=ncur*(q+3); cand_t *nx=malloc(sizeof(cand_t)*cap); int n=0;
    for(int c=0;c<ncur;c++){ P256 g=cur[c].g, h=g;
      nx[n].g=g; n++;
      for(int t=0;t<q;t++){ P256 hs=h; shl256(&hs,q); P256 f; for(int k=0;k<4;k++) f.w[k]=g.w[k]^hs.w[k]; nx[n].g=f; n++; step256(&h,q); }
      P256 s=spread(g,q); nx[n].g=s; n++; P256 s2=s; step256(&s2,Q); nx[n].g=s2; n++; }
    #pragma omp parallel for schedule(dynamic,8)
    for(int i=0;i<n;i++) nx[i].v=maxw256(nx[i].g,Q,Q);
    qsort(nx,n,sizeof(cand_t),cmpc);
    int m=0; for(int i=0;i<n && m<64;i++){ if(m>0 && memcmp(&nx[i].g,&cur[m-1].g,sizeof(P256))==0) continue; cur[m++]=nx[i]; }
    ncur=m; free(nx);
    printf("%4d %4d %6.3f  %016llx%016llx%016llx%016llx\n",Q,cur[0].v,(double)cur[0].v/Q,(unsigned long long)cur[0].g.w[3],(unsigned long long)cur[0].g.w[2],(unsigned long long)cur[0].g.w[1],(unsigned long long)cur[0].g.w[0]); fflush(stdout); }
  return 0; }
