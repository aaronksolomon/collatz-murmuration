/* Exhaustive joint histogram of digit counts on [2^k,2^(k+1)), k<=kmax. CHALK1, VR01, item 5.
   s_b = number of nonzero base-b digits. D_b = number of adjacent unequal digit pairs, no leading zero added.
   gcc -O3 -march=native -fopenmp joint.c -o joint -lm ; ./joint 35 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef uint32_t u32;
#define Q 59049u
static unsigned char s3t[Q], d3t[Q], top3[Q];
static int s3(u64 n){int s=0;while(n){s+=s3t[n%Q];n/=Q;}return s;}
static int D3(u64 n){int d=0,p=n%3;n/=3;while(n){int q=n%3;d+=q!=p;p=q;n/=3;}return d;}
static int s5(u64 n){int s=0;while(n){s+=n%5!=0;n/=5;}return s;}
int main(int c,char**v){
  int K=atoi(v[1]);
  for(u32 i=0;i<Q;i++){u32 n=i;int s=0,d=0,p=-1,t=0;for(int j=0;j<10;j++){int q=n%3;n/=3;s+=q!=0;if(p>=0)d+=q!=p;p=q;}t=p;s3t[i]=s;d3t[i]=d;top3[i]=t;}
  static unsigned char s5t[78125]; for(u32 i=0;i<78125;i++) s5t[i]=s5(i);
  for(int k=4;k<=K;k++){
    u64 A=1ull<<k,B=2ull<<k; static u64 H[64][64]; memset(H,0,sizeof H);
    int md=99,mdj=99,m25=99; u64 minN[64]; for(int i=0;i<64;i++)minN[i]=~0ull;
    #pragma omp parallel
    { u64 h[64][64]; memset(h,0,sizeof h); int a=99,b=99,f=99;
      #pragma omp for schedule(dynamic,64)
      for(u64 q=A/Q;q<=(B-1)/Q;q++){
        u64 lo=q*Q<A?A:q*Q, hi=(q+1)*Q>B?B:(q+1)*Q; int sh=s3(q),l3=q%3,dh=q?D3(q):0;
        for(u64 n=lo;n<hi;n++){u32 r=n-q*Q;h[__builtin_popcountll(n)][sh+s3t[r]]++;}
        if(q){u32 r=lo-q*Q; for(u64 n=lo;n<hi;n++,r++){
          int d=__builtin_popcountll(n^(n>>1))-1+dh+d3t[r]+(top3[r]!=l3); a=d<a?d:a; }
          for(u64 n=lo+(9-lo%6)%6;n<hi;n+=6){r=n-q*Q;int d=__builtin_popcountll(n^(n>>1))-1+dh+d3t[r]+(top3[r]!=l3); b=d<b?d:b;} }
        else for(u64 n=lo;n<hi;n++){int d=__builtin_popcountll(n^(n>>1))-1+D3(n); a=d<a?d:a; if(n%6==3)b=d<b?d:b;}
      }
      #pragma omp for schedule(dynamic,64)
      for(u64 q=A/78125;q<=(B-1)/78125;q++){int sh=s5(q);u64 lo=q*78125<A?A:q*78125,hi=(q+1)*78125>B?B:(q+1)*78125;
        int g=99;for(u64 n=lo;n<hi;n++){int d=__builtin_popcountll(n)+s5t[n-q*78125];g=d<g?d:g;} f=g+sh<f?g+sh:f;}
      #pragma omp critical
      { for(int i=0;i<64;i++)for(int j=0;j<64;j++)H[i][j]+=h[i][j]; if(a<md)md=a; if(b<mdj)mdj=b; if(f<m25)m25=f; }
    }
    int m=99; for(int i=0;i<64;i++)for(int j=0;j<64;j++)if(H[i][j]&&i+j<m)m=i+j;
    double S=0,X=0,Y=0,XX=0,YY=0,XY=0; u64 at=0,near=0;
    double mi[64]={0},mj[64]={0};
    for(int i=0;i<64;i++)for(int j=0;j<64;j++){double w=H[i][j];S+=w;X+=w*i;Y+=w*j;XX+=w*i*i;YY+=w*j*j;XY+=w*i*j;mi[i]+=w;mj[j]+=w;if(i+j==m)at+=H[i][j];if(i+j<=m+4)near+=H[i][j];}
    double pr=0;for(int i=0;i<64;i++)for(int j=0;j<64;j++)if(i+j<=m+4)pr+=mi[i]*mj[j]/S;
    X/=S;Y/=S;double co=(XY/S-X*Y)/__builtin_sqrt((XX/S-X*X)*(YY/S-Y*Y));
    printf("k %d total %.0f min %d count %llu within4 %llu product %.1f corr %.4f minD %d minD_oddmult3 %d min_s2+s5 %d\n",k,S,m,(unsigned long long)at,(unsigned long long)near,pr,co,md,mdj,m25);
    fflush(stdout);
  }
}
