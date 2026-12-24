/* Orbits of M(n)=ceil(3n/2): survival past the start's own bit length. CHALK1, VR01, item 6.
   Parity d of the orbit of n0 depends on n0 mod 2^(d+1), and bit d of n0 flips it, so the starts whose first d parities
   pass a test form a binary tree. If r<2^d has v=M^d(r), then r+2^d has M^d = v+3^d.
   Tests on the parity word e_0 e_1 ...:
     mode 3: fails at the first pair 1,1 (n_i = 3 mod 4);   mode 0: at the first pair 0,0 (n_i = 0 mod 4);
     mode 9: fails when a suffix has sum_j e_{i+j}(2/3)^j >= 3/2. By Proposition H of GALENA1/01 this is: some suffix
             exceeds, lexicographically, the greedy expansion w of 1 in base 3/2. State = length of the longest suffix
             that is a prefix of w; next digit e against w[state]: larger -> fail, equal -> state+1, smaller -> 0.
   alive[beta][t] = starts of bit length beta that pass parities 0..beta+t.  v is kept mod 2^128. It is exact at depth B
   (v < 2^128 there for B <= 60), and parity B+s of a start depends only on M^B(n0) mod 2^(s+1), so the tail is exact
   for 127 steps past depth B. The longest tail in the runs below is under 100 steps.
   gcc -O3 -march=native -fopenmp orbit.c -o orbit ; ./orbit mode B */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 W; typedef uint64_t u64;
#define TM 200
static int mode,B; static unsigned char w[400]; static W p3[90];
typedef struct{ u64 al[64][TM]; int rec[64]; u64 who[64]; } Acc;
static inline int step(int st,int e){ /* returns new state or -1 */
  if(mode==9){ int d=w[st]; return e>d?-1:(e==d?st+1:0); }
  int bad=(mode==3); return e==bad?(st?-1:1):0; }
static void tail(Acc*r,u64 n0,int beta,int d,W v,int st){ /* parities 0..d-1 passed, d=B, all higher bits zero */
  for(int t=d-beta;;t++){ st=step(st,(int)(v&1)); if(st<0)return;
    if(t>=TM){fprintf(stderr,"TM\n");exit(1);}
    if(beta+t-B>=127){fprintf(stderr,"precision\n");exit(2);}
    r->al[beta][t]++; if(beta+t>r->rec[beta]){r->rec[beta]=beta+t;r->who[beta]=n0;}
    v+=(v>>1)+(v&1); } }
static void rec(Acc*r,u64 n0,int beta,int d,W v,int st){
  /* parities 0..d-1 of n0 (<2^d, bit length beta) pass; v=M^d(n0) */
  if(d==B){ if(beta)tail(r,n0,beta,d,v,st); return; }
  for(int b=0;b<2;b++){ W x=b?v+p3[d]:v; int s=step(st,(int)(x&1)); if(s<0)continue;
    int be=b?d+1:beta; u64 m=b?n0|(1ull<<d):n0;
    if(!b&&be){ int t=d-be; r->al[be][t]++; if(d>r->rec[be]){r->rec[be]=d;r->who[be]=m;} }
    rec(r,m,be,d+1,x+(x>>1)+(x&1),s); } }
typedef struct{u64 n;int be,d,st;W v;}Node;
static Node *q; static int nq;
static void split(Acc*r,u64 n0,int beta,int d,W v,int st,int D){
  if(d==D){q[nq++]=(Node){n0,beta,d,st,v};return;}
  for(int b=0;b<2;b++){ W x=b?v+p3[d]:v; int s=step(st,(int)(x&1)); if(s<0)continue;
    int be=b?d+1:beta; u64 m=b?n0|(1ull<<d):n0;
    if(!b&&be){ int t=d-be; r->al[be][t]++; if(d>r->rec[be]){r->rec[be]=d;r->who[be]=m;} }
    split(r,m,be,d+1,x+(x>>1)+(x&1),s,D); } }
int main(int c,char**a){
  mode=atoi(a[1]);B=atoi(a[2]);
  /* w: greedy expansion of 1 in base 3/2, x = num/2^i exactly, only parity-size bignum needed: use 32-bit limbs */
  { uint32_t L[40]={1}; int i; /* x=L/2^i in [0,1) after digit; start x=1 */
    for(i=1;i<=400;i++){ u64 cy=0; for(int j=0;j<40;j++){u64 z=3ull*L[j]+cy;L[j]=(uint32_t)z;cy=z>>32;}
      int hb=(L[i/32]>>(i%32))&1; int more=0; for(int j=i+1;j<1280;j++)more|=(L[j/32]>>(j%32))&1; if(more){fprintf(stderr,"exp\n");return 1;}
      w[i-1]=hb; if(hb)L[i/32]&=~(1u<<(i%32)); } }
  p3[0]=1;for(int i=1;i<80;i++)p3[i]=p3[i-1]*3;
  q=malloc(sizeof(Node)*4000000); Acc*T=calloc(1,sizeof(Acc)); split(T,0,0,0,0,0,B<24?1:22);
  #pragma omp parallel
  { Acc*r=calloc(1,sizeof(Acc));
    #pragma omp for schedule(dynamic,16)
    for(int i=0;i<nq;i++)rec(r,q[i].n,q[i].be,q[i].d,q[i].v,q[i].st);
    #pragma omp critical
    for(int b=0;b<64;b++){for(int t=0;t<TM;t++)T->al[b][t]+=r->al[b][t]; if(r->rec[b]>T->rec[b]){T->rec[b]=r->rec[b];T->who[b]=r->who[b];}} }
  printf("mode %d B %d digits ",mode,B);for(int i=0;i<40;i++)printf("%d",w[i]);printf("\n");
  for(int b=1;b<=B;b++){printf("beta %d last %d start %llu alive",b,T->rec[b],(unsigned long long)T->who[b]);
    for(int t=0;t<TM&&T->al[b][t];t++)printf(" %llu",(unsigned long long)T->al[b][t]);printf("\n");}
}
