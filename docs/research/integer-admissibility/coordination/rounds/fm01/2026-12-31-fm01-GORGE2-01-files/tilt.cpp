#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using I=std::int64_t;
using Wide=__int128;
constexpr int H=7,Z=2048,W=2*Z+1,N=W*(H+1),L=192;
constexpr I D=I(1)<<46;
struct Mass {I u,s;};
int id(int g,int z){return g*W+z+Z;}
struct Edge {int to,orientation,kind;};
Edge nxt[N][2];
int main(){
    int p[H+2]={1};
    for(int i=1;i<=H+1;++i) p[i]=3*p[i-1];
    for(int g=0;g<=H;++g) for(int z=g?-Z:0;z<=Z;++z) for(int e=0;e<=1;++e){
        int f=(e+z+2*Z)%2,h=g+f-e,c=e+std::max(h,0)-g;
        int a=p[c]*z+p[std::max(-h,0)]*f-p[std::max(h,0)]*e;
        assert(a%2==0);
        int w=a/2,r=1;
        if(h<0 || (!h && w<0)){h=-h;w=-w;r=-1;}
        int dest=h>H || std::abs(w)>Z ? -1 : id(h,w);
        nxt[id(g,z)][e]={dest,r,e==f ? e : (h>g ? 2 : 3)};
    }
    std::cout<<"side,j,Q,score,error,S,pass"<<std::endl;
    for(int side:{-1,1}) for(int j=53;j>=18;--j){
        I den=2000;
        I weight[]={side==1?999-j:1000+j,side==1?1000+j:999-j,999-j,1000+j};
        std::vector<Mass> x(N),y(N);
        x[id(0,1)]={D,D};
        I q=0,s=0,error=0;
        for(int n=1;n<=L;++n){
            std::fill(y.begin(),y.end(),Mass{0,0});
            for(int i=Z;i<N;++i){
                auto [u,v]=x[i];
                assert(u>=std::abs(v));
                if(!u) continue;
                I loss=std::abs(v);
                if(i<W && (i-Z)%2){
                    q+=u*j/1000;
                    loss-=std::abs(v)*j/1000;
                }
                for(auto [k,r,kind]:nxt[i]){
                    if(k<0) continue;
                    I a=u*weight[kind]/den,b=r*(v*weight[kind]/den);
                    loss-=std::abs(b);
                    if(k==id(0,0)) q+=a;
                    else if(k==id(0,1)) s+=b;
                    else {y[k].u+=a; y[k].s+=b;}
                }
                assert(loss>=0);
                error+=loss;
            }
            x.swap(y);
        }
        for(auto m:x) error+=std::abs(m.s);
        I low=s-error;
        assert(q>0 && q<=D && std::abs(s)+error<=D && low<D);
        bool pass=Wide(D)*(D-low-q)<2*Wide(q)*(D-low);
        std::cout<<side<<','<<j<<','<<q<<','<<s<<','<<error<<','<<low<<','<<pass<<std::endl;
    }
}
