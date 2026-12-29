/* BI01 COPPER1/09 run 2.  The control, q = 2^a.  For a seed G (G(0)=1, deg < q) and rows P_t = (1+x)^t G mod x^q,
   W(t) = weight(P_t), top(t) = coefficient of x^(q-1) in P_t.  Tests of three candidate statements:
   H1: max { W(t) : top(t) = 1 } >= q/2.      H2: sum over rows with top(t)=1 of (2 W(t) - q) >= 0.
   H3: max_t ( W(t) + W(t+q/2) ) >= q.
   Exhaustive for q = 8, 16, 32.  For q = 64: every seed with exactly 3, 5 or 7 terms in the y-basis, one of them y^0
   (the statements are invariant under shifts), and 2*10^7 uniform random seeds (xorshift, fixed seed).
   Prints for each class the number of seeds, the failures of H1, H2, H3 with the smallest failing seed, the least
   value of max{W(t): top(t)=1}, and how many seeds have their overall maximum on a row with top = 1. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef struct { uint64_t n, f1, f2, f3, s1, s2, s3, ontop; int mintop; } acc_t;
static inline void test(uint64_t G,int q,uint64_t mask,acc_t*A){
  int W[64]; int top[64]; uint64_t P=G; for(int t=0;t<q;t++){ W[t]=__builtin_popcountll(P); top[t]=(int)((P>>(q-1))&1); P=(P^(P<<1))&mask; }
  int mt=-1, mall=0; long s=0; int m3=0;
  for(int t=0;t<q;t++){ if(W[t]>mall) mall=W[t]; if(top[t]){ if(W[t]>mt) mt=W[t]; s+=2*W[t]-q; } }
  for(int t=0;t<q/2;t++){ int v=W[t]+W[t+q/2]; if(v>m3) m3=v; }
  A->n++; if(2*mt<q){ A->f1++; if(G<A->s1) A->s1=G; } if(s<0){ A->f2++; if(G<A->s2) A->s2=G; } if(m3<q){ A->f3++; if(G<A->s3) A->s3=G; }
  if(mt<A->mintop) A->mintop=mt; if(mt==mall) A->ontop++; }
static void merge(acc_t*a,const acc_t*b){ a->n+=b->n;a->f1+=b->f1;a->f2+=b->f2;a->f3+=b->f3;a->ontop+=b->ontop; if(b->s1<a->s1)a->s1=b->s1; if(b->s2<a->s2)a->s2=b->s2; if(b->s3<a->s3)a->s3=b->s3; if(b->mintop<a->mintop)a->mintop=b->mintop; }
static void show(const char*name,int q,const acc_t*A){ printf("%-34s q=%2d seeds %12llu | H1 fails %10llu (%llx) | H2 fails %10llu (%llx) | H3 fails %10llu (%llx) | least top-row maximum %2d | maximum on a top row: %llu\n",name,q,(unsigned long long)A->n,(unsigned long long)A->f1,(unsigned long long)(A->f1?A->s1:0),(unsigned long long)A->f2,(unsigned long long)(A->f2?A->s2:0),(unsigned long long)A->f3,(unsigned long long)(A->f3?A->s3:0),A->mintop,(unsigned long long)A->ontop); fflush(stdout); }
#define INIT {0,0,0,0,~0ULL,~0ULL,~0ULL,0,1000}
int main(void){
  for(int a=3;a<=5;a++){ int q=1<<a; uint64_t mask=(1ULL<<q)-1, half=1ULL<<(q-1); acc_t T=INIT;
    #pragma omp parallel
    { acc_t L=INIT;
      #pragma omp for schedule(static)
      for(uint64_t i=0;i<half;i++) test(2*i+1,q,mask,&L);
      #pragma omp critical
      merge(&T,&L); }
    show("all seeds",q,&T); }
  int q=64; uint64_t mask=~0ULL; uint64_t Y[64]; Y[0]=1; for(int s=1;s<64;s++) Y[s]=Y[s-1]^(Y[s-1]<<1);
  { acc_t T=INIT; for(int b=1;b<64;b++) for(int c=b+1;c<64;c++) test(Y[0]^Y[b]^Y[c],q,mask,&T); show("3 terms in the y-basis",q,&T); }
  { acc_t T=INIT;
    #pragma omp parallel
    { acc_t L=INIT;
      #pragma omp for schedule(dynamic,1)
      for(int b=1;b<64;b++) for(int c=b+1;c<64;c++) for(int d=c+1;d<64;d++) for(int e=d+1;e<64;e++) test(Y[0]^Y[b]^Y[c]^Y[d]^Y[e],q,mask,&L);
      #pragma omp critical
      merge(&T,&L); }
    show("5 terms in the y-basis",q,&T); }
  { acc_t T=INIT;
    #pragma omp parallel
    { acc_t L=INIT;
      #pragma omp for schedule(dynamic,1)
      for(int b=1;b<64;b++) for(int c=b+1;c<64;c++) for(int d=c+1;d<64;d++) for(int e=d+1;e<64;e++) for(int f=e+1;f<64;f++) for(int g=f+1;g<64;g++) test(Y[0]^Y[b]^Y[c]^Y[d]^Y[e]^Y[f]^Y[g],q,mask,&L);
      #pragma omp critical
      merge(&T,&L); }
    show("7 terms in the y-basis",q,&T); }
  { acc_t T=INIT;
    #pragma omp parallel
    { acc_t L=INIT; uint64_t x=0x9E3779B97F4A7C15ULL*(omp_get_thread_num()+1);
      #pragma omp for schedule(static)
      for(long i=0;i<20000000;i++){ x^=x<<13; x^=x>>7; x^=x<<17; test(x|1,q,mask,&L); }
      #pragma omp critical
      merge(&T,&L); }
    show("random seeds",q,&T); }
  return 0; }
