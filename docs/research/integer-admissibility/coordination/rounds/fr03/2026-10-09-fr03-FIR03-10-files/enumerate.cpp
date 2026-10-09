// FIR03/10 preregistered exact absolute-H85 stopped-code source-residue/weight at ell=49.
// No actual cycles, root searches, random sampling or outside jobs.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <array>
using U=unsigned __int128; using u64=uint64_t;
static constexpr int H=85, ELL=49, RMAX=47, BITS=20;
static constexpr u64 EXPECTED_CODES=128764514ULL;
static constexpr u64 MAX_CODES=130000000ULL, MAX_NODES=500000000ULL;
static const U MASK=(U(1)<<H)-1, ROOTCAP=U(1)<<75, WEIGHTNUM=U(1)<<95;
static std::array<U,120> INVPOW;
static u64 nodes=0, total_codes=0, total_units=0, low_residues=0;
[[noreturn]] void fail(std::string s){std::cerr<<"FALSIFIER: "<<s<<"\n";std::exit(2);}
int ceildiv(int a,int b){return (a+b-1)/b;}
u64 binom(int n,int k){
 if(k<0||n<k)return 0;
 k=std::min(k,n-k);U v=1;
 for(int i=1;i<=k;++i)v=v*U(n-k+i)/U(i);
 if(v>UINT64_MAX)fail("binomial overflow");
 return u64(v);
}
u64 closedN(int L,int q){
 u64 out=0;
 for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j)
  out+=binom(std::min(q,L-2*j+1)+j-1,j-1);
 return out;
}
struct Cell {int r,j; U inverse;u64 count=0,units=0,low=0;};
void emit(int E,U rho,Cell& c){
 if(E>=H)fail("capturing edge was not first");
 U num=(3*rho+(U(1)<<E))&MASK;
 U a=(U(0)-num*c.inverse)&MASK;
 if(a==0 || !(a&1))fail("nonpositive/even source residue");
 U ap1=a+1;
 if((ap1&((U(1)<<(c.r+1))-1)) || !((ap1>>(c.r+1))&1))
  fail("incorrect initial zero run r="+std::to_string(c.r));
 u64 cost;
 if(a<=ROOTCAP){cost=u64(1)<<BITS;++c.low;++low_residues;}
 else {
  cost=u64((WEIGHTNUM+a-1)/a);
  if(cost==0||cost>(u64(1)<<BITS))fail("invalid up-rounded cost");
 }
 ++c.count;c.units+=cost;++total_codes;total_units+=cost;
 if(total_codes>MAX_CODES)fail("hard 130m code cap");
}
void generate(int remain,int budget,int E,U rho,Cell& c){
 if(++nodes>MAX_NODES)fail("hard 500m recursion-node cap");
 if(remain==0){emit(E,rho,c);return;}
 U next=(3*rho+(U(1)<<E))&MASK;
 for(int d=0;d<=budget;++d)generate(remain-1,budget-d,E+2+d,next,c);
}
int main(){
 U inverse3=1;
 for(int i=0;i<8;++i)inverse3*=U(2)-U(3)*inverse3;
 inverse3&=MASK;
 if((3*inverse3&MASK)!=1)fail("inverse 3 incorrect");
 INVPOW[0]=1;
 for(int i=1;i<(int)INVPOW.size();++i)INVPOW[i]=(INVPOW[i-1]*inverse3)&MASK;
 const int rmin=ceildiv(2*ELL-29,3);
 std::cout<<"{\"status\":\"exact bounded H85 R6 prefix residue-weight test\","
          <<"\"ell\":"<<ELL<<",\"by_renewal\":[";
 u64 sum_codes=0,sum_units=0;
 for(int r=rmin;r<=RMAX;++r){
  int L=H-r,q=(3*r+29-2*ELL)/5;
  if(q<0||2*ELL+5*q>3*r+29||2*ELL+5*(q+1)<=3*r+29)
   fail("cone r/Q mismatch");
  U rho=0;
  for(int k=0;k<r;++k)rho=(3*rho+(U(1)<<k))&MASK;
  u64 n=0,w=0,lo=0;
  for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j){
   int B=std::min(q,L-2*j+1);
   if(B<0||j>=ELL)fail("terminal capture not in complete positive run");
   Cell c{r,j,INVPOW[r+j]};
   generate(j-1,B,r,rho,c);
   if(c.count!=binom(B+j-1,j-1))fail("prefix stars-bars count");
   n+=c.count;w+=c.units;lo+=c.low;
  }
  if(n!=closedN(L,q))fail("accepted R6 per-r inventory mismatch");
  if(r>rmin)std::cout<<",";
  std::cout<<"{\"r\":"<<r<<",\"q\":"<<q<<",\"N\":"<<n
           <<",\"weight_units\":"<<w<<",\"low_residues\":"<<lo<<"}";
  sum_codes+=n;sum_units+=w;
 }
 if(total_codes!=EXPECTED_CODES || sum_codes!=total_codes || sum_units!=total_units)
  fail("global accepted R6 code checksum mismatch");
 bool fires=U(68)*U(total_units)<U(583575000)*(U(1)<<BITS);
 std::cout<<"],\"total_codes\":"<<total_codes
          <<",\"total_recursive_nodes\":"<<nodes
          <<",\"low_residues\":"<<low_residues
          <<",\"total_weight_units\":"<<total_units
          <<",\"weight_denominator\":1048576"
          <<",\"strict_below_compulsory\":"<<(fires?"true":"false")<<"}\n";
 return 0;
}
