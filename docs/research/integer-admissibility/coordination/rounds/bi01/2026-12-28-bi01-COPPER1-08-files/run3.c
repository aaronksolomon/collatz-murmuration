/* BI01 COPPER1/08 run 3.  Control over F_2[x], multiplier 1+x, cut off at x^j.  For each j in [jmin,jmax]:
   over all seeds G with G(0)=1 and deg G < j, the least value of max_{t<D} weight((1+x)^t G mod x^j), D = ceil(0.64 j).
   A polynomial is a bit mask; (1+x)P = P ^ (P<<1).  Prints the least value, one seed reaching it, and the value for G = 1. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
int main(int argc,char**argv){
  int jmin=argc>1?atoi(argv[1]):6, jmax=argc>2?atoi(argv[2]):34;
  printf("# run3: j  D  least over seeds of the largest weight in D rows  a seed (bit mask, hex)  value for the seed 1  j/2\n");
  for(int j=jmin;j<=jmax;j++){
    int D=(64*j+99)/100; uint64_t mask=(1ULL<<j)-1, half=1ULL<<(j-1);
    int one=0; { uint64_t P=1; for(int t=0;t<D;t++){ int w=__builtin_popcountll(P); if(w>one) one=w; P=(P^(P<<1))&mask; } }
    int best=one; uint64_t arg=1;
    #pragma omp parallel
    { int lb=one; uint64_t la=1;
      #pragma omp for schedule(dynamic,1<<16)
      for(uint64_t i=0;i<half;i++){ uint64_t P=2*i+1; int mx=0, lim=lb;
        for(int t=0;t<D;t++){ int w=__builtin_popcountll(P); if(w>mx){ mx=w; if(mx>lim) break; } P=(P^(P<<1))&mask; }
        if(mx<lb || (mx==lb && 2*i+1<la && mx<=lim)){ if(mx<lb || 2*i+1<la){ lb=mx; la=2*i+1; } } }
      #pragma omp critical
      { if(lb<best || (lb==best && la<arg)){best=lb;arg=la;} }
    }
    printf("%2d %2d %3d %12llx %3d %5.1f\n",j,D,best,(unsigned long long)arg,one,j/2.0); fflush(stdout);
  }
  return 0; }
