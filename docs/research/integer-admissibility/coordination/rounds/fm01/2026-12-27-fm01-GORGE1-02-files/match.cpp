#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using I=long long;
using W=__int128;
using U=uint64_t;
struct Z{I a=0,b=0;};
Z operator+(Z x,Z y){return {x.a+y.a,x.b+y.b};}
Z neg(Z x){return {-x.a,-x.b};}
Z operator*(Z x,Z y){return {x.a*y.a-2*x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};}
I norm(Z z){return z.a*z.a+z.a*z.b+2*z.b*z.b;}
bool ring;
I idx(Z z){return ring?norm(z):abs(z.a);}
Z B,M,A,Q,F,G;
U mod(I x,I n){I r=x%n;return r<0?r+n:r;}
U key(Z x,Z h){
    I n=idx(h);
    if(!ring)return mod(x.a,n);
    Z z=x*Z{h.a+h.b,-h.b};
    assert(n<(1LL<<31));
    return (mod(z.a,n)<<32)|mod(z.b,n);
}
U keyp(Z a,Z b,Z h){
    if(ring)return key(a*b,h);
    return mod((a.a%idx(h))*(b.a%idx(h)),idx(h));
}
I C(int n,int r){
    I x=1;for(int i=1;i<=r;i++)x=x*(n-i+1)/i;return x;
}
struct Half{Z c;U w;};
vector<Half> listw(int m,int v){
    vector<Half> a;a.reserve(C(m,v));
    auto rec=[&](auto&&f,int j,int u,Z c,Z p,U w)->void{
        if(j==0){a.push_back({c,w});return;}
        if(j>u)f(f,j-1,u,c,p*B,w*2);
        if(u>0)f(f,j-1,u-1,M*c+p,p*B,w*2+1);
    };
    rec(rec,m,v,Z{},Z{1,0},0);assert(I(a.size())==C(m,v));return a;
}
I countside(const vector<Half>& l,const vector<Half>& r,Z q,Z h){
    vector<U> a,b;a.reserve(l.size());b.reserve(r.size());
    for(auto &x:l)a.push_back(keyp(q,x.c,h));
    for(auto &x:r)b.push_back(keyp(neg(A),x.c,h));
    sort(a.begin(),a.end());sort(b.begin(),b.end());
    I t=0;
    for(size_t i=0,j=0;i<a.size()&&j<b.size();){
        if(a[i]<b[j])i++;
        else if(a[i]>b[j])j++;
        else{
            size_t s=i++,e=j++;
            while(i<a.size()&&a[i]==a[s])i++;
            while(j<b.size()&&b[j]==b[e])j++;
            t+=I(i-s)*I(j-e);
        }
    }
    return t;
}
struct Key{U f,g,w;bool operator<(Key k)const{
    return f!=k.f?f<k.f:g<k.g;
}};
ofstream hits("match_hits.csv"),rows("match.csv");
void run(string s,int m,int v){
    ring=s!="I";
    B=ring?Z{0,1}:Z{2,0};M=ring?(s=="T+"?Z{-1,-1}:Z{1,1}):Z{3,0};
    A=Q={1,0};
    for(int i=0;i<m;i++)A=A*B;
    for(int i=0;i<v;i++)Q=Q*M;
    F=A+neg(Q);G=A+Q;
    I l=0,r=0,rl=0,rr=0,rep=0,all=0,joint=0,matched=0,deletions=0,cuts=0;
    U mask=(1ULL<<m)-1,big=(1ULL<<(2*m))-1;
    for(int w=max(0,2*v-m);w<=v;w++){
        auto first=listw(m,w);
        vector<Half> second;
        if(w!=v)second=listw(m,2*v-w);
        const auto &last=w==v?first:second;
        int scale=w==v?1:2;
        all+=scale*I(first.size())*I(last.size());
        Z q{1,0};for(int i=0;i<2*v-w;i++)q=q*M;
        l+=scale*countside(first,last,q,F);r+=scale*countside(first,last,q,G);
        cerr<<s<<" "<<m<<","<<v<<" w="<<w<<endl;
        if(w!=v)continue;
        vector<Key> x,y;x.reserve(first.size());y.reserve(first.size());
        for(auto z:first){
            rep++;rr++;rl+=key(z.c,F)==0;
            U j=key(z.c,G);
            x.push_back({key(z.c,F),j,z.w});y.push_back({key(neg(z.c),F),j,z.w});
        }
        sort(x.begin(),x.end());sort(y.begin(),y.end());
        size_t k=0;
        for(auto a:x){
            while(k<y.size()&&y[k]<a)k++;
            for(size_t i=k;i<y.size()&&!(a<y[i]);i++){
                matched++;
                U u=(a.w<<m)|y[i].w,p=u;
                bool least=true;int h=0,per=0;
                do{
                    p=((p<<1)&big)|(p>>(2*m-1));per++;
                    if(__builtin_popcountll(p&mask)==v){h++;if(p<u)least=false;}
                }while(p!=u);
                if(per<2*m){deletions++;continue;}
                if(!least)continue;
                joint++;cuts+=h;
                hits<<s<<','<<m<<','<<v<<','<<h<<',';
                for(int i=2*m-1;i>=0;i--)hits<<((u>>i)&1);
                hits<<'\n';
            }
        }
    }
    // The only possible odd prime in each test gcd is 3 or 13.
    int d=gcd(m,v);while(d%2==0)d/=2;
    assert(d==1||d==3||d==13);
    if(d>1){
        int h=2*m/d;
        for(auto z:listw(h,2*v/d)){
            U w=0;for(int i=0;i<d;i++)w=(w<<h)|z.w;
            if((w>>m)==(w&mask))continue;
            rep++;
            Z c{},p{1,0};
            for(int i=2*m-1;i>=0;i--){if((w>>i)&1)c=M*c+p;p=p*B;}
            rl+=key(c,F)==0;rr+=key(c,G)==0;
        }
    }
    assert(all==C(2*m,2*v)&&matched==deletions+cuts);
    assert((l-rl)%(2*m)==0&&(r-rr)%(2*m)==0&&(all-rep)%(2*m)==0);
    rows<<s<<','<<m<<','<<v<<','<<idx(F)<<','<<idx(G)<<','<<all<<','<<rep<<','<<l<<','<<r<<','<<rl<<','<<rr<<','<<(all-rep)/(2*m)<<','<<(l-rl)/(2*m)<<','<<(r-rr)/(2*m)<<','<<joint<<','<<matched<<','<<deletions<<','<<cuts<<endl;
    hits.flush();
}
int main(){
    rows<<"map,m,v,NF,NG,rooted,repeat,Lraw,Rraw,Lrepeat,Rrepeat,P,L,R,both,cuts_both_raw,cuts_both_repeat,cuts_both_primitive\n";
    hits<<"map,m,v,cuts,word\n";
    for(string s:{"T+","T-"})run(s,12,6);
    run("I",11,7);
    for(string s:{"T+","T-"})run(s,26,13);
    run("I",26,16);
}
