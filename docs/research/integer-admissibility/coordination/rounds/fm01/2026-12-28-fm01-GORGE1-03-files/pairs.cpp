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
struct Row{int m,v,s,k,h;I x,y;string t,d,p,q,tag;};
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
int main(int argc,char**argv){
    string base=argv[1],line;
    ifstream in(base+"_grid.csv");assert(in);
    ofstream out(base+"_pairs.csv");
    out<<"m,v,sign,K,h,minus,plus,zero_bucket,tags\n";
    getline(in,line);bpow[0]={1,0};
    for(int j=1;j<=30;j++){auto z=bpow[j-1];bpow[j]={-2*z.b,z.a+z.b};}
    vector<U> x,y;
    int prev=-1,tests=0;
    while(getline(in,line)){
        replace(line.begin(),line.end(),',',' ');istringstream is(line);
        Row r;is>>r.m>>r.v>>r.s>>r.k>>r.h>>r.x>>r.y>>r.t>>r.d>>r.p>>r.q>>r.tag;assert(is);
        int m=r.m,k=r.k,h=r.h,id=m*1000+r.v*10+r.s;
        assert(h>1&&h%2&&k<160000000);
        if(id!=prev){
            vector<Z>().swap(words);vector<U>().swap(x);vector<U>().swap(y);
            words.reserve(k);gen(0,m,r.v,r.s,{0,0});assert(int(words.size())==k);
            W a=0,b=0,t=0;
            for(Z z:words){W f=z.a,g=z.b;a+=f;b+=g;t+=f*f+f*g+2*g*g;}
            assert(a==r.x&&b==r.y&&dec(t)==r.t);
            x.resize(k);y.resize(k);prev=id;
            cerr<<m<<" "<<r.v<<" "<<r.s<<" K "<<k<<" after "<<sec()<<"s"<<endl;
        }
        if(sec()>1660)return 2;
        for(int i=0;i<k;i++){
            Z z=words[i];int a=rem(z.a,h),b=rem(z.b,h);
            U v=U(a)*h+b,w=U(a?h-a:0)*h+(b?h-b:0);
            x[i]=2*min(v,w)+(v>w);
        }
        U *p=radix(x.data(),y.data(),k,2*U(h)*h);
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
        if(m==14&&(r.tag.find("d0")!=string::npos||r.tag.find("b-8")!=string::npos)){
            I D=0,S=0;
            for(int i=0;i<k;i++)for(int j=0;j<i;j++){
                auto a=words[i],b=words[j];
                if((a.a-b.a)%h==0&&(a.b-b.b)%h==0)D+=2;
                if((a.a+b.a)%h==0&&(a.b+b.b)%h==0)S+=2;
            }
            assert(D==minus&&S==plus);tests++;
        }
        out<<m<<','<<r.v<<','<<r.s<<','<<k<<','<<h<<','<<minus<<','<<plus<<','<<zero<<','<<r.tag<<endl;
    }
    struct rusage u;getrusage(RUSAGE_SELF,&u);
    cerr<<base<<" checks "<<tests<<" peak RSS "<<u.ru_maxrss<<" elapsed "<<sec()<<"s"<<endl;
}
