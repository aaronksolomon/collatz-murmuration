// OAK03 FR03/14: deterministic complete integer word, H85 b=10, r=47, ell=46.
// Source cylinders are necessary; no freely chosen word, output, phase or root.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using U=unsigned __int128;
constexpr int H=85,R=47,ELL=46,B=10,QMAX=15;
constexpr U MASK=(U(1)<<H)-1;
constexpr U LMIN=(U(1)<<71)-(U(1)<<31);
constexpr U LIFT_CUTOFF=(U(1)<<45);
constexpr uint64_t MAX_CODES=1200000,MAX_NODES=10000000,MAX_SECS=90;
std::array<U,100> inv3pow{};
std::array<uint64_t,ELL> earlyFail{};
uint64_t codes=0,nodes=0,potential=0,initialOK=0,qExceeded=0,terminalFails=0,fullPositive=0,complete=0,firstLift=0,secondLift=0,outside=0,prefixBad=0;
uint64_t hash=14695981039346656037ULL;
U POW3R=1;
std::chrono::steady_clock::time_point started;
std::string dec(U v){if(!v)return "0";std::string s;while(v){s.push_back(char('0'+v%10));v/=10;}std::reverse(s.begin(),s.end());return s;}
int v2(U n){if(!n)throw std::runtime_error("v2 zero");uint64_t low=uint64_t(n);return low?__builtin_ctzll(low):64+__builtin_ctzll(uint64_t(n>>64));}
void quota(){
 if(codes>MAX_CODES||nodes>MAX_NODES)throw std::runtime_error("bounded count quota exceeded");
 auto sec=std::chrono::duration_cast<std::chrono::seconds>(std::chrono::steady_clock::now()-started).count();
 if(sec>int64_t(MAX_SECS))throw std::runtime_error("90s time quota exceeded");
}
void evaluate(U x){
 ++potential;
 if(v2(x+1)!=R+1){++prefixBad;return;}
 ++initialOK;
 U y=POW3R*((x+1)>>R)-1;
 int Q=0;
 for(int j=0;j<ELL;++j){
  U num=3*y+1;
  int e=v2(num);
  if(e<2){++earlyFail[j];return;}
  Q+=e-2;
  if(Q>QMAX){++qExceeded;return;}
  y=num>>e;
 }
 ++fullPositive;
 if((y&U(3))!=U(3)){++terminalFails;return;}
 ++complete;
 if(complete<=5)
  std::cout<<"COMPLETE_WITNESS X="<<dec(x)<<" Q="<<Q<<" endpoint="<<dec(y)<<"\n";
}
void process(U rho,int transitions){
 const U a=(U(0)-rho*inv3pow.at(transitions))&MASK;
 ++codes;
 hash^=uint64_t(a);hash*=1099511628211ULL;
 hash^=uint64_t(a>>64);hash*=1099511628211ULL;
 if(a>=LMIN){++firstLift;evaluate(a);}
 else if(a<LIFT_CUTOFF){++secondLift;evaluate(a+(U(1)<<H));}
 else ++outside;
}
void recurse(int k,int spent,int exponent,U rho){
 ++nodes;
 if((nodes&((1ULL<<18)-1))==0)quota();
 if(k>=ELL||exponent>=H)return;
 const U next=(3*rho+(U(1)<<exponent))&MASK;
 int need=std::max(0,H-exponent-2);
 if(spent+need==B)process(next,R+k+1);
 for(int d=0;d<=B-spent;++d){
  if(exponent+2+d>=H)break;
  recurse(k+1,spent+d,exponent+2+d,next);
 }
}
int main(){
 try{
  started=std::chrono::steady_clock::now();
  U inv3=1;
  for(int i=0;i<8;++i)inv3=inv3*(U(2)-U(3)*inv3);
  inv3&=MASK;
  if(((3*inv3)&MASK)!=1)throw std::runtime_error("inverse3 wrong");
  inv3pow[0]=1;
  for(size_t i=1;i<inv3pow.size();++i)inv3pow[i]=(inv3pow[i-1]*inv3)&MASK;
  for(int i=0;i<R;++i)POW3R*=3;
  U rho0=(POW3R-(U(1)<<R))&MASK;
  recurse(0,0,R,rho0);quota();
  constexpr uint64_t EXPECTED=1144066;
  if(codes!=EXPECTED)throw std::runtime_error("wrong b10 code count");
  if(firstLift+secondLift+outside!=codes || potential!=firstLift+secondLift || initialOK+prefixBad!=potential)throw std::runtime_error("partition count wrong");
  uint64_t failed=0;for(auto n:earlyFail)failed+=n;
  if(initialOK!=failed+qExceeded+fullPositive)throw std::runtime_error("path result count wrong");
  if(fullPositive!=terminalFails+complete)throw std::runtime_error("reset result count wrong");
  std::cout<<"status=COMPLETE\nH=85 r=47 ell=46 min_excess=10 Qmax=15\n";
  std::cout<<"codes="<<codes<<" nodes="<<nodes<<" checksum_FNV64=0x"<<std::hex<<hash<<std::dec<<"\n";
  std::cout<<"first_lift="<<firstLift<<" second_lift="<<secondLift<<" potential="<<potential<<" outside="<<outside<<" prefix_bad="<<prefixBad<<"\n";
  std::cout<<"prefix_r47_accepted="<<initialOK<<" Q_exceeded="<<qExceeded<<" complete_46_positive="<<fullPositive<<"\n";
  std::cout<<"next_reset_parity_failed="<<terminalFails<<" actual_complete_reset="<<complete<<"\n";
  for(int j=0;j<ELL;++j)if(earlyFail[j])std::cout<<"first_early_e1_at_positive_letter_"<<(j+1)<<"="<<earlyFail[j]<<"\n";
  std::cout<<"total_early_positive_fail="<<failed<<"\n";
  return 0;
 }catch(const std::exception& e){std::cerr<<"INCOMPLETE: "<<e.what()<<"\n";return 2;}
}
