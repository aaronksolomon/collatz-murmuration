#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <sys/resource.h>
using namespace std;
using I=int64_t;
using U=uint64_t;
struct Z {int x,y;};
Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
Z operator*(Z a,Z b){return {a.x*b.x-2*a.y*b.y,a.x*b.y+a.y*b.x+a.y*b.y};}
Z operator*(int s,Z a){return {s*a.x,s*a.y};}
bool operator==(Z a,Z b){return a.x==b.x&&a.y==b.y;}
I norm(Z a){return I(a.x)*a.x+I(a.x)*a.y+2*I(a.y)*a.y;}
Z B[32],M;
vector<Z> c;
void gen(int i,int left,int u,Z z){
    if(!left){c.push_back(z);return;}
    if(left>u)gen(i+1,left-1,u,z);
    if(u)gen(i+1,left-1,u-1,M*z+B[i]);
}
int main(int argc,char**argv){
    const auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count();};
    ofstream out(string(argv[3])+".csv");assert(out);
    out<<"m,s,sigma,x,y,Nq,K,NF,NG,all,diagonal,zero,back,keep\n";
    B[0]={1,0};for(int i=1;i<=30;i++)B[i]=B[i-1]*Z{0,1};
    for(int m=stoi(argv[1]);m<=stoi(argv[2]);m+=2)for(int s:{1,-1}){
        assert(m>=2&&m<=30&&!(m%2));
        int v=m/2;
        U t=0,mask=(U(1)<<m)-1;
        for(int i=1;i<m;i++)if((t*t-t+2)&(U(1)<<i))t+=U(1)<<i;
        assert(((t*t-t+2)&mask)==0&&t%2==0);
        auto res=[&](Z z){return (U(z.x)+t*U(z.y))&mask;};
        M={-s,-s};Z A=B[m],Q={1,0};
        I k=1;for(int i=1;i<=v;i++){k=k*(m-i+1)/i;Q=Q*M;}
        assert(res(A)==0&&(res(Q)&1));
        vector<Z>().swap(c);c.reserve(k);gen(0,m,v,{0,0});assert(c.size()==k);
        vector<int> pos(mask+1,-1);
        for(int i=0;i<k;i++){int& p=pos[res(c[i])];assert(p==-1);p=i;}
        for(int sig:{1,-1})for(int x=-5;x<=5;x++)for(int y=-3;y<=3;y++){
            if(sec()>1690)return 2;
            Z a={x,y};
            if(norm(a)>16||!norm(a)||(x+y)%2)continue;
            Z z=-1*(Q*a),r=z-A*a,f=z+A*a;
            I all=0,diag=0,zero=0,back=0,keep=0;
            for(int i=0;i<k;i++){
                Z w=sig*c[i];
                int j=pos[res(w+z)];
                if(j<0)continue;
                all++;
                if(i==j){diag++;continue;}
                Z d=c[j]-w;
                zero+=d==z;back+=d==r;keep+=d==f;
            }
            assert(all>=diag+zero+back+keep&&all<=k);
            if(m==10){
                I aa=0,dd=0,zz=0,bb=0,ff=0;
                for(int i=0;i<k;i++)for(int j=0;j<k;j++){
                    Z d=c[j]-sig*c[i],u=(d-z)*Z{A.x+A.y,-A.y};
                    if(u.x%norm(A)||u.y%norm(A))continue;
                    aa++;if(i==j){dd++;continue;}
                    zz+=d==z;bb+=d==r;ff+=d==f;
                }
                assert(aa==all&&dd==diag&&zz==zero&&bb==back&&ff==keep);
            }
            out<<m<<','<<s<<','<<sig<<','<<x<<','<<y<<','<<norm(a)<<','<<k<<','<<norm(A-Q)<<','<<norm(A+Q)<<','<<all<<','<<diag<<','<<zero<<','<<back<<','<<keep<<'\n';
        }
        out.flush();struct rusage u;getrusage(RUSAGE_SELF,&u);
        cerr<<m<<' '<<s<<" K "<<k<<" RSS "<<u.ru_maxrss<<" t "<<sec()<<endl;
    }
}
