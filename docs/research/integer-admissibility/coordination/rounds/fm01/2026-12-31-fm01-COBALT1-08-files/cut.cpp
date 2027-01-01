#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef long long ll; typedef __int128 LL;
static inline bool below(ll a, ll b, ll cap){ if(a>cap) return false; LL d=cap-a; return (LL)2*b*b <= d*d; }
int main(int argc,char**argv){
 const int G[6]={1,2,3,4,6,8};
 for(int ai=1;ai<argc;ai++){ int K=atoi(argv[ai]); ll X=1LL<<K; ll N=0,P[6]={0};
  const long double r2=sqrtl(2.0L); ll bmax=(ll)(2*X/(2*r2))+2;
  for(ll b=0;b<=bmax;b++){ ll a0=(ll)floorl(b*r2)-2;
   for(ll a=a0;a<=a0+4;a++){
    if(a<0) continue; if(a==0&&b==0) continue;
    if(!((LL)(a+1)*(a+1) >= (LL)2*b*b)) continue;
    if(!((LL)2*a*a <= (LL)(2*b+1)*(2*b+1))) continue;
    if(below(a,b,X)) continue; if(!below(a,b,2*X)) continue;
    N++;
    ll x=a,y=b; int t=0; int T=K+8; int ok[6]; for(int g=0;g<6;g++) ok[g]=1;
    while(t<T){ ll nx,ny; LL u=2*(LL)x+1; if(u*u > (LL)8*y*y){nx=2*y;ny=x;} else {nx=2*x-2*y+1; ny=2*y-1-x;}
      x=nx;y=ny;t++;
      int any=0;
      for(int g=0;g<6;g++) if(ok[g] && t<=K+G[g]){ if(!below(x,y,X<<G[g])) ok[g]=0; else any=1; }
      if(!any) break; }
    for(int g=0;g<6;g++) P[g]+=ok[g];
   }}
  for(int g=0;g<6;g++) printf("%d %d %lld %lld\n",K,G[g],N,P[g]);
 }}
