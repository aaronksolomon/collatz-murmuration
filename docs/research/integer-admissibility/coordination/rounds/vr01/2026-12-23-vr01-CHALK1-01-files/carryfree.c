/* Control of CINDER1/01 s.5.4 over F_2[x]: L(A)=(m A + A(0))/x = xA+A+floor(A/x), m=1+x+x^2, parity = A(0).
   Starts of length beta (degree beta-1) alive after parities 0..beta+t for the word 11; survivors of 420 steps.
   L is linear, so L^d(r+x^d)=L^d(r)+L^d(x^d). Coefficients are kept to x^447: enough for 447 later parities.
   gcc -O3 -march=native carryfree.c -o carryfree ; ./carryfree 34 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef struct{u64 w[7];}P;
static inline P L(P a){P r;for(int i=0;i<7;i++)r.w[i]=a.w[i]^(a.w[i]<<1|(i?a.w[i-1]>>63:0))^(a.w[i]>>1|(i<6?a.w[i+1]<<63:0));return r;}
static P X[64]; static int B; static u64 al[64][430], res[64], odd[64], own[64];
static void rec(u64 n,int be,int d,P v,int last){
  res[d]++;
  if(d==B){ if(!be)return; int t=d-be; for(;d<420;d++,t++){int e=v.w[0]&1;if(e&&last)return;al[be][t]++;last=e;v=L(v);} al[be][429]++;
    if(!(n&0x5555555555555555ull))odd[be]++; return; }
  for(int b=0;b<2;b++){P x=v;if(b)for(int i=0;i<7;i++)x.w[i]^=X[d].w[i]; int e=x.w[0]&1; if(e&&last)continue;
    int q=b?d+1:be; if(!b&&q)al[q][d-q]++; if(b)own[q]++; rec(b?n|1ull<<d:n,q,d+1,L(x),e);} }
int main(int c,char**a){B=atoi(a[1]);
  for(int d=0;d<B;d++){P p;memset(&p,0,sizeof p);p.w[0]=1ull<<d;for(int i=0;i<d;i++)p=L(p);X[d]=p;}
  P z;memset(&z,0,sizeof z);rec(0,0,0,z,0);
  printf("residues alive at depth d:");for(int d=0;d<=B;d++)printf(" %llu",(unsigned long long)res[d]);printf("\n");
  for(int b=1;b<=B;b++){printf("beta %d never_fail_420 %llu of_which_odd_exponents_only %llu own_digits_passed %llu alive",b,(unsigned long long)al[b][429],(unsigned long long)odd[b],(unsigned long long)own[b]);
    for(int t=0;t<=40;t++)printf(" %llu",(unsigned long long)al[b][t]);printf("\n");}
}
