#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using I=long long;
struct Z{I a,b;};
Z operator+(Z x,Z y){return {x.a+y.a,x.b+y.b};}
Z operator-(Z x,Z y){return {x.a-y.a,x.b-y.b};}
Z operator*(Z x,Z y){return {x.a*y.a-2*x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};}
I norm(Z x){return x.a*x.a+x.a*x.b+2*x.b*x.b;}
Z bar(Z x){return {x.a+x.b,-x.b};}
Z tau{0,1},mu{-1,-1},tp[31],mp[31];
I th[31]={1};
struct Row{I p=0,large=0,hits=0,valid=0;Z d;I index;};
Row r[4][31];
string names[]={"T+","T-","I+","I-"};
ofstream rows("rows.csv"),cycles("short.csv");
int a[33],n;
void record(int s,int u,Z x){
    auto &c=r[s][u];
    c.hits++;
    c.valid+=s<2?norm(x)>0:x.a>0;
    Z start=x;
    I lo=INT64_MAX,hi=0;
    string states,word;
    for(int i=1;i<=n;i++){
        I h=s<2?norm(x):abs(x.a);
        lo=min(lo,h);hi=max(hi,h);
        if(i>1)states+=" ";
        states+=to_string(x.a);
        if(s<2)states+=":"+to_string(x.b);
        int bit=x.a&1;
        assert(bit==a[i]);word+=char('0'+bit);
        if(s<2){
            if(bit)x=(s==0?mu:Z{1,1})*x+Z{1,0};
            assert(x.a%2==0);
            x={x.b+x.a/2,-x.a/2};
        }else x.a=bit?(3*x.a+(s==2?1:-1))/2:x.a/2;
        assert((i==n)==(x.a==start.a&&x.b==start.b));
    }
    cycles<<names[s]<<','<<n<<','<<u<<','<<word<<','<<lo<<','<<hi<<','<<states<<'\n';
}
void visit(int u,Z x,Z y,I z){
    for(int s=0;s<2;s++){
        auto &c=r[s][u];c.p++;
        Z b=s?y:x;
        c.large+=norm(b)>=c.index;
        Z t=b*bar(c.d);
        if(t.a%c.index==0&&t.b%c.index==0)record(s,u,{t.a/c.index,t.b/c.index});
    }
    for(int s=2;s<4;s++){
        auto &c=r[s][u];c.p++;c.large+=z>=c.index;
        if(z%c.index==0)record(s,u,{(s==2?z:-z)/c.d.a,0});
    }
}
void rec(int t,int p,int u,Z x,Z y,I z){
    if(t>n){if(p==n)visit(u,x,y,z);return;}
    int b=a[t-p];
    if(!b){
        a[t]=0;rec(t+1,p,u,x,y,z);
    }
    a[t]=1;rec(t+1,b?p:t,u+1,mu*x+tp[t-1],tp[t-1]-mu*y,3*z+(1LL<<(t-1)));
}
int main(){
    tp[0]=mp[0]={1,0};
    for(int i=1;i<=30;i++){tp[i]=tp[i-1]*tau;mp[i]=mp[i-1]*mu;th[i]=3*th[i-1];}
    rows<<"system,n,u,P,D_a,D_b,index,E_num,E_den,large,divides,domain\n";
    cycles<<"system,n,u,word,least,greatest,states\n";
    for(n=1;n<=30;n++){
        for(int s=0;s<4;s++)for(int u=0;u<=n;u++){
            auto &c=r[s][u];c=Row{};
            c.d=s<2?(s==1&&u%2?tp[n]+mp[u]:tp[n]-mp[u]):Z{(1LL<<n)-th[u],0};
            c.index=s<2?norm(c.d):abs(c.d.a);
            assert(c.index>0);
        }
        rec(1,1,0,{0,0},{0,0},0);
        for(int s=0;s<4;s++)for(int u=0;u<=n;u++){
            auto &c=r[s][u];
            rows<<names[s]<<','<<n<<','<<u<<','<<c.p<<','<<c.d.a<<','<<c.d.b<<','<<c.index<<','<<c.p<<','<<c.index<<','<<c.large<<','<<c.hits<<','<<c.valid<<'\n';
        }
        rows.flush();cycles.flush();cerr<<"completed "<<n<<endl;
    }
}
