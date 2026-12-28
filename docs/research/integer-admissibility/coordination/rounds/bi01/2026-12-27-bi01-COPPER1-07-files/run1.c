/* BI01 COPPER1/07 run 1.  Exhaustive seeds: all odd N with 3 <= N < 2^B (default B=32), rows 3^t N, t < 60.
   changes(n) = number of places i >= 0 where bit i differs from bit i-1 (bit -1 = 0, one zero above the top)
              = popcount(n ^ (n>>1)) + (n & 1).
   Output: for each J<=60 the least S_J(N) = sum_{t<J} changes(3^t N) over the seeds, how many seeds reach it,
   the smallest such seed; the least value of sum_{t<J}(c_t^2+3*theta*c_t) - theta^2 J^2 (Corollary Q says > 0);
   for T=2,4,..,20 the longest initial stretch of rows with at most T changes; least S_J by bit length of the seed. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define JMAX 60
#define NT 10
static inline int chg(u128 n){ u128 y = n ^ (n>>1);
  return __builtin_popcountll((uint64_t)y) + __builtin_popcountll((uint64_t)(y>>64)) + (int)(n&1); }
typedef struct { int minS[JMAX]; uint64_t cnt[JMAX]; uint32_t arg[JMAX]; double minQ[JMAX]; uint32_t argQ[JMAX];
  int maxlen[NT]; uint32_t arglen[NT]; uint64_t cntlen[NT]; int minB[33][3]; uint32_t argB[33][3]; } res_t;
int main(int argc,char**argv){
  int B = argc>1 ? atoi(argv[1]) : 32;
  const double th = log2(3.0);
  uint64_t half = (uint64_t)1 << (B-1);
  int nth = omp_get_max_threads();
  res_t *R = calloc(nth, sizeof(res_t));
  for(int q=0;q<nth;q++){ for(int j=0;j<JMAX;j++){R[q].minS[j]=1<<30;R[q].minQ[j]=1e300;}
    for(int b=0;b<33;b++)for(int z=0;z<3;z++)R[q].minB[b][z]=1<<30; }
  /* seed 1 */
  int F[JMAX]; { u128 n=1; int S=0; for(int t=0;t<JMAX;t++){ S+=chg(n); F[t]=S; n=n*3; } }
  #pragma omp parallel
  { res_t *r = &R[omp_get_thread_num()];
    #pragma omp for schedule(static)
    for(uint64_t i=1;i<half;i++){
      uint32_t N=(uint32_t)(2*i+1); u128 n=N; int S=0; long long S2=0; int runmax=0; int len[NT];
      for(int z=0;z<NT;z++) len[z]=JMAX;
      int bl = 64-__builtin_clzll((uint64_t)N);
      for(int t=0;t<JMAX;t++){
        int c=chg(n); S+=c; S2+=(long long)c*c;
        if(S<r->minS[t]){r->minS[t]=S;r->cnt[t]=1;r->arg[t]=N;} else if(S==r->minS[t]) r->cnt[t]++;
        double Q=(double)S2+3.0*th*S-th*th*(double)(t+1)*(double)(t+1);
        if(Q<r->minQ[t]){r->minQ[t]=Q;r->argQ[t]=N;}
        if(c>runmax){ /* T = 2(z+1); stretch for T ends at t when runmax first exceeds T */
          for(int z=0;z<NT;z++){ int T=2*(z+1); if(T>=runmax && T<c && len[z]==JMAX) len[z]=t; }
          runmax=c; }
        if(t==19){ if(S<r->minB[bl][0]){r->minB[bl][0]=S;r->argB[bl][0]=N;} }
        else if(t==39){ if(S<r->minB[bl][1]){r->minB[bl][1]=S;r->argB[bl][1]=N;} }
        else if(t==59){ if(S<r->minB[bl][2]){r->minB[bl][2]=S;r->argB[bl][2]=N;} }
        n=n*3;
      }
      for(int z=0;z<NT;z++){ if(len[z]>r->maxlen[z]){r->maxlen[z]=len[z];r->arglen[z]=N;r->cntlen[z]=1;} else if(len[z]==r->maxlen[z]) r->cntlen[z]++; }
    }
  }
  res_t M=R[0];
  for(int q=1;q<nth;q++){
    for(int j=0;j<JMAX;j++){
      if(R[q].minS[j]<M.minS[j]){M.minS[j]=R[q].minS[j];M.cnt[j]=R[q].cnt[j];M.arg[j]=R[q].arg[j];}
      else if(R[q].minS[j]==M.minS[j]){M.cnt[j]+=R[q].cnt[j]; if(R[q].arg[j]<M.arg[j])M.arg[j]=R[q].arg[j];}
      if(R[q].minQ[j]<M.minQ[j]){M.minQ[j]=R[q].minQ[j];M.argQ[j]=R[q].argQ[j];} }
    for(int z=0;z<NT;z++){
      if(R[q].maxlen[z]>M.maxlen[z]){M.maxlen[z]=R[q].maxlen[z];M.arglen[z]=R[q].arglen[z];M.cntlen[z]=R[q].cntlen[z];}
      else if(R[q].maxlen[z]==M.maxlen[z]){M.cntlen[z]+=R[q].cntlen[z]; if(R[q].arglen[z]<M.arglen[z])M.arglen[z]=R[q].arglen[z];} }
    for(int b=0;b<33;b++)for(int z=0;z<3;z++) if(R[q].minB[b][z]<M.minB[b][z]){M.minB[b][z]=R[q].minB[b][z];M.argB[b][z]=R[q].argB[b][z];}
  }
  printf("# run1: odd seeds 3 <= N < 2^%d, rows t < %d, threads %d\n",B,JMAX,nth);
  printf("# J  F(J)=S_J(1)  min_{N>=3} S_J(N)  seeds_at_min  smallest_seed  min-F  minQslack  seedQ\n");
  for(int j=0;j<JMAX;j++) printf("%2d %5d %5d %10llu %10u %4d %10.3f %10u\n",j+1,F[j],M.minS[j],(unsigned long long)M.cnt[j],M.arg[j],M.minS[j]-F[j],M.minQ[j],M.argQ[j]);
  printf("# stretch: T  longest initial stretch with all changes<=T (60 = not ended)  seeds  smallest seed  bound T^2/(2th^2)+3T/(2th)+1\n");
  for(int z=0;z<NT;z++){ int T=2*(z+1); printf("%2d %3d %10llu %10u %8.2f\n",T,M.maxlen[z],(unsigned long long)M.cntlen[z],M.arglen[z],T*T/(2*th*th)+3*T/(2*th)+1); }
  printf("# by bit length of the seed: bits  min S_20 (seed)  min S_40 (seed)  min S_60 (seed);  F(20)=%d F(40)=%d F(60)=%d\n",F[19],F[39],F[59]);
  for(int b=2;b<=B;b++) printf("%2d %5d %10u %5d %10u %5d %10u\n",b,M.minB[b][0],M.argB[b][0],M.minB[b][1],M.argB[b][1],M.minB[b][2],M.argB[b][2]);
  return 0; }
