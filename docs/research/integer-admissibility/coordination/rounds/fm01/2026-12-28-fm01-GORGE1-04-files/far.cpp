#include <cassert>
#include <chrono>
#include <vector>
#include <fstream>
#include <iostream>
#include <algorithm>
#include <sys/resource.h>
using namespace std;
using U=uint64_t;
struct R {U id,n;};
using V=vector<R>;
constexpr size_t cap=80000000;
U mul(U p){return p^(p<<1)^(p<<2);}
int remaining=59;
U powers[30];
void add(V& v,U h,U p,U n){
    if(h>remaining||p>=(U(1)<<(remaining+h+1<63?remaining+h+1:63)))return;
    assert(h<=29&&p<(U(1)<<59));
    if(v.size()>=cap)throw 2;
    v.push_back({(p<<5)|h,n});
}
V step(const V& a,bool rev){
    V b;
    b.reserve(min(cap,a.size()*size_t(rev?4:2)));
    for(auto r:a){
        U h=r.id&31,p=r.id>>5;
        if(!rev){
            for(int i=0;i<2;i++){
                U e=i,f=e^(p&1);
                if(h==0&&f<e)swap(e,f);
                U j=h+f-e;
                U z=(f?mul(p):p)^f^(e?powers[j]:0);
                assert((z&1)==0);
                add(b,j,z>>1,r.n);
            }
        }else{
            // For each possible last bit pair, reconstruct the prior intercept.
            for(U e:{0,1})for(U f:{0,1}){
                if(h+e<f)continue;
                U j=h+e-f;
                if(j==0&&e>f)continue;
                U z=(p<<1)^f^(e?powers[h]:0);
                if(f){
                    U q=0;
                    while(z>3){
                        U bit=U(1)<<(61-__builtin_clzll(z));
                        z^=mul(bit);q^=bit;
                    }
                    if(z)continue;
                    z=q;
                }
                assert((z&1)==(e^f));
                add(b,j,z,(j==0&&e!=f?2:1)*r.n);
            }
        }
    }
    sort(b.begin(),b.end(),[](auto x,auto y){return x.id<y.id;});
    size_t k=0;
    for(auto x:b){
        if(k&&b[k-1].id==x.id)b[k-1].n+=x.n;
        else b[k++]=x;
    }
    b.resize(k);
    return b;
}
int main(){
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count();};
    powers[0]=1;
    for(int j=1;j<30;j++)powers[j]=mul(powers[j-1]);
    V a={{32,1}},b=a;
    ofstream out("far.csv");
    out<<"n,prefix_states,suffix_states,hits,denominator\n";
    for(int i=1;i<=20;i++){b=step(b,true);cerr<<"back "<<i<<" "<<b.size()<<endl;}
    for(int t=0;t<=39;t++){
        if(sec()>1550)return 2;
        remaining=59-t;
        if(t)a=step(a,false);
        if(t<20){U x=0;for(auto r:a)if(r.id==32)x=r.n;out<<t<<","<<a.size()<<",0,"<<x<<","<<(U(1)<<t)<<endl;}
        int n=t+20;
        U hits=0,ways=0;
        size_t j=0;
        for(auto r:a){
            ways+=r.n;
            while(j<b.size()&&b[j].id<r.id)j++;
            if(j<b.size()&&b[j].id==r.id)hits+=b[j].n*r.n;
        }
        assert((t>29||ways==(U(1)<<t))&&hits<=(U(1)<<n));
        if(n==16)assert(hits==3286);
        if(n==18)assert(hits==11746);
        out<<n<<','<<a.size()<<','<<b.size()<<','<<hits<<','<<(U(1)<<n)<<endl;
        struct rusage u;getrusage(RUSAGE_SELF,&u);
        cerr<<n<<" "<<a.size()<<" "<<hits<<" scaled ppm "<<U(__int128(hits)*n*1000000>>n)<<" t "<<sec()<<" RSS "<<u.ru_maxrss<<endl;
    }
}
