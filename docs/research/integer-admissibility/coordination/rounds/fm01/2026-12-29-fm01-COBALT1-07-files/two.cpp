#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef long long ll; typedef __int128 LL;
static inline bool below(ll a, ll b, ll cap){ if(a>cap) return false; LL d=cap-a; return (LL)2*b*b <= d*d; }
int main(int argc,char**argv){
 for(int ai=1;ai<argc;ai++){ int K=atoi(argv[ai]); ll X=1LL<<K; int T1=K,T2=2*K;
  ll N[12]={0},F[12]={0},Bk[12]={0},Two[12]={0};
  ll F2=0,B2=0,D2=0,S2=0,S1=0,A0=0; int ptb=-1; bool ptop=false;
  const long double r2=sqrtl(2.0L); ll bmax=(ll)(X/(2*r2))+2;
  for(ll b=0;b<=bmax;b++){ ll a0=(ll)floorl(b*r2)-2;
   for(ll a=a0;a<=a0+4;a++){
    if(a<0) continue; if(a==0&&b==0) continue;
    if(!((LL)(a+1)*(a+1) >= (LL)2*b*b)) continue;
    if(!((LL)2*a*a <= (LL)(2*b+1)*(2*b+1))) continue;
    if(!below(a,b,X)) continue;
    ll x=a,y=b; int tf=0;
    while(tf<T2){ ll nx,ny; if(x&1){nx=x+y; ny=(x+2*y+1)/2;} else {nx=y; ny=x/2;}
      if(!below(nx,ny,X)) break; x=nx;y=ny;tf++; }
    x=a;y=b; int tb=0;
    while(tb<T2){ ll nx,ny; LL u=2*(LL)x+1; if(u*u > (LL)8*y*y){nx=2*y;ny=x;} else {nx=2*x-2*y+1; ny=2*y-1-x;}
      if(nx<0||ny<0){ printf("NONNATIVE %lld %lld\n",a,b); return 1; }
      if(!below(nx,ny,X)) break; x=nx;y=ny;tb++; }
    int d=0; while(d<11 && below(a,b,X>>(d+1))) d++;
    A0++; N[d]++; bool f1=tf>=T1,b1=tb>=T1; F[d]+=f1; Bk[d]+=b1; Two[d]+=(f1&&b1);
    if(d==0){ bool f2=tf>=T2,b2=tb>=T2; F2+=f2;B2+=b2;D2+=(f2&&b2);
      if(ptop){ S1+=(f1&&ptb>=T1); S2+=(f2&&ptb>=T2);} }
    ptb=tb; ptop=(d==0);
   }}
  printf("K %d all %lld\n",K,A0);
  printf(" top T=K : N %lld Af %lld Ab %lld A2 %lld shuffled %lld R %.3f Rctl %.3f\n",N[0],F[0],Bk[0],Two[0],S1,
    (double)Two[0]*N[0]/((double)F[0]*Bk[0]),(double)S1*N[0]/((double)F[0]*Bk[0]));
  printf(" top T=2K: N %lld Af %lld Ab %lld A2 %lld shuffled %lld R %.3f Rctl %.3f\n",N[0],F2,B2,D2,S2,
    (double)D2*N[0]/((double)F2*B2),(double)S2*N[0]/((double)F2*B2));
  for(int d=0;d<=10;d++) printf("  d %2d N %lld Af %lld Ab %lld A2 %lld R %.3f\n",d,N[d],F[d],Bk[d],Two[d],(double)Two[d]*N[d]/((double)F[d]*Bk[d]+1e-300));
  fflush(stdout);
 }}
