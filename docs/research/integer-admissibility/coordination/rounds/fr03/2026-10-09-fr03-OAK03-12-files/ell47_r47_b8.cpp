// OAK03 FR03/12: all H85 crossing codes of minimum excess b=8, r=ell=47.
// Same-code forced absolute source residue -> all-root necessary physical-height cap.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using U = unsigned __int128;
constexpr int H=85, R=47, ELL=47, B=8;
constexpr U MASK=(U(1)<<H)-1;
constexpr U LMIN=(U(1)<<71)-(U(1)<<31);
constexpr U LIFT_CUTOFF=U(1)<<45;
constexpr uint64_t MAX_CODES=500000, MAX_NODES=10000000, MAX_SECS=75;
std::array<U,100> inv3pow{};
std::array<U,10> UPPER{};
std::array<uint64_t,10> hist{};
uint64_t codes=0,nodes=0,secondLift=0,rejected=0;
uint64_t hash=14695981039346656037ULL;
std::chrono::steady_clock::time_point started;
std::string dec(U v){
 if(!v)return "0";
 std::string s; while(v){s.push_back(char('0'+v%10));v/=10;}
 std::reverse(s.begin(),s.end());return s;
}
void quota(){
 if(codes>MAX_CODES||nodes>MAX_NODES)throw std::runtime_error("count quota exceeded");
 auto sec=std::chrono::duration_cast<std::chrono::seconds>(
    std::chrono::steady_clock::now()-started).count();
 if(sec>int64_t(MAX_SECS))throw std::runtime_error("75s time quota exceeded");
}
void process(U rho,int transitions){
 U a=(U(0)-rho*inv3pow.at(transitions))&MASK;
 ++codes;
 hash^=uint64_t(a);hash*=1099511628211ULL;
 hash^=uint64_t(a>>64);hash*=1099511628211ULL;
 if(a>=LMIN){
   int h=0;while(h<9 && a>=UPPER[h])++h;
   ++hist[h];
 }else if(a<LIFT_CUTOFF){
   ++secondLift;
 }else ++rejected;
}
void recurse(int k,int spent,int exponent,U rho){
 ++nodes;
 if((nodes&((1ULL<<18)-1))==0)quota();
 if(k>=ELL || exponent>=H)return;
 const U nr=(3*rho+(U(1)<<exponent))&MASK;
 const int need=std::max(0,H-exponent-2);
 if(spent+need==B)process(nr,R+k+1);
 for(int d=0;d<=B-spent;++d){
   if(exponent+2+d>=H)break;
   recurse(k+1,spent+d,exponent+2+d,nr);
 }
}
int main(){
 try{
 started=std::chrono::steady_clock::now();
 U inv3=1;
 for(int k=0;k<8;++k) inv3=inv3*(U(2)-U(3)*inv3);
 inv3 &= MASK;
 if((inv3*3&MASK)!=1)throw std::runtime_error("inverse-3 validation failed");
 inv3pow[0]=1;
 for(size_t i=1;i<inv3pow.size();++i)
   inv3pow[i]=(inv3pow[i-1]*inv3)&MASK;
 for(int h=0;h<10;++h)
   UPPER[h]=(U(1)<<(76+h))+(U(1)<<(36+h));
 U p3=1;
 for(int i=0;i<R;++i)p3=(p3*3)&MASK;
 U rho0=(p3-(U(1)<<R))&MASK;
 recurse(0,0,R,rho0);quota();
 const uint64_t EXPECTED=319770;
 if(codes!=EXPECTED)throw std::runtime_error("NC85 b8 inventory mismatch");
 uint64_t total=secondLift+rejected;
 for(auto h:hist)total+=h;
 if(total!=codes)throw std::runtime_error("height partition mismatch");
 std::cout<<"status=COMPLETE\n";
 std::cout<<"H="<<H<<" r="<<R<<" ell="<<ELL<<" min_excess="<<B<<"\n";
 std::cout<<"codes="<<codes<<" expected="<<EXPECTED<<" nodes="<<nodes<<"\n";
 for(size_t h=0;h<hist.size();++h)
   std::cout<<"h"<<h<<"="<<hist[h]<<"\n";
 std::cout<<"second_lift="<<secondLift<<"\n";
 std::cout<<"rejected="<<rejected<<"\n";
 std::cout<<"checksum_FNV64=0x"<<std::hex<<hash<<std::dec<<"\n";
 std::cout<<"first_lift_root_min="<<dec(LMIN)<<"\n";
 std::cout<<"second_lift_offset_max="<<dec(LIFT_CUTOFF)<<"\n";
 return 0;
 }catch(const std::exception& ex){
   std::cerr<<"INCOMPLETE: "<<ex.what()<<"\n";return 2;
 }
}
