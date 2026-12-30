// GORGE1, FM01 wave 6. Exact lower counts by prefix box.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <iostream>
#include <string>
#include <sys/resource.h>
using namespace std;
using U=unsigned __int128;
constexpr int G=6,Z=512,N=125;
constexpr int power[]={1,3,9,27,81,243,729,2187};
using Table=U[2*G+1][2*Z+1][N+1];
static Table firstTab,secondTab;

string dec(U x){
    if(x<10)return to_string(int(x));
    return dec(x/10)+char('0'+int(x%10));
}
void check(int n,Table &a){
    int cnt[2][13]={};
    for(int t=0;t<(1<<n);++t){
        long long x=t,y=t+1;
        int u=0,v=0;
        bool inside=true;
        for(int i=0;i<n;++i){
            int e=x%2,f=y%2;
            x=e?(3*x+1)/2:x/2;
            y=f?(3*y+1)/2:y/2;
            u+=e;v+=f;
            if(abs(u-v)>G){inside=false;break;}
            long long z=power[max(u-v,0)]*y-power[max(v-u,0)]*x;
            if(abs(z)>Z){inside=false;break;}
        }
        if(inside && u==v && abs(y-x)==1)++cnt[y>x][u];
    }
    for(int w=0;w<=n;++w)for(int j:{-1,1})
        assert(a[G][Z+j][w]==U(cnt[j>0][w]));
}
int main(){
    auto start=chrono::steady_clock::now();
    auto a=&firstTab,b=&secondTab;
    (*a)[G][Z+1][0]=1;
    cout<<"n,weight,keep,reverse\n";
    for(int n=0;n<=N;++n){
        if(n<=12)check(n,*a);
        if(n<=12 || n%20==0 || n>=124){
            for(int w=0;w<=n;++w){
                U pos=(*a)[G][Z+1][w],neg=(*a)[G][Z-1][w];
                if(n>12 && (w*10<5*n || w*10>7*n))continue;
                cout<<n<<','<<w<<','<<dec(pos)<<','<<dec(neg)<<'\n';
            }
            struct rusage ru; getrusage(RUSAGE_SELF,&ru);
            cerr<<n<<" RSS "<<ru.ru_maxrss<<" elapsed_ms "<<chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-start).count()<<'\n';
        }
        if(n==N)break;
        if(chrono::steady_clock::now()-start>chrono::seconds(1650))return 2;
        U total=0;
        for(int g=-G;g<=G;++g)for(int z=-Z;z<=Z;++z){
            auto &src=(*a)[G+g][Z+z];
            for(int e:{0,1}){
                int f=(z+e+2*Z)%2,h=g+f-e;
                int c=g>0?e:g<0?f:min(e,f);
                int p=power[e+f-c]*z+power[max(-h,0)]*f-power[max(h,0)]*e;
                assert(p%2==0);
                p/=2;
                if(abs(h)>G || abs(p)>Z || (!h && !p))continue;
                auto &dest=(*b)[G+h][Z+p];
                for(int w=0;w<=n;++w)dest[w+c]+=src[w];
            }
            for(int w=0;w<=n;++w){total+=src[w];src[w]=0;}
        }
        assert(total<=(U(1)<<n));
        swap(a,b);
    }
}
