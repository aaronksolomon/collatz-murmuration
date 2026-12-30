// FM01 GORGE1/05. Lower sums for each absorbing event. All ratios rounded out.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <iostream>
#include <vector>
#include <sys/resource.h>
using namespace std;
using U=uint64_t;
using W=unsigned __int128;
constexpr U D=U(1)<<60, B=1000000000;
constexpr int G=10,Z=32768,L=2*Z+1,S=(2*G+1)*L;
int p[14]={1};
int id(int h,int z){return abs(h)>G||abs(z)>Z?S:(h+G)*L+z+Z;}
struct P{U v,f,e;};
struct Arc{int a[2];};
P half(P a,P b){return {(a.v+b.v)/2,(a.f+b.f)/2,(a.e+b.e)/2};}
int k(int g,int e,int f){return g==0?max(e,f):g>0?f:e;}
int extra(int h,int e,int f){return p[max(-h,0)]*f-p[max(h,0)]*e;}
bool port(int h,int z,int H,int A){
    if(h!=0&&z%3==0)return false;
    for(int e:{0,1})for(int f:{0,1}){
        int g=h-f+e,t=2*z-extra(h,e,f),m=p[k(g,e,f)];
        if(t%m)continue;
        int b=t/m;
        if(g!=0&&b%3==0)continue;
        if(abs(g)>H||abs(b)>A)return true;
    }
    return false;
}
U lower(U a,U b){return b?U(W(B)*a/b):0;}
U bound(P t,U x,bool up){
    U low=U((W(t.v)*B+W(t.e)*x)/D);
    U high=B-U((W(t.f)*B+W(t.e)*(B-x))/D);
    return up?high:low;
}
void check(P a){assert(a.v<=D&&a.f<=D&&a.e<=D&&a.v+a.f+a.e<=D);}
int main(){
    auto start=chrono::steady_clock::now();
    for(int j=1;j<=12;++j)p[j]=3*p[j-1];
    vector<P> a(S+1),b(S+1);
    vector<Arc> trans(S);
    for(int g=-G;g<=G;++g)for(int z=-Z;z<=Z;++z)for(int e:{0,1}){
        int f=(e+z+2*Z)%2,h=g+f-e,u=p[k(g,e,f)]*z+extra(h,e,f);
        assert(u%2==0);
        trans[id(g,z)].a[e]=id(h,u/2);
    }
    const int F=id(0,0),N=id(0,-1),P1=id(0,1);
    auto fix=[&](vector<P>& x){x[S]={0,0,D};x[F]={0,D,0};x[N]={D,0,0};};
    fix(a);
    cout<<"depth,H,Z,ports,bin_lo,bin_hi,r_lo,r_hi,R_lo,R_hi,EN_lo,EN_hi\n";
    for(int n=1;n<=1200;++n){
        for(int i=0;i<S;++i)b[i]=half(a[trans[i].a[0]],a[trans[i].a[1]]);
        P r=b[P1],R=b[N];
        check(r);check(R);
        fix(b);swap(a,b);
        if(n==26){
            auto agree=[&](U t,U e,U reference){
                assert(W(t)*1000000<=W(reference+1)*D);
                assert(W(t+e+100)*1000000>=W(reference-1)*D);
            };
            agree(r.v,r.e,135929);agree(r.f,r.e,374944);
            agree(R.v,R.e,350438);agree(R.f,R.e,282080);
        }
        auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-start).count();
        if(ms>420000)return 2;
        if(n%100==0){
            struct rusage ru;getrusage(RUSAGE_SELF,&ru);
            cerr<<n<<" ms "<<ms<<" rss "<<ru.ru_maxrss<<endl;
        }
        if(n!=100&&n!=400&&n!=1200)continue;
        for(auto t:a)check(t);
        U bestlow=0,besthigh=B;
        auto report=[&](int H,int A,int count,U l,U u){
            U v=bound(r,l,false),w=bound(r,u,true),x=bound(R,l,false),y=bound(R,u,true);
            assert(l<=u&&v<=w&&x<=y&&y<B);
            cout<<n<<','<<H<<','<<A<<','<<count<<','<<l<<','<<u<<','<<v<<','<<w<<','<<x<<','<<y<<','<<lower(v,B-x)<<','<<(U((W(B)*w+B-y-1)/(B-y)))<<'\n';
        };
        cerr<<"raw "<<n<<" r "<<r.v<<' '<<r.f<<' '<<r.e<<" R "<<R.v<<' '<<R.f<<' '<<R.e<<endl;
        report(0,0,0,0,B);
        for(int H=1;H<G;++H)for(int A=16;A<Z;A*=2){
            U lo=B,hi=0;
            int count=0;
            for(int h=-H;h<=H;++h)for(int z=-A;z<=A;++z)if(port(h,z,H,A)){
                ++count;
                P t=a[id(h,z)];
                lo=min(lo,lower(t.v,D-t.e));
                hi=max(hi,B-lower(t.f,D-t.e));
            }
            assert(count>0);
            report(H,A,count,lo,hi);
            bestlow=max(bestlow,lo);besthigh=min(besthigh,hi);
        }
        report(-1,-1,0,bestlow,besthigh);
        cout.flush();
    }
}
