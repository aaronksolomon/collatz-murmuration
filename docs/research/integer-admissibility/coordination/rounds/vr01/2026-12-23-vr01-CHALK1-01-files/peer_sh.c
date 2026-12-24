/* Peer check for CLOVER1 (local rule 1): least s_h(x^n), h=x^3+x+1 over F_2, on [2^k,2^(k+1)), k<=K. CHALK1, VR01.
   Digits of base h are polynomials of degree <3, coded 0..7 (bit j = coefficient of x^j).
   Squaring: (sum d_i h^i)^2 = sum d_i^2 h^(2i), and d^2 = q h + r with deg q <= 1, so digit i becomes (r, q) at places
   2i, 2i+1 with no carry (x^4 = x h + x^2 + x).  Multiplying by x: x d = c h + m(d), c = coefficient of x^2 in d, so
   the new digit is m(d_i) + c(d_(i-1)).  With zeros on both sides, the counts P[a][b] of adjacent places (lower a,
   higher b), (a,b) != (0,0), evolve exactly; s_h = sum of P[a][b] over a != 0.  x^(2m+b) = x^b (x^m)^2.
   gcc -O3 -march=native -fopenmp peer_sh.c -o peer_sh ; ./peer_sh K [dump] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint32_t u32; typedef uint64_t u64;
static int R[8],Qd[8],Mx[8],Cx[8];
static int K,dump; static u32 tA[2][64][2]; /* target pair indices of the two new pairs */
static u32 wl[2][64];                        /* nonzero places contributed, for the last level */
static u64 best[40]; static u64 arg[40]; static u64 ties[40];
static inline void child(const u32*P,u32*Q,int b){ memset(Q,0,256); for(int p=1;p<64;p++){u32 v=P[p]; if(!v)continue; Q[tA[b][p][0]]+=v; Q[tA[b][p][1]]+=v;} Q[0]=0; }
static inline u64 sval(const u32*P){u64 s=0;for(int p=8;p<64;p++)s+=P[p];return s;}
typedef struct{u64 b[40],a[40],t[40];}Loc;
static void dfs(const u32*P,int d,u64 n,Loc*L){ /* P = pairs of x^n, n has d bits after the leading 1 */
  u64 s=sval(P); if(s<L->b[d]){L->b[d]=s;L->a[d]=n;L->t[d]=1;} else if(s==L->b[d]){L->t[d]++; if(n<L->a[d])L->a[d]=n;}
  if(dump&&d<=11)printf("n %llu s %llu\n",(unsigned long long)n,(unsigned long long)s);
  if(d==K)return;
  if(d==K-1){ for(int b=0;b<2;b++){u64 t=0;for(int p=1;p<64;p++)t+=(u64)P[p]*wl[b][p]; u64 m=2*n+b;
      if(t<L->b[K]){L->b[K]=t;L->a[K]=m;L->t[K]=1;} else if(t==L->b[K]){L->t[K]++; if(m<L->a[K])L->a[K]=m;}} return; }
  u32 Q[64]; for(int b=0;b<2;b++){ child(P,Q,b); dfs(Q,d+1,2*n+b,L);} }
int main(int c,char**v){ K=atoi(v[1]); dump=c>2;
  for(int d=0;d<8;d++){int a0=d&1,a1=d>>1&1,a2=d>>2&1; R[d]=a0|(a2<<1)|((a1^a2)<<2); Qd[d]=a2?2:0; Mx[d]=a2|((a0^a2)<<1)|(a1<<2); Cx[d]=a2;}
  for(int a=0;a<8;a++)for(int b=0;b<8;b++){int p=a*8+b; /* index = lower*8+higher */
    tA[0][p][0]=R[a]*8+Qd[a]; tA[0][p][1]=Qd[a]*8+R[b];
    int e1=Mx[Qd[a]]^Cx[R[a]], e2=Mx[R[b]]^Cx[Qd[a]], e3=Mx[Qd[b]]^Cx[R[b]];
    tA[1][p][0]=e1*8+e2; tA[1][p][1]=e2*8+e3;
    wl[0][p]=(R[a]!=0)+(Qd[a]!=0); wl[1][p]=(e1!=0)+(e2!=0); }
  /* sanity: lower letter of the two new pairs from (a,b) must be the place's own letter */
  u32 P[64]={0}; P[0*8+2]=1; P[2*8+0]=1;   /* x^1: one digit x */
  for(int i=0;i<=K;i++)best[i]=~0ull;
  int D0=(K>=8&&!dump)?6:0; u32 (*S)[64]=malloc(sizeof(u32[64])*(1<<D0)); u64*N=malloc(8<<D0); int ns=0;
  Loc G; for(int i=0;i<40;i++){G.b[i]=~0ull;G.a[i]=0;G.t[i]=0;}
  /* expand the top D0 levels serially */
  { u32 (*cur)[64]=malloc(sizeof(u32[64])*(1<<D0)),(*nx)[64]=malloc(sizeof(u32[64])*(1<<D0)); u64*cn=malloc(8<<D0),*nn=malloc(8<<D0); int m=1;
    memcpy(cur[0],P,256); cn[0]=1;
    for(int d=0;d<D0;d++){ for(int i=0;i<m;i++){u64 s=sval(cur[i]); if(s<G.b[d]){G.b[d]=s;G.a[d]=cn[i];G.t[d]=1;}else if(s==G.b[d]){G.t[d]++;if(cn[i]<G.a[d])G.a[d]=cn[i];}
        for(int b=0;b<2;b++){child(cur[i],nx[2*i+b],b); nn[2*i+b]=2*cn[i]+b;}} m*=2; u32(*t)[64]=cur;cur=nx;nx=t; u64*tt=cn;cn=nn;nn=tt; }
    ns=m; S=cur; N=cn; }
  #pragma omp parallel
  { Loc L; for(int i=0;i<40;i++){L.b[i]=~0ull;L.a[i]=0;L.t[i]=0;}
    #pragma omp for schedule(dynamic,1)
    for(int i=0;i<ns;i++) dfs(S[i],D0,N[i],&L);
    #pragma omp critical
    for(int d=D0;d<=K;d++){ if(L.b[d]<G.b[d]){G.b[d]=L.b[d];G.a[d]=L.a[d];G.t[d]=L.t[d];} else if(L.b[d]==G.b[d]){G.t[d]+=L.t[d]; if(L.a[d]<G.a[d])G.a[d]=L.a[d];} } }
  for(int d=0;d<=K;d++){ u64 a=G.a[d]; int j=0; while(a%2==0){a/=2;j++;} printf("k %d least %llu attained %llu times smallest n %llu = %llu*2^%d\n",d,(unsigned long long)G.b[d],(unsigned long long)G.t[d],(unsigned long long)G.a[d],(unsigned long long)a,j);}
}
