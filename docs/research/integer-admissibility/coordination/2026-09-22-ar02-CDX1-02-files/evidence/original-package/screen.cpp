#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
using U=unsigned __int128;
std::string str(U n){if(!n)return "0";std::string s;while(n){s.push_back('0'+n%10);n/=10;}std::reverse(s.begin(),s.end());return s;}
U parse(const std::string&s){U x=0;for(char c:s)x=x*10+c-'0';return x;}
int main(int argc,char**argv){
 if(argc<5){std::cerr<<"screen s entrance count max_steps [first_index]\n";return 2;}
 int s=std::stoi(argv[1]),p=s+1,max_steps=std::stoi(argv[4]); U e=parse(argv[2]);
 uint64_t count=std::stoull(argv[3]),first=argc>5?std::stoull(argv[5]):0;
 U mod=U(1)<<p,y0=e;int A0=0;U step=1;
 for(int j=0;j<p;j++){bool b=y0&1;A0+=b;if(b){y0=(3*y0+1)/2;step*=3;}else y0/=2;}
 uint64_t bad=0,overflow=0,unresolved=0,imax=0;int maxN=0;U maxstate=0;std::map<int,uint64_t> hist;
 for(uint64_t i=first;i<first+count;i++){
  U y=y0+U(i)*step; int A=A0;bool done=false;
  for(int N=p+1;N<=max_steps;N++){
   bool b=y&1;A+=b;
   if(b){if(y>(~U(0)-1)/3){overflow++;done=true;break;} y=(3*y+1)/2;} else y/=2;
   if(y>maxstate)maxstate=y;
   if(65LL*A-41LL*N<=0){bad++;hist[N]++;if(N>maxN){maxN=N;imax=i;}done=true;break;}
  }
  if(!done)unresolved++;
 }
 std::cout<<"{\"s\":"<<s<<",\"p\":"<<p<<",\"entrance\":\""<<str(e)<<"\",\"count\":"<<count<<",\"first_index\":"<<first<<",\"rejected\":"<<bad<<",\"overflow\":"<<overflow<<",\"unresolved\":"<<unresolved<<",\"max_depth\":"<<maxN<<",\"max_depth_index\":"<<imax<<",\"max_state\":\""<<str(maxstate)<<"\",\"histogram\":{";
 bool comma=false;for(auto kv:hist){if(comma)std::cout<<",";comma=true;std::cout<<"\""<<kv.first<<"\":"<<kv.second;}
 std::cout<<"}}\n";
}
