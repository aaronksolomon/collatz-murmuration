#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef long long ll; typedef __int128 LL;
static inline bool below(ll a, ll b, LL cap){ if((LL)a>cap) return false; LL d=cap-a; return (LL)2*b*b <= d*d; }
int main(int argc,char**argv){
 for(int ai=1;ai<argc;ai++){ int n=atoi(argv[ai]); ll X=1LL<<n; ll N=0; int mx1=0,mx4=0; ll c1=0,c4=0; double s1=0,s4=0;
  const long double r2=sqrtl(2.0L); ll bmax=(ll)(2*X/(2*r2))+2;
  for(ll b=0;b<=bmax;b++){ ll a0=(ll)floorl(b*r2)-2;
   for(ll a=a0;a<=a0+4;a++){
    if(a<0) continue; if(a==0&&b==0) continue;
    if(!((LL)(a+1)*(a+1) >= (LL)2*b*b)) continue;
    if(!((LL)2*a*a <= (LL)(2*b+1)*(2*b+1))) continue;
    if(below(a,b,X)) continue; if(!below(a,b,2*X)) continue;
    N++;
    LL x=a,y=b; int v1=0,v4=0;
    for(int t=0;t<4*n;t++){
      bool in=false;
      if(x< (LL)4*X && y<(LL)4*X){ in = !below((ll)x,(ll)y,X) && below((ll)x,(ll)y,2*X); }
      if(in){ v4++; if(t<n) v1++; }
      LL nx,ny; if(x&1){nx=x+y; ny=(x+2*y+1)/2;} else {nx=y; ny=x/2;}
      x=nx;y=ny;
    }
    s1+=v1; s4+=v4;
    if(v1>mx1){mx1=v1;c1=1;} else if(v1==mx1) c1++;
    if(v4>mx4){mx4=v4;c4=1;} else if(v4==mx4) c4++;
   }}
  printf("n %d band %lld | n steps: largest %d attained by %lld, mean %.3f | 4n steps: largest %d attained by %lld, mean %.3f\n",n,N,mx1,c1,s1/N,mx4,c4,s4/N);
  fflush(stdout);
 }}
