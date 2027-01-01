#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using U=std::uint64_t;
const int H=8, Z=2048, W=2*Z+1, L=60, S=(2*H+1)*W;
int id(int g,int z) {return (g+H)*W+z+Z;}
struct Events {U f=0,a=0,b=0,o=0;};
int main() {
    int p[H+2]={1};
    for(int i=1;i<=H+1;++i) p[i]=3*p[i-1];
    std::vector<U> x(S*(L+1)),y(x.size());
    x[id(0,1)]=1;
    std::cout<<"0 0 0 0 0 1"<<std::endl;
    U gone=0;
    for(int n=1;n<=L;++n) {
        std::fill(y.begin(),y.end(),0);
        Events ev[L+1];
        gone*=2;
        for(int k=0;k<n;++k) for(int g=-H;g<=H;++g) for(int z=-Z;z<=Z;++z) {
            U mass=x[k*S+id(g,z)];
            if(!mass) continue;
            for(int e=0;e<=1;++e) {
                int f=(z+2*Z+e)%2, h=g+f-e;
                int c=e+std::max(h,0)-std::max(g,0);
                assert(c>=0 && c<=1);
                int t=p[c]*z+p[std::max(-h,0)]*f-p[std::max(h,0)]*e;
                assert(t%2==0);
                int w=t/2;
                Events& row=ev[k+e];
                if(!h && std::abs(w)<=1) {
                    if(!w) row.f+=mass;
                    if(w==1) row.a+=mass;
                    if(w==-1) row.b+=mass;
                    gone+=mass;
                } else if(std::abs(h)>H || std::abs(w)>Z) gone+=mass;
                else {
                    if(!h && w%2) row.o+=mass;
                    y[(k+e)*S+id(h,w)]+=mass;
                }
            }
        }
        x.swap(y);
        U check=gone;
        for(auto u:x) check+=u;
        assert(check==(U(1)<<n));
        for(int k=0;k<=n;++k) {
            auto r=ev[k];
            std::cout<<n<<' '<<k<<' '<<r.f<<' '<<r.a<<' '<<r.b<<' '<<r.o<<'\n';
        }
        std::cout.flush();
    }
}
