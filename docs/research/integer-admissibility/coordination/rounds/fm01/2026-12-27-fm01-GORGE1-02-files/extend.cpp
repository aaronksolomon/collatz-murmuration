#define main prior_main
#include "disk.cpp"
#undef main
void more(string s,I b,Z m,int cap){
    label="E"+s;signB=b;M=m;init();
    edges.resize(pts.size());
    ifstream in(s+".edges",ios::binary);
    in.read(reinterpret_cast<char*>(edges.data()),edges.size()*sizeof(Edge));assert(in);
    int done=0,closed=0;
    for(size_t i=0;i<pts.size();i++)if(edges[i].to<0){
        auto e=edge(pts[i],cap);
        assert(e.len>edges[i].len);
        edges[i]=e;
        if(e.to>=0)closed++;
        if(++done%100==0)cerr<<s<<" "<<done<<" returns "<<closed<<" time "<<elapsed()<<endl;
        if(elapsed()>1650)exit(2);
    }
    ofstream bin(label+".edges",ios::binary);
    bin.write(reinterpret_cast<const char*>(edges.data()),edges.size()*sizeof(Edge));bin.close();
    classify();report();
}
int main(int argc,char**argv){
    points();int cap=atoi(argv[1]);
    more("pm",1,{1,1},cap);more("pp",1,{-1,-1},cap);
    more("mp",-1,{-1,-1},cap);more("mm",-1,{1,1},cap);
    cerr<<"done "<<elapsed()<<"s"<<endl;
    return 0;
}
