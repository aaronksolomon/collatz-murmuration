#define main prior_main
#include "disk.cpp"
#undef main
#include <numeric>
void inner(string s,I b,Z m,int cap){
    label="F"+s;signB=b;M=m;init();
    edges.resize(pts.size());
    ifstream in("E"+s+".edges",ios::binary);
    in.read(reinterpret_cast<char*>(edges.data()),edges.size()*sizeof(Edge));assert(in);
    vector<int> order;
    for(size_t i=0;i<pts.size();i++)if(N(pts[i])<=100000)order.push_back(i);
    sort(order.begin(),order.end(),[](int i,int j){return rankz(i)<rankz(j);});
    vector<int> seen(pts.size(),-1);
    int test=0,closed=0;
    ofstream frontier(label+".front");
    for(int i:order){
        int j=i;
        while(j>=0&&seen[j]<0){
            seen[j]=i;
            if(edges[j].to==-1){
                int h=edges[j].len;
                if(elapsed()<1550){
                    auto e=edge(pts[j],cap);assert(e.len>h);
                    edges[j]=e;test++;
                    if(e.to>=0)closed++;
                }
                frontier<<s<<","<<pts[i].a<<","<<pts[i].b<<","<<pts[j].a<<","<<pts[j].b<<","<<edges[j].len<<","<<int(edges[j].to>=0)<<endl;
                if(test%5==0)cerr<<s<<" "<<test<<" resolved "<<closed<<" time "<<elapsed()<<endl;
            }
            j=edges[j].to;
        }
    }
    ofstream bin(label+".edges",ios::binary);
    bin.write(reinterpret_cast<const char*>(edges.data()),edges.size()*sizeof(Edge));bin.close();
    classify();report();
    cerr<<s<<" "<<test<<" returns "<<closed<<" seconds "<<elapsed()<<endl;
}
int main(int argc,char**argv){
    points();int cap=atoi(argv[1]);
    inner("pp",1,{-1,-1},cap);inner("pm",1,{1,1},cap);
    inner("mp",-1,{-1,-1},cap);inner("mm",-1,{1,1},cap);
    return 0;
}
