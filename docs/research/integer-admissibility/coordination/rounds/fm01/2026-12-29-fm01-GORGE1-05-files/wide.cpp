// GORGE1 05, run D. Bound the array by compressing reachable states.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <sys/resource.h>
#include <vector>
#include <numeric>
using namespace std;
using Word=uint32_t;
struct Row{Word w[48];};
struct Edge{int next,inc;};
struct Node{Edge out[2];int first;};
auto start=chrono::steady_clock::now();

void run(int G,int Z){
    int p[16]={1};
    for(int i=1;i<=14;++i)p[i]=3*p[i-1];
    const int stride=2*Z+1,limit=(2*G+1)*stride;
    auto raw=[=](int g,int z){return (g+G)*stride+(z+Z);};
    auto transition=[&](int i,int e){
        int g=i/stride-G,z=i%stride-Z;
        int f=(z+e+2*Z)%2,h=g+f-e;
        int c=g==0?min(e,f):(g>0?e:f);
        int v=p[e+f-c]*z+p[max(-h,0)]*f-p[max(h,0)]*e;
        assert(v%2==0);
        v/=2;
        return Edge{abs(h)>G||abs(v)>Z||(h==0&&v==0)?-1:raw(h,v),c};
    };
    vector<int> id(limit,-1),q;
    id[raw(0,1)]=0;
    q.reserve(limit);q.push_back(raw(0,1));
    for(size_t t=0;t<q.size();++t)for(int e:{0,1}){
        int h=transition(q[t],e).next;
        if(h>=0&&id[h]==-1){id[h]=id[q[t]]+1;q.push_back(h);}
    }
    const int count=q.size();
    vector<int>().swap(q);
    vector<Node> nodes(count);
    int m=0;
    for(int i=0;i<limit;++i)if(id[i]>=0){
        nodes[m].first=id[i];id[i]=m++;
    }
    for(int i=0;i<limit;++i)if(id[i]>=0)for(int e:{0,1}){
        Edge r=transition(i,e);
        if(r.next>=0){r.next=id[r.next];assert(r.next>=0);}
        nodes[id[i]].out[e]=r;
    }
    cerr<<G<<" states "<<count<<endl;
    vector<Row> a(count),b(count);
    for(Word mod:{4294967291u,4294967279u,4294967231u,4294967197u}){
        fill(a.begin(),a.end(),Row{});
        a[id[raw(0,1)]].w[0]=1;
        // b is zero: each processed source is cleared after use.
        for(int n=0;n<=125;++n){
            int base=max(0,n-47),width=min(79,n)+1-base;
            assert(1<=width&&width<=48);
            if(n==62||n==63||n==124||n==125){
                int l=n<100?39:78;
                for(int w=l;w<=l+1;++w)for(int s:{-1,1})
                    cout<<G<<','<<n<<','<<w<<','<<s<<','<<mod<<','<<a[id[raw(0,s)]].w[w-base]<<'\n';
                cout.flush();
            }
            auto elapsed=chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count();
            if(elapsed>=720)exit(2);
            if(n%25==0){
                struct rusage ru;getrusage(RUSAGE_SELF,&ru);
                cerr<<G<<' '<<mod<<' '<<n<<" rss "<<ru.ru_maxrss<<" sec "<<elapsed<<endl;
            }
            if(n==125)break;
            int lo=max(0,n+1-47),dim=min(79,n+1)+1-lo;
            for(int i=0;i<count;++i){
                if(n<nodes[i].first)continue;
                Word *src=a[i].w;
                for(Edge r:nodes[i].out)if(r.next>=0){
                    Word *dst=b[r.next].w;
                    int shift=base+r.inc-lo,top=min(width,dim-shift);
                    for(int j=max(0,-shift);j<top;++j){
                        uint64_t x=uint64_t(dst[j+shift])+src[j];
                        dst[j+shift]=Word(x>=mod?x-mod:x);
                    }
                }
                a[i]=Row{};
            }
            swap(a,b);
        }
    }
}
int main(){run(6,512);run(12,262144);}
