#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdlib>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <map>
#include <tuple>
#include <vector>
using namespace std;
using I=long;
constexpr I R=1000000, J=14, H=1<<J, small=1<<25;
struct Z{I a=0,b=0;};
Z mul(Z x,Z y){return {x.a*y.a-2*x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b};}
I N(Z x){return x.a*x.a+x.a*x.b+2*x.b*x.b;}
Z M;
I signB,lift;
Z step(Z x){
    if(x.a&1){x=mul(x,M);x.a++;}
    return {signB*(x.a/2+x.b),-signB*(x.a/2)};
}
struct Jump{Z a,c;};
Jump table[H];
void init(){
    lift=0;
    for(I k=2;k<H;k*=2)if((lift*lift-lift+2)%(2*k))lift+=k;
    assert((lift*lift-lift+2)%H==0&&lift%2==0);
    Z alpha{1,0};
    for(int i=0;i<J;i++)alpha=mul(alpha,{signB,-signB});
    for(I r=0;r<H;r++){
        Z x{r,0},a=alpha;
        for(int k=0;k<J;k++){if(x.a&1)a=mul(a,M);x=step(x);}
        Z c{x.a*H-a.a*r,x.b*H-a.b*r};
        table[r]={a,c};
        Z z{r-lift+H,1},y=z;
        for(int k=0;k<J;k++)y=step(y);
        auto t=mul(a,z);
        assert(t.a+c.a==H*y.a&&t.b+c.b==H*y.b);
    }
}
struct Big{
    mpz_class a,b,x,y;
    Big(Z z):a(z.a),b(z.b){}
    void jump(){
        I r=(mpz_fdiv_ui(a.get_mpz_t(),H)+lift*mpz_fdiv_ui(b.get_mpz_t(),H))&(H-1);
        auto [g,c]=table[r];
        x=(a*g.a-b*(2*g.b)+c.a)>>J;
        y=(a*g.b+b*(g.a+g.b)+c.b)>>J;
        a.swap(x);b.swap(y);
    }
    void one(){
        if(mpz_odd_p(a.get_mpz_t())){
            x=(a*M.a-b*(2*M.b)+1)>>1;
            y=a*M.b+b*(M.a+M.b);
            a=x+y;b=-x;
        }else{a>>=1;b+=a;b.swap(a);b=-b;}
        if(signB<0){a=-a;b=-b;}
    }
    bool high(){return mpz_cmpabs_ui(a.get_mpz_t(),small)>0||mpz_cmpabs_ui(b.get_mpz_t(),small)>0;}
    Z out(){assert(!high());return {a.get_si(),b.get_si()};}
};
vector<Z> pts;
int ix[1601][2201];
int id(Z z){assert(N(z)<=R);return ix[z.b+800][z.a+1100];}
void points(){
    for(I b=-800;b<=800;b++)for(I a=-1100;a<=1100;a++)if(N({a,b})<=R){
        ix[b+800][a+1100]=int(pts.size());pts.push_back({a,b});
    }
}
struct Edge{int to,len;};
Edge edge(Z z,int cap){
    int k=0;
    while(k<cap){
        z=step(z);k++;
        if(N(z)<=R)return {id(z),k};
        if(abs(z.a)>small||abs(z.b)>small){
            Big g(z);
            while(g.high()&&k<cap){
                if(k+J<=cap){g.jump();k+=J;}
                else{g.one();k++;}
            }
            if(g.high())break;
            z=g.out();
            if(N(z)<=R)return {id(z),k};
        }
    }
    return {-1,cap};
}
struct Cycle{I index,n,u,peakid;mpz_class peak;};
string label;
vector<Edge> edges;
vector<int> fate;
vector<Cycle> cycles;
auto rankz(I i){auto z=pts[i];return make_tuple(N(z),z.a,z.b);}
void classify(){
    int sz=pts.size();fate.assign(sz,-2);cycles.clear();
    vector<int> path;
    for(int i=0;i<sz;i++)if(fate[i]==-2){
        int j=i;path.clear();
        while(j!=-1&&fate[j]==-2){
            path.push_back(j);fate[j]=-3;j=edges[j].to;
        }
        int dest=-1;
        if(j>=0&&fate[j]==-3){
            int cur=j,least=j;I n=0;
            do{
                if(rankz(cur)<rankz(least))least=cur;
                n+=edges[cur].len;cur=edges[cur].to;
            }while(cur!=j);
            Big z(pts[least]);I u=0,pi=0;mpz_class peak=0,val;
            for(I t=0;t<n;t++){
                u+=mpz_odd_p(z.a.get_mpz_t());
                val=z.a*z.a+z.a*z.b+2*z.b*z.b;
                assert(val>=N(pts[least]));
                if(val>peak){peak=val;pi=t;}
                if(t)assert(z.a!=pts[least].a||z.b!=pts[least].b);
                z.one();
            }
            assert(z.a==pts[least].a&&z.b==pts[least].b);
            dest=cycles.size();cycles.push_back({least,n,u,pi,peak});
        }else if(j>=0)dest=fate[j];
        for(int r:path)fate[r]=dest;
    }
}
void report(){
    vector<int> ord,code(cycles.size());
    for(int k=0;k<int(cycles.size());k++)ord.push_back(k);
    sort(ord.begin(),ord.end(),[](int i,int j){return rankz(cycles[i].index)<rankz(cycles[j].index);});
    for(int i=0;i<int(ord.size());i++)code[ord[i]]=i;
    vector<I> a(ord.size()+1),b=a,c=a;
    ofstream f(label+".atlas"),out(label+".csv"),ex(label+".open");
    int last=-9999,op=0;I length=0;
    for(int i=0;i<int(pts.size());i++){
        auto z=pts[i];I t=N(z);length+=edges[i].len;
        if(edges[i].to==-1){ex<<z.a<<","<<z.b<<"\n";op++;}
        int k=fate[i]<0?int(ord.size()):code[fate[i]];
        a[k]+=t<=20000;b[k]+=t<=100000;c[k]++;
        if(t<=100000){
            if(last!=z.b){if(last!=-9999)f<<"\n";last=z.b;f<<z.b<<" "<<z.a<<" ";}
            f<<k<<" ";
        }
    }
    f<<"\n";
    out<<"map,id,a,b,min,n,u,max_at,max,N20k,N100k,N1M\n";
    for(int k=0;k<int(ord.size());k++){
        auto &y=cycles[ord[k]];auto z=pts[y.index];
        out<<label<<","<<k<<","<<z.a<<","<<z.b<<","<<N(z)<<","<<y.n<<","<<y.u<<","<<y.peakid<<","<<y.peak<<","<<a[k]<<","<<b[k]<<","<<c[k]<<"\n";
    }
    out<<label<<","<<ord.size()<<",open,,,,,,,"<<a.back()<<","<<b.back()<<","<<c.back()<<"\n";
    cerr<<label<<" cycles "<<ord.size()<<" steps "<<length<<" exits "<<op<<" open "<<a.back()<<" "<<b.back()<<" "<<c.back()<<endl;
}
auto start=chrono::steady_clock::now();
I elapsed(){return chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count();}
void run(string s,I b,Z m,int cap){
    label=s;signB=b;M=m;init();
    edges.clear();
    int k=0;
    for(auto z:pts){
        edges.push_back(edge(z,cap));
        if(++k%250000==0){
            cerr<<label<<" "<<k<<" "<<elapsed()<<"s"<<endl;
            if(elapsed()>1680)exit(2);
        }
    }
    ofstream bin(label+".edges",ios::binary);
    bin.write(reinterpret_cast<const char*>(edges.data()),edges.size()*sizeof(Edge));bin.close();
    classify();report();
}
int main(int argc,char**argv){
    points();int cap=atoi(argv[1]);cerr<<pts.size()<<" points\n";
    run("pp",1,{-1,-1},cap);run("pm",1,{1,1},cap);
    run("mp",-1,{-1,-1},cap);run("mm",-1,{1,1},cap);
    run("lo",1,{1,-1},cap);run("hi",1,{-1,2},512);
    cerr<<"done "<<elapsed()<<"s"<<endl;
}
