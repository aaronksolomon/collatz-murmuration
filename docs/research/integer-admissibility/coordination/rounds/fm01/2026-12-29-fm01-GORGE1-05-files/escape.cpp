// GORGE1/05 G. Direct first sign or fusion. No reachability exclusions.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <iostream>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
constexpr int H=13,A=131072,S=(2*H+1)*(2*A+1);
constexpr I D=1ULL<<31;
struct Row{uint32_t neg,pos,fuse,exit;};
struct Transition{int next[2];};
int id(int h,int z){
    if(abs(h)>H||abs(z)>A)return S;
    return (H+h)*(2*A+1)+z+A;
}
Row mean(Row x,Row y){
    auto avg=[](I a,I b){return uint32_t((a+b)/2);};
    return {avg(x.neg,y.neg),avg(x.pos,y.pos),avg(x.fuse,y.fuse),avg(x.exit,y.exit)};
}
int main(){
    auto t=chrono::steady_clock::now();
    int p[16]={1};
    for(int j=1;j<=14;++j)p[j]=3*p[j-1];
    vector<Row> a(S+1),b(S+1);
    vector<Transition> edge(S);
    for(int g=-H;g<=H;++g)for(int z=-A;z<=A;++z)for(int e:{0,1}){
        int f=(e+z+2*A)%2,h=g+f-e;
        int c=max(e,g+f)-max(0,g);
        int r=p[c]*z+p[max(-h,0)]*f-p[max(h,0)]*e;
        assert(!(r%2));
        edge[id(g,z)].next[e]=id(h,r/2);
    }
    auto fix=[&](vector<Row>& x){
        x[S]={0,0,0,D};x[id(0,-1)]={D,0,0,0};
        x[id(0,1)]={0,D,0,0};x[id(0,0)]={0,0,D,0};
    };
    fix(a);
    Row first{};
    for(int n=1;n<=1600;n++){
        for(int i=0;i<S;++i)b[i]=mean(a[edge[i].next[0]],a[edge[i].next[1]]);
        first=b[id(0,1)];fix(b);swap(a,b);
        auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-t).count();
        if(ms>200000)return 2;
        if(n%200==0){
            struct rusage u;getrusage(RUSAGE_SELF,&u);
            cerr<<n<<" ms "<<ms<<" rss "<<u.ru_maxrss<<endl;
        }
    }
    auto check=[](Row x){assert(I(x.neg)+x.pos+x.fuse+x.exit<=D);};
    for(auto x:a)check(x);
    check(first);
    cout<<"D "<<D<<" neg pos fusion exit "<<first.neg<<' '<<first.pos<<' '<<first.fuse<<' '<<first.exit<<'\n';
    for(int event=0;event<2;++event){
        auto win=[&](Row r)->I{return event?r.fuse:r.neg;};
        auto lose=[&](Row r)->I{return I(r.neg)+r.pos+r.fuse-win(r);};
        I low=D,high=D;
        for(int g=-10;g<=10;++g)for(int z=-32768;z<=32768;++z){
            if(abs(g)<10&&2*abs(z)+p[abs(g)]<=32768)continue;
            auto x=a[id(g,z)];
            assert(x.exit<D);
            low=min(low,win(x)*D/(D-x.exit));
            high=min(high,lose(x)*D/(D-x.exit));
        }
        I l=win(first)+low*first.exit/D,u=D-lose(first)-high*first.exit/D;
        assert(l<=u && u<=D);
        cout<<(event?"q":"b")<<" bin "<<low<<' '<<D-high<<" bounds "<<l<<' '<<u<<'\n';
    }
}
