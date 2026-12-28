#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using I=long long;
struct Z{
    I a=0,b=0;
    bool operator<(Z t) const{return a!=t.a?a<t.a:b<t.b;}
};
Z operator+(Z x,Z y){return {x.a+y.a,x.b+y.b};}
Z operator-(Z x,Z y){return {x.a-y.a,x.b-y.b};}
Z operator*(Z x,Z y){return {x.a*y.a-2*x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};}
I norm(Z x){return x.a*x.a+x.a*x.b+2*x.b*x.b;}
Z bar(Z x){return {x.a+x.b,-x.b};}
I nearq(I a,I b){return (a+(a<0?-1:1)*(b/2))/b;}
Z ideal(Z x,Z y,bool ring){
    if(!ring)return {gcd(x.a,y.a),0};
    while(norm(y)){
        Z t=x*bar(y);I d=norm(y);
        Z q{nearq(t.a,d),nearq(t.b,d)};
        Z z=x-y*q;
        if(norm(z)>=d)z=z-y*Z{t.a>q.a*d?1:-1,0};
        assert(norm(z)<d);
        x=y;y=z;
    }
    return x.a<0||(!x.a&&x.b<0)?Z{}-x:x;
}
string fmt(Z z){return to_string(z.a)+":"+to_string(z.b);}
struct Cell{I p=0,roots=0,rep=0;string word="-";};
ofstream raw("gcd.csv"),cuts("cuts.csv");
void run(string name,int m,int v,Z B,Z M){
    bool ring=name!="I";
    Z A{1,0},Q{1,0};
    for(int i=0;i<m;i++)A=A*B;
    for(int i=0;i<v;i++)Q=Q*M;
    using U=uint64_t;
    U mask=(1ULL<<m)-1,mask2=(1ULL<<(2*m))-1;
    vector<pair<U,Z>> half;
    for(U i=0;i<=mask;i++)if(__builtin_popcountll(i)==v){
        Z c{},w{1,0};
        for(int j=m-1;j>=0;j--){
            if((i>>j)&1)c=M*c+w;
            w=w*B;
        }
        half.push_back({i,c});
    }
    map<pair<Z,Z>,Cell> hist;
    map<int,I> mult;
    I total=0;
    for(size_t i=0;i<half.size();i++)for(size_t j=i;j<half.size();j++){
        U w=(half[i].first<<m)|half[j].first,x=w;
        int h=0,period=0;
        bool least=true;
        do{
            period++;
            x=((x<<1)&mask2)|(x>>(2*m-1));
            if(__builtin_popcountll(x&mask)==v){
                if(x<w){least=false;break;}
                h++;
            }
        }while(x!=w);
        if(!least)continue;
        Z l=ideal(A-Q,half[i].second+half[j].second,ring);
        Z r=ideal(A+Q,half[i].second-half[j].second,ring);
        Cell &c=hist[{l,r}];
        total+=h;
        if(period<2*m)c.rep+=h;
        else{
            c.p++;c.roots+=h;mult[h]++;
            if(c.word=="-"){
                c.word="";
                for(int k=2*m-1;k>=0;k--)c.word+=char('0'+((w>>k)&1));
            }
        }
    }
    assert(total==I(half.size()*half.size()));
    for(auto &e:hist){
        Cell c=e.second;
        raw<<name<<','<<m<<','<<v<<','<<fmt(A-Q)<<','<<fmt(A+Q)<<','<<fmt(e.first.first)<<','<<fmt(e.first.second)<<','<<c.p<<','<<c.roots<<','<<c.rep<<','<<c.word<<'\n';
    }
    for(auto e:mult)cuts<<name<<','<<m<<','<<v<<','<<e.first<<','<<e.second<<'\n';
    raw.flush();cuts.flush();cerr<<name<<" "<<m<<","<<v<<" cells "<<hist.size()<<endl;
}
int main(){
    raw<<"map,m,v,F,G,L,R,neck,primitive_cuts,repeated_cuts,witness\n";
    cuts<<"map,m,v,cuts,neck\n";
    for(int m=2;m<=16;m++){
        I q=1;
        for(int v=1;v<m;v++){
            q*=3;
            if(q>(1LL<<(m-1))&&q<(1LL<<(m+1)))run("I",m,v,{2,0},{3,0});
        }
        if(m%2==0){
            run("T+",m,m/2,{0,1},{-1,-1});
            run("T-",m,m/2,{0,1},{1,1});
        }
    }
}
