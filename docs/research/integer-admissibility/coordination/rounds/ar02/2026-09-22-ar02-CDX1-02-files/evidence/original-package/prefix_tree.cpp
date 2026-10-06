#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
using U=unsigned __int128;
std::string dec(U n){if(!n)return "0";std::string s;while(n){s.push_back('0'+n%10);n/=10;}std::reverse(s.begin(),s.end());return s;}
U parse(const char*s){U x=0;while(*s)x=x*10+*s++-'0';return x;}
struct Check {
 uint64_t nodes=0,leaves=0,covered=0,singletons=0,unresolved=0,overflow=0;
 int maxN=0,limit=10000;U maxroot=0,maxstate=0;
 std::map<int,uint64_t> hist;
 void reject(int N,uint64_t count,U root){leaves++;covered+=count;hist[N]+=count;if(N>maxN){maxN=N;maxroot=root;}}
 bool step_safe(U y){if(y>(~U(0)-1)/3){overflow++;return false;}return true;}
 void visit(U y,U stride,U root,int N,int A,uint64_t count){
  nodes++;
  if(count==1){
   singletons++;
   for(int t=N+1;t<=limit;t++){
    bool bit=y&1;A+=bit;
    if(65LL*A-41LL*t<=0){reject(t,1,root);return;}
    if(bit){if(!step_safe(y))return;y=(3*y+1)/2;}else y/=2;
    if(y>maxstate)maxstate=y;
   }
   unresolved++;return;
  }
  for(int r=0;r<2;r++){
   U yy=y+stride*r,rr=root+(U(r)<<N);bool bit=yy&1;int AA=A+bit;
   if(65LL*AA-41LL*(N+1)<=0){reject(N+1,count/2,rr);continue;}
   if(bit){if(!step_safe(yy))continue;yy=(3*yy+1)/2;}else yy/=2;
   if(yy>maxstate)maxstate=yy;
   visit(yy,stride*(bit?3:1),rr,N+1,AA,count/2);
  }
 }
};
int main(int argc,char**argv){
 if(argc!=3){std::cerr<<"prefix_tree prefix_length entrance\n";return 2;}
 int p=std::stoi(argv[1]);if(p<12||p>75)return 2;U e=parse(argv[2]),y=e,step=1;int A=0;
 for(int i=0;i<p;i++){bool b=y&1;A+=b;if(b){y=(3*y+1)/2;step*=3;}else y/=2;}
 Check c;c.visit(y,step,e,p,A,uint64_t(1)<<(75-p));
 std::cout<<"{\"prefix_length\":"<<p<<",\"entrance\":\""<<dec(e)<<"\",\"count\":"<<(uint64_t(1)<<(75-p))<<",\"covered\":"<<c.covered<<",\"nodes\":"<<c.nodes<<",\"leaves\":"<<c.leaves<<",\"singleton_tails\":"<<c.singletons<<",\"unresolved\":"<<c.unresolved<<",\"overflow\":"<<c.overflow<<",\"max_depth\":"<<c.maxN<<",\"max_depth_root\":\""<<dec(c.maxroot)<<"\",\"max_state_representative\":\""<<dec(c.maxstate)<<"\",\"histogram\":{";
 bool comma=false;for(auto a:c.hist){if(comma)std::cout<<",";comma=true;std::cout<<"\""<<a.first<<"\":"<<a.second;}
 std::cout<<"}}\n";
}
