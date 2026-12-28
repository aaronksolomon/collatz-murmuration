/* BI01 COPPER1/07 run 4.  Control: F_2[x], multiplier 1+x.  A polynomial is a bit mask, (1+x)P = P ^ (P<<1).
   The changes of P padded by a zero at each end are the coefficients of (1+x)P.
   Seeds G with G(0)=1, deg G < B (default 24), rows (1+x)^t G, t < 64; c_t = weight((1+x)^{t+1} G).
   Output: for each J the least C_J(G) = sum_{t<J} c_t, over all seeds and over seeds with G(1)=1;
   number of rows where a seed with G(1)=1 has weight((1+x)^n G) < 2^{s_2(n)} (the n=1 case of the
   Massey-Costello-Justesen bound says none); longest initial stretch with c_t <= T. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
#define JMAX 64
#define NT 6
static inline int wt(u128 y){ return __builtin_popcountll((uint64_t)y)+__builtin_popcountll((uint64_t)(y>>64)); }
int main(int argc,char**argv){
  int B = argc>1 ? atoi(argv[1]) : 24;
  int Ts[NT]={2,4,8,16,32,64};
  int one[JMAX], S1[JMAX]; { u128 P=1; int S=0; for(int t=0;t<JMAX;t++){ P^=P<<1; one[t]=wt(P); S+=one[t]; S1[t]=S; } }
  int minA[JMAX], minO[JMAX]; uint64_t cA[JMAX], cO[JMAX]; uint32_t aA[JMAX], aO[JMAX];
  for(int j=0;j<JMAX;j++){minA[j]=minO[j]=1<<30;cA[j]=cO[j]=0;aA[j]=aO[j]=0;}
  int maxlen[NT]={0}; uint32_t arglen[NT]={0}; uint64_t viol=0, rowsO=0;
  for(uint64_t G=3; G < ((uint64_t)1<<B); G+=2){
    int odd = __builtin_popcountll(G)&1; u128 P=G; int S=0, runmax=0, len[NT]; for(int z=0;z<NT;z++) len[z]=JMAX;
    for(int t=0;t<JMAX;t++){ P^=P<<1; int c=wt(P); S+=c;
      if(S<minA[t]){minA[t]=S;cA[t]=1;aA[t]=(uint32_t)G;} else if(S==minA[t]) cA[t]++;
      if(odd){ rowsO++; if(c<one[t]) viol++;
        if(S<minO[t]){minO[t]=S;cO[t]=1;aO[t]=(uint32_t)G;} else if(S==minO[t]) cO[t]++; }
      if(c>runmax){ for(int z=0;z<NT;z++) if(Ts[z]>=runmax && Ts[z]<c && len[z]==JMAX) len[z]=t; runmax=c; } }
    for(int z=0;z<NT;z++) if(len[z]>maxlen[z]){maxlen[z]=len[z];arglen[z]=(uint32_t)G;} }
  printf("# run4: seeds G(0)=1, 3 <= G < 2^%d as bit masks, rows t < %d\n",B,JMAX);
  printf("# rows of seeds with G(1)=1: %llu; rows with weight below that of the seed 1: %llu\n",(unsigned long long)rowsO,(unsigned long long)viol);
  printf("# J  C_J(1)  min all seeds (count, smallest)  min seeds with G(1)=1 (count, smallest)\n");
  for(int j=0;j<JMAX;j++) printf("%2d %6d %6d %8llu %8u %6d %8llu %8u\n",j+1,S1[j],minA[j],(unsigned long long)cA[j],aA[j],minO[j],(unsigned long long)cO[j],aO[j]);
  printf("# T  longest initial stretch with all c_t <= T (64 = not ended)  a seed\n");
  for(int z=0;z<NT;z++) printf("%2d %3d %8u\n",Ts[z],maxlen[z],arglen[z]);
  return 0; }
