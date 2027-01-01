#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using U = std::uint64_t;
using Row = std::vector<std::pair<U,U>>;
using Rows = std::vector<Row>;
constexpr U radix = 1u << 16;
constexpr U limit = 24000000;
U power[23];
U choose(int n, int j) {
    U t=1;
    for(int k=1;k<=j;++k) t=t*(n+1-k)/k;
    return t;
}
// Visit all subsets of a half, with the first bit in the low position.
void collect(Rows& a,int i,int n,int j,U c,int v,int cut,U G,bool left) {
    if(i<n) {
        collect(a,i+1,n,j,c,v,cut,G,left);
        collect(a,i+1,n,j+1,3*c+(U(1)<<i),v,cut,G,left);
    } else if(j<=v) {
        U z=left ? power[v-j]*c : (c<<cut);
        a[j].push_back({z%G,z/G});
    }
}
void census(int m,int v,int perturb) {
    const int b=m/2;
    const U G=(U(1)<<m)+power[v]+perturb;
    const U K=choose(m,v);
    assert(G<(U(1)<<46));
    assert((power[v]-(U(1)<<v))*(U(1)<<(m-v)) < G*radix);
    Rows a(b+1),d(m-b+1);
    collect(a,0,b,0,0,v,b,G,true);
    collect(d,0,m-b,0,0,v,b,G,false);
    for(auto& row:d) std::sort(row.begin(),row.end());
    std::vector<U> values;
    values.reserve(limit);
    std::vector<U> hist(radix);
    const U bands=(K+5999999)/6000000;
    U words=0;
    for(U h=0;h<bands;++h) {
        values.clear();
        U lo=h*G/bands, hi=(h+1)*G/bands;
        for(int j=0;j<=b;++j) {
            if(v-j<0 || v-j>m-b) continue;
            const auto& row=d[v-j];
            for(auto [r,q]:a[j]) for(U carry:{0,1}) {
                U l=lo+carry*G, u=hi+carry*G;
                if(r>=u || l>=r+G) continue;
                auto it=std::lower_bound(row.begin(),row.end(),
                                         std::make_pair(l<r ? U(0) : l-r,U(0)));
                for(;it!=row.end() && it->first+r<u;++it) {
                    U s=it->first+r-carry*G, t=q+it->second+carry;
                    assert(lo<=s && s<hi && t<radix && values.size()<limit);
                    values.push_back(s*radix+t);
                }
            }
        }
        words+=values.size();
        std::sort(values.begin(),values.end());
        for(U i=0;i<values.size();++i) {
            for(U j=i+1;j<values.size() && values[i]/radix==values[j]/radix;++j) {
                assert(values[j]>values[i]);
                hist[values[j]-values[i]]+=2;
            }
        }
        if((h+1)%8==0 || h+1==bands)
            std::cout<<"band,"<<v<<','<<m<<','<<perturb<<','<<h+1<<','<<bands<<','<<words<<std::endl;
    }
    assert(words==K);
    U all=0,small=0,below=0,even=0,maxq=0,tailEven=0;
    for(U k=1;k<radix;++k) if(hist[k]) {
        all+=hist[k];
        if(k<=U(m)) small+=hist[k];
        if(k<16) below+=hist[k];
        if(k%2==0) {
            even+=hist[k];
            if(k>U(m)) tailEven+=hist[k];
        }
        maxq=k;
    }
    if(!perturb && v==14) {
        assert(all==(m==22 ? 12140 : 41148));
        assert(below==(m==22 ? 11774 : 39116));
    }
    std::cout<<"row,"<<v<<','<<m<<','<<perturb<<','<<G<<','<<K<<','<<all<<','<<small<<','
             <<below<<','<<even<<','<<tailEven<<','<<maxq<<std::endl;
}
int main() {
    power[0]=1;
    for(int j=1;j<=22;++j) power[j]=3*power[j-1];
    std::cout<<"row,v,m,offset,modulus,K,all,through_m,below16,even,even_above_m,max_abs"<<std::endl;
    for(int m:{22,23}) census(m,14,0);
    int lengths[]={22,24,25,27,29,30,32,33};
    for(int v=14;v<=21;++v)
        for(int shift:{0,2}) if(v!=14 || shift!=0) census(lengths[v-14],v,shift);
}
