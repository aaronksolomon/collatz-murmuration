#include <cstdio>
#include <cstdlib>
typedef unsigned __int128 U;
int main(int argc,char**argv){
 for(int ai=1;ai<argc;ai++){ int n=atoi(argv[ai]); unsigned long long X=1ULL<<n; int mx1=0,mx4=0; long long c1=0,c4=0,stopped=0; double s1=0,s4=0;
  const U CAP=((U)1)<<100;
  for(unsigned long long x0=X;x0<2*X;x0++){
    U x=x0; int v1=0,v4=0;
    for(int t=0;t<4*n;t++){
      if(x>=X && x<2*X){ v4++; if(t<n) v1++; }
      x = (x&1) ? (5*x+1)/2 : x/2;
      if(x>CAP){ stopped++; break; }
    }
    s1+=v1; s4+=v4;
    if(v1>mx1){mx1=v1;c1=1;} else if(v1==mx1) c1++;
    if(v4>mx4){mx4=v4;c4=1;} else if(v4==mx4) c4++;
  }
  printf("n %d band %llu | n steps: largest %d attained by %lld, mean %.3f | 4n steps: largest %d attained by %lld, mean %.3f | stopped above 2^100: %lld\n",n,X,mx1,c1,s1/X,mx4,c4,s4/X,stopped);
  fflush(stdout);
 }}
