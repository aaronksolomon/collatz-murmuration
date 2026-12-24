/* Peer check for CRANE1 (local rule 1): max v_2 of 3^h + s1 3^j + s2 3^i + s3, 0<i<j<h<=K, signs +-1, and its winners.
   Exact mod 2^64 (v_2 >= 64 would print 64). Pairs (h,j) and (i,s3) meet when their low bits cancel: hash on low 20 bits.
   CHALK1, VR01.  gcc -O3 -march=native -fopenmp peer_v2.c -o peer_v2 ; ./peer_v2 4096 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
int main(int c,char**v){int K=atoi(v[1]); u64*P=malloc(8*(K+1)); P[0]=1; for(int i=1;i<=K;i++)P[i]=P[i-1]*3;
  /* lower part L = s2*3^i + s3 for 0<i<K, kept with i; upper U = 3^h + s1*3^j ; need v2(U+L) large */
  int best=0; long ties=0; int bh=0,bj=0,bi=0,b1=0,b2=0,b3=0;
  #pragma omp parallel
  { int lb=0; long lt=0; int h0=0,j0=0,i0=0,x1=0,x2=0,x3=0;
    #pragma omp for schedule(dynamic,8)
    for(int h=3;h<=K;h++) for(int j=2;j<h;j++) for(int s1=-1;s1<=1;s1+=2){ u64 U=P[h]+(u64)s1*P[j];
      for(int i=1;i<j;i++) for(int s2=-1;s2<=1;s2+=2){ u64 X=U+(u64)s2*P[i];
        /* s3 = +1 or -1: X+1 or X-1; at most one is 0 mod 4 */
        u64 y=X+1; int s3=1; if(((X-1)&3)==0){y=X-1;s3=-1;}
        int t=y?__builtin_ctzll(y):64; if(t>lb){lb=t;lt=1;h0=h;j0=j;i0=i;x1=s1;x2=s2;x3=s3;} else if(t==lb)lt++; } }
    #pragma omp critical
    { if(lb>best){best=lb;ties=lt;bh=h0;bj=j0;bi=i0;b1=x1;b2=x2;b3=x3;} else if(lb==best)ties+=lt; } }
  printf("K %d max v2 %d ties %ld one winner 3^%d %+d*3^%d %+d*3^%d %+d\n",K,best,ties,bh,b1,bj,b2,bi,b3);
}
