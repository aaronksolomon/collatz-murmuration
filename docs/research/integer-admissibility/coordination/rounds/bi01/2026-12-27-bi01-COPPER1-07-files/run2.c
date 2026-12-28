/* BI01 COPPER1/07 run 2.  Theorem S without the term for surviving runs, all odd N < 2^B (default 22), 0 <= k < m < 60:
   slack(k,m) = c_m + sum_{j=k}^{m-1} max(0, c_j - theta (m-1-j)) - (theta (m-k) - 1 + c_k)  must be > 0.
   Output: least slack for each distance D = m-k, with a seed and k. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
#define JMAX 60
static inline int chg(u128 n){ u128 y = n ^ (n>>1);
  return __builtin_popcountll((uint64_t)y) + __builtin_popcountll((uint64_t)(y>>64)) + (int)(n&1); }
int main(int argc,char**argv){
  int B = argc>1 ? atoi(argv[1]) : 22; const double th=log2(3.0);
  double mn[JMAX]; uint32_t an[JMAX]; int ak[JMAX]; for(int d=0;d<JMAX;d++) mn[d]=1e300;
  uint64_t fails=0, tests=0;
  for(uint64_t N=1; N < ((uint64_t)1<<B); N+=2){
    int c[JMAX]; u128 n=N; for(int t=0;t<JMAX;t++){ c[t]=chg(n); n=n*3; }
    for(int m=1;m<JMAX;m++){ double acc=0;
      for(int k=m-1;k>=0;k--){ double x=c[k]-th*(m-1-k); if(x>0) acc+=x;
        double s = c[m]+acc-(th*(m-k)-1+c[k]); tests++; if(!(s>0)) fails++;
        int d=m-k; if(s<mn[d]){mn[d]=s;an[d]=(uint32_t)N;ak[d]=k;} } } }
  printf("# run2: odd N < 2^%d, 0<=k<m<%d: tests %llu, failures %llu\n",B,JMAX,(unsigned long long)tests,(unsigned long long)fails);
  printf("# D=m-k  least slack  seed  k\n");
  for(int d=1;d<JMAX;d++) printf("%2d %9.4f %8u %2d\n",d,mn[d],an[d],ak[d]);
  return 0; }
