#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <sys/resource.h>
using namespace std;
using U=uint64_t;
using I=int64_t;
using W=__int128;
struct Z{int a,b;};

Z bpow[32];
vector<Z> words;
void gen(int j,int n,int u,int s,Z z){
    if(n==0){words.push_back(z);return;}
    if(u<n)gen(j+1,n-1,u,s,z);
    if(u>0)gen(j+1,n-1,u-1,s,{s*(2*z.b-z.a)+bpow[j].a,bpow[j].b-s*(z.a+2*z.b)});
}
string dec(W x){
    string t;
    do{t+=char('0'+int(x%10));x/=10;}while(x);reverse(t.begin(),t.end());return t;
}
// Sort in memory with a fixed number of bits per pass, reusing two flat buffers.
U* radix(U* p,U* q,int k,U top){
    constexpr int b=11,d=1<<b;
    for(int t=0;top>>t;t+=b){
        unsigned c[d]={},sum=0;
        for(int i=0;i<k;i++)c[(p[i]>>t)&(d-1)]++;
        for(int j=0;j<d;j++){auto n=c[j];c[j]=sum;sum+=n;}
        for(int i=0;i<k;i++){U a=p[i];q[c[(a>>t)&(d-1)]++]=a;}
        swap(p,q);
    }
    return p;
}
int rem(int a,int h){int x=a%h;return x<0?x+h:x;}
auto started=chrono::steady_clock::now();
long sec(){return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-started).count();}
vector<U> iw;
void ints(int j,int n,int u,U z){
    if(n==0){iw.push_back(z);return;}
    if(u<n)ints(j+1,n-1,u,z);
    if(u>0)ints(j+1,n-1,u-1,3*z+(U(1)<<j));
}
int main(int argc,char**argv){
    string base=argv[1],line;
    ifstream in(base+"_grid.csv");assert(in);
    ofstream out(base+"_pairs.csv");
    out<<"m,v,sign,K,index,minus,plus,zero_bucket,tag\n";
    getline(in,line);bpow[0]={1,0};
    for(int j=1;j<=30;j++){auto z=bpow[j-1];bpow[j]={-2*z.b,z.a+z.b};}
    vector<U> x,y;
    int prev=-1,tests=0;
    while(getline(in,line)){
        replace(line.begin(),line.end(),',',' ');istringstream is(line);
        int m,v,s,k;I aa,bb,A,B,h,t;string T,D,Q,tag;
        is>>m>>v>>s>>k>>aa>>bb>>T>>D>>Q>>A>>B>>h>>t>>tag;assert(is);
        int id=m*1000+v*10+s;
        assert((!h||h%2)&&k<230000000&&h<(I(1)<<45));
        if(id!=prev){
            vector<Z>().swap(words);vector<U>().swap(iw);vector<U>().swap(x);vector<U>().swap(y);
            W a=0,b=0,total=0;
            if(s){
                words.reserve(k);gen(0,m,v,s,{0,0});assert(int(words.size())==k);
                for(Z z:words){W f=z.a,g=z.b;a+=f;b+=g;total+=f*f+f*g+2*g*g;}
            }else{
                iw.reserve(k);ints(0,m,v,0);assert(int(iw.size())==k);
                for(U z:iw){a+=z;total+=W(z)*z;}
            }
            assert(a==aa&&b==bb&&dec(total)==T);
            x.resize(k);y.resize(k);prev=id;
            cerr<<m<<" "<<v<<" "<<s<<" K "<<k<<" after "<<sec()<<"s"<<endl;
        }
        if(sec()>1660)return 2;
        for(int i=0;i<k;i++){
            U r,w;
            if(!h){
                I a=words[i].a,b=words[i].b;
                assert(abs(a)<(1<<28)&&abs(b)<(1<<28));
                I z=a*(I(1)<<30)+b;
                assert(z!=0);
                x[i]=2*U(abs(z))+(z<0);continue;
            }
            if(s){
                I z=(words[i].a+words[i].b*t)%h;
                r=z<0?z+h:z;
            }else r=iw[i]%h;
            w=r?h-r:0;
            x[i]=2*min(r,w)+(r>w);
        }
        U *p=radix(x.data(),y.data(),k,h?2*U(h):(U(1)<<60));
        I minus=0,plus=0,zero=0;
        for(int i=0;i<k;){
            U c=p[i]>>1;
            int j=i+1;
            while(j<k&&p[j]==p[i])j++;
            int l=j;
            while(l<k&&(p[l]>>1)==c)l++;
            I a=j-i,b=l-j;
            minus+=a*(a-1)+b*(b-1);
            if(!c){assert(b==0);zero=a;plus+=a*(a-1);}
            else plus+=2*a*b;
            i=l;
        }
        assert(minus%2==0&&plus%2==0&&minus>=0&&plus>=0);
        if(m==14&&tag=="u-1"){
            I d=0,e=0;
            auto divisible=[&](I a,I b){
                return (a*(A+B)+2*b*B)%h==0&&(b*A-a*B)%h==0;
            };
            for(int i=0;i<k;i++)for(int j=0;j<i;j++){
                auto a=words[i],b=words[j];
                if(divisible(a.a-b.a,a.b-b.b))d+=2;
                if(divisible(a.a+b.a,a.b+b.b))e+=2;
            }
            assert(d==minus&&e==plus);tests++;
        }
        if(!s&&v==14&&tag=="g0"){
            vector<int> counts(h);I d=0,e=0;
            for(U z:iw){I r=z%h;d+=2*counts[r];e+=2*counts[r?h-r:0];counts[r]++;}
            assert(d==minus&&e==plus);tests++;
        }
        out<<m<<','<<v<<','<<s<<','<<k<<','<<h<<','<<minus<<','<<plus<<','<<zero<<','<<tag<<endl;
    }
    struct rusage u;getrusage(RUSAGE_SELF,&u);
    cerr<<base<<" checks "<<tests<<" peak RSS "<<u.ru_maxrss<<" elapsed "<<sec()<<"s"<<endl;
}
