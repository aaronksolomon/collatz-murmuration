/* BI01 COPPER1/08 run 2.  For each j in [jmin, jmax]: over all windows of D = ceil(0.64 j) consecutive exponents n
   in the full period 2^(j-2) of 3^n modulo 2^j, and both signs (so over every odd residue k and the rows k 3^b,
   b < D), the least value of the largest kappa_j, where kappa_j(r) = number of places i < j at which digit i of r
   differs from digit i-1 (digit -1 = 0).  Windows are cyclic.  Prints the least value, how many windows reach it,
   one such window (sign, first exponent), and the bound of Corollary W_j. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
static inline int kap(uint64_t r, uint64_t mask){ return __builtin_popcountll((r ^ (r<<1)) & mask); }
static uint64_t pow3(uint64_t e, uint64_t mask){ uint64_t b=3,r=1; while(e){ if(e&1) r=(r*b)&mask; b=(b*b)&mask; e>>=1;} return r; }
typedef struct { int cnt[80]; int cur; } win_t;
static inline void wadd(win_t*w,int v){ w->cnt[v]++; if(v>w->cur) w->cur=v; }
static inline void wdel(win_t*w,int v){ w->cnt[v]--; while(w->cur>0 && w->cnt[w->cur]==0) w->cur--; }
int main(int argc,char**argv){
  int jmin=argc>1?atoi(argv[1]):6, jmax=argc>2?atoi(argv[2]):38; const double th=log2(3.0);
  printf("# run2: j  D  period  least over windows of the largest kappa_j  windows at the least  one window (sign, first exponent)  bound of Corollary W_j  j/2\n");
  for(int j=jmin;j<=jmax;j++){
    int D=(64*j+99)/100; uint64_t mask=(j==64)?~0ULL:((1ULL<<j)-1), P=1ULL<<(j-2);
    int nth=omp_get_max_threads(); if((uint64_t)nth>P) nth=1;
    int best=1000; uint64_t nbest=0, argn=0; int args=0;
    #pragma omp parallel num_threads(nth)
    { int id=omp_get_thread_num(); uint64_t lo=P/nth*id, hi=(id==nth-1)?P:P/nth*(id+1);
      /* windows starting at n0 in [lo,hi): rows n0..n0+D-1 (cyclic) */
      int lb=1000; uint64_t lc=0, la=0; int ls=0;
      uint64_t r=pow3(lo,mask); int *bufp=malloc(sizeof(int)*D), *bufm=malloc(sizeof(int)*D);
      win_t wp={{0},0}, wm={{0},0};
      int slot=0;
      for(uint64_t n=lo; n<hi+D-1; n++, slot=(slot+1==D)?0:slot+1){
        int vp=kap(r,mask), vm=kap((0-r)&mask,mask);
        if(n-lo>=(uint64_t)D){ wdel(&wp,bufp[slot]); wdel(&wm,bufm[slot]); }
        bufp[slot]=vp; bufm[slot]=vm; wadd(&wp,vp); wadd(&wm,vm);
        if(n-lo>=(uint64_t)(D-1)){ uint64_t n0=n-(D-1);
          if(wp.cur<lb){lb=wp.cur;lc=1;la=n0;ls=1;} else if(wp.cur==lb) lc++;
          if(wm.cur<lb){lb=wm.cur;lc=1;la=n0;ls=-1;} else if(wm.cur==lb) lc++; }
        r=(r*3)&mask; }
      free(bufp); free(bufm);
      #pragma omp critical
      { if(lb<best){best=lb;nbest=lc;argn=la;args=ls;} else if(lb==best){ nbest+=lc; if(la<argn){argn=la;args=ls;} } }
    }
    double X = th*(D-1) < j ? th*(D-1) : j; double bound = th*(sqrt(2*X/th+2)-1.5);
    printf("%2d %2d %12llu %3d %12llu  %+d %12llu  %6.2f %5.1f\n",j,D,(unsigned long long)P,best,(unsigned long long)nbest,args,(unsigned long long)argn,bound,j/2.0);
    fflush(stdout);
  }
  return 0; }
