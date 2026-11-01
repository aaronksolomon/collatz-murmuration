// Exact inverse unit-return fibers on three preregistered Collatz signatures.
// Arithmetic selection is followed by a separate native Python replay.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U = unsigned __int128;
using S = __int128;
using Clock = std::chrono::steady_clock;
const auto started=Clock::now();
std::ofstream events, matches;
std::array<U,48> p3{};
uint64_t nodes=0, leaves=0, total_matches=0;
int active_N=0;
std::string dec(U x){if(!x)return "0";std::string s;while(x){s.push_back('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
double elapsed(){return std::chrono::duration<double>(Clock::now()-started).count();}
void emit(const std::string&s){events<<s<<'\n';events.flush();std::cout<<s<<std::endl;}
void guard(){if(elapsed()>60.0)throw std::runtime_error("60-second registered search ceiling");}
struct Entry{uint64_t key;uint32_t mask;};
struct Run{
 int N,u,L,R; uint64_t D; U twoN,twoL;
 std::vector<Entry> right; uint64_t rl=0,ll=0,queries=0,hits=0;
 Run(int nn,int uu):N(nn),u(uu),L(nn/2),R(nn-nn/2),D(uint64_t((U(1)<<nn)-p3[uu])),twoN(U(1)<<nn),twoL(U(1)<<L){}
 void tick(){++nodes;if((nodes&32767)==0)guard();}
 void gen_right(int pos,int w,U rho,uint32_t mask){
  tick();if(pos==R){++rl;++leaves;if(w<=u&&u-w<=L){uint64_t residue=uint64_t((twoL*rho)%D);right.push_back({uint64_t(w)*D+residue,mask});}return;}
  gen_right(pos+1,w,rho,mask);
  gen_right(pos+1,w+1,3*rho+(U(1)<<pos),mask|(uint32_t(1)<<pos));
 }
 U numerator(uint32_t mask,int len){U rho=0;for(int i=0;i<len;++i)if((mask>>i)&1)rho=3*rho+(U(1)<<i);return rho;}
 void report(uint32_t lm,const Entry& rm,U lr,int b,int d){
  U rho=p3[b]*lr+twoL*numerator(rm.mask,R);
  S num=S(rho)-S(twoN)*d;
  if(num<=0||num%S(D)!=0)return;
  U x=U(num/S(D));if(x<=2)return;
  uint64_t mask=uint64_t(lm)|(uint64_t(rm.mask)<<L);
  std::string word;for(int i=0;i<N;++i)word.push_back(((mask>>i)&1)?'1':'0');
  matches<<"{\"N\":"<<N<<",\"u\":"<<u<<",\"d\":"<<d<<",\"X\":\""<<dec(x)<<"\",\"rho\":\""<<dec(rho)<<"\",\"D\":\""<<D<<"\",\"word\":\""<<word<<"\"}\n";matches.flush();++hits;++total_matches;
 }
 void gen_left(int pos,int a,U rho,uint32_t mask){
  tick();if(pos==L){
   ++ll;++leaves;
   if((ll&1048575)==0)emit("{\"kind\":\"left_progress\",\"N\":"+std::to_string(N)+",\"leaves\":"+std::to_string(ll)+",\"hits\":"+std::to_string(hits)+"}");
   int b=u-a;if(b<0||b>R)return;
   uint64_t lhs=uint64_t((p3[b]*rho)%D),base=uint64_t(twoN%D);
   for(int d:{-1,1}){
    ++queries;uint64_t want=d==1?base:(base?D-base:0);
    uint64_t residue=want>=lhs?want-lhs:want+D-lhs;
    uint64_t key=uint64_t(b)*D+residue;
    auto it=std::lower_bound(right.begin(),right.end(),key,[](const Entry&e,uint64_t k){return e.key<k;});
    for(;it!=right.end()&&it->key==key;++it)report(mask,*it,rho,b,d);
   }
   return;
  }
  gen_left(pos+1,a,rho,mask);
  gen_left(pos+1,a+1,3*rho+(U(1)<<pos),mask|(uint32_t(1)<<pos));
 }
 void run(){
  active_N=N;guard();emit("{\"kind\":\"row_start\",\"N\":"+std::to_string(N)+",\"u\":"+std::to_string(u)+",\"D\":\""+std::to_string(D)+"\"}");
  right.reserve(uint64_t(1)<<R);gen_right(0,0,0,0);
  guard();std::sort(right.begin(),right.end(),[](const Entry&a,const Entry&b){return a.key<b.key||(a.key==b.key&&a.mask<b.mask);});guard();
  emit("{\"kind\":\"right_sorted\",\"N\":"+std::to_string(N)+",\"leaves\":"+std::to_string(rl)+",\"eligible\":"+std::to_string(right.size())+"}");
  gen_left(0,0,0,0);guard();
  emit("{\"kind\":\"row_complete\",\"N\":"+std::to_string(N)+",\"u\":"+std::to_string(u)+",\"left_leaves\":"+std::to_string(ll)+",\"right_leaves\":"+std::to_string(rl)+",\"right_eligible\":"+std::to_string(right.size())+",\"queries\":"+std::to_string(queries)+",\"matches\":"+std::to_string(hits)+",\"elapsed_seconds\":"+std::to_string(elapsed())+"}");
 }
};
int main(){
 if(std::filesystem::exists("inverse-events.jsonl") || std::filesystem::exists("inverse-matches.jsonl")){std::cerr<<"Existing evidence: use an empty replay directory.\n";return 2;}
 events.open("inverse-events.jsonl");matches.open("inverse-matches.jsonl");
 if(!events||!matches)return 2;
 p3[0]=1;for(size_t j=1;j<p3.size();++j)p3[j]=3*p3[j-1];
 emit(std::string("{\"kind\":\"start\",\"compiler\":\"")+__VERSION__+"\",\"sizeof_entry\":"+std::to_string(sizeof(Entry))+"}");
 try{
  for(auto row:std::array<std::pair<int,int>,3>{{{27,17},{35,22},{46,29}}}){Run r(row.first,row.second);r.run();}
  if(leaves!=17195008||nodes>34390016)throw std::runtime_error("registered domain count mismatch");
  emit("{\"kind\":\"complete\",\"half_leaves\":"+std::to_string(leaves)+",\"recursion_nodes\":"+std::to_string(nodes)+",\"matches\":"+std::to_string(total_matches)+",\"elapsed_seconds\":"+std::to_string(elapsed())+"}");
 }catch(const std::exception&e){emit(std::string("{\"kind\":\"incomplete\",\"active_N\":")+std::to_string(active_N)+",\"half_leaves\":"+std::to_string(leaves)+",\"recursion_nodes\":"+std::to_string(nodes)+",\"reason\":\""+e.what()+"\"}");return 1;}
}
