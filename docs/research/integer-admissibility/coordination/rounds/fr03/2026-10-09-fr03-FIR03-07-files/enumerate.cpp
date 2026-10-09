// FIR03/07: preregistered exact stopped-code -> source-residue -> weight-bound test.
// No Collatz trajectory search. Accepted R6 finite language only, ell=58, H=85.
#include <cstdint>
#include <iostream>
#include <array>
#include <string>
#include <cstdlib>
#include <algorithm>
using u64=uint64_t;
using u128=unsigned __int128;
static constexpr int H=85, ELL=58, RMAX=47, WSHIFT=20;
static const u128 MASK=(u128(1)<<85)-1;
static const u128 ROOTCAP=u128(1)<<75;
static const u128 WEIGHTNUM=u128(1)<<95;
static std::array<u128,112> INVPOW;
static std::array<u64,86> HIST{};
static std::array<u64,86> HIST_UNITS{};
static u64 GRAND_COUNT=0, GRAND_UNITS=0, LOW_COUNT=0;

[[noreturn]] void fail(const std::string& s){std::cerr<<"FALSIFIER: "<<s<<"\n";std::exit(2);}
int ceildiv(int x,int y){return (x+y-1)/y;}
u64 choose(int n,int k){
 if(k<0||n<k)return 0;
 k=std::min(k,n-k);
 u128 acc=1;
 for(int i=1;i<=k;i++)acc=acc*unsigned(n-k+i)/unsigned(i);
 if(acc>UINT64_MAX)fail("comb overflow");
 return u64(acc);
}
u64 N(int L,int q){
 u64 v=0;
 for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j)
  v+=choose(std::min(q,L-2*j+1)+j-1,j-1);
 return v;
}
int bit_length(u128 x){int n=0;while(x){++n;x>>=1;}return n;}
std::string dec(u128 x){
 if(!x)return "0";
 std::string s;while(x){s.push_back(char('0'+x%10));x/=10;}
 std::reverse(s.begin(),s.end());return s;
}
struct Cell {int r=0,j=0;u64 count=0,units=0;u128 inv=0;};

void emit(int E,u128 rho,Cell& cell){
 if(E>=H)fail("before-capture E >= 85 at r="+std::to_string(cell.r));
 const u128 capture=(3*rho+(u128(1)<<E))&MASK;
 const u128 residue=(u128(0)-capture*cell.inv)&MASK;
 if((residue&1)==0||residue==0)fail("even/zero source residue");
 u128 ap1=residue+1;
 const u128 vmask=(u128(1)<<(cell.r+1))-1;
 if((ap1&vmask)!=0||((ap1>>(cell.r+1))&1)==0)
  fail("wrong source zero-run 2-adic valuation, r="+std::to_string(cell.r)+" a="+dec(residue));
 u64 units;
 if(residue<=ROOTCAP) {units=u64(1)<<WSHIFT;++LOW_COUNT;}
 else {
   units=u64((WEIGHTNUM+residue-1)/residue);
   if(units==0 || units>(u64(1)<<WSHIFT))fail("weight ceiling out of range");
 }
 ++cell.count;cell.units+=units;
 ++GRAND_COUNT;GRAND_UNITS+=units;
 int bit=bit_length(residue);
 ++HIST[bit]; HIST_UNITS[bit]+=units;
}
void gen(int remaining,int budget,int E,u128 rho,Cell& cell){
 if(remaining==0){emit(E,rho,cell);return;}
 const u128 next_rho=(3*rho+(u128(1)<<E))&MASK;
 for(int d=0;d<=budget;++d)
  gen(remaining-1,budget-d,E+2+d,next_rho,cell);
}

int main(){
 u128 inv3=1;
 for(int i=0;i<8;++i)inv3*=u128(2)-u128(3)*inv3;
 inv3 &= MASK;
 if((3*inv3&MASK)!=1)fail("modular inverse");
 INVPOW[0]=1;
 for(int i=1;i<(int)INVPOW.size();++i)INVPOW[i]=(INVPOW[i-1]*inv3)&MASK;
 const int rmin=ceildiv(2*ELL-29,3);
 std::array<u64,48> by_count{},by_units{};
 for(int r=rmin;r<=RMAX;++r){
  int L=H-r, q=(3*r+29-2*ELL)/5;
  if(q<0||2*ELL+5*q>3*r+29||2*ELL+5*(q+1)<=3*r+29)
   fail("cone bound");
  u64 count=0,units=0;
  u128 rho=0;
  for(int i=0;i<r;++i)rho=(3*rho+(u128(1)<<i))&MASK;
  for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j){
   int B=std::min(q,L-2*j+1);
   if(B<0)fail("negative budget");
   Cell cell;
   cell.r=r;cell.j=j;cell.inv=INVPOW[r+j];
   gen(j-1,B,r,rho,cell);
   const u64 expect=choose(B+j-1,j-1);
   if(cell.count!=expect)fail("j code count r="+std::to_string(r)+" j="+std::to_string(j));
   count+=cell.count;units+=cell.units;
  }
  if(count!=N(L,q))fail("per-renewal accepted R6 N mismatch at r="+std::to_string(r));
  by_count[r]=count;by_units[r]=units;
 }
 if(GRAND_COUNT!=11071526ULL)fail("ell58 total code count mismatch");
 u64 rhs=583575000ULL*(u64(1)<<WSHIFT);
 bool excludes=GRAND_UNITS*68ULL<rhs;
 std::cout<<"{\n  \"ell\":58,\"H\":85,\"status\":\"PASS exact language enumeration\",";
 std::cout<<"\n  \"code_count\":"<<GRAND_COUNT<<",\"low_residue_count_le_2pow75\":"<<LOW_COUNT;
 std::cout<<",\n  \"sum_up_rounded_weight_units\":"<<GRAND_UNITS;
 std::cout<<",\n  \"weight_upper_denominator\":"<<(u64(1)<<WSHIFT);
 std::cout<<",\n  \"compulsory_weight_numerator\":583575000,\"compulsory_weight_denominator\":68";
 std::cout<<",\n  \"strict_weight_exclusion\":"<<(excludes?"true":"false");
 std::cout<<",\n  \"by_renewal\":[";
 for(int r=rmin;r<=RMAX;++r){
  if(r>rmin)std::cout<<",";
  std::cout<<"{\"r\":"<<r<<",\"N\":"<<by_count[r]<<",\"weight_units\":"<<by_units[r]<<"}";
 }
 std::cout<<"],\n  \"by_residue_bit_length\":[";
 bool comma=false;
 for(int bit=1;bit<=H;++bit)if(HIST[bit]){
  if(comma)std::cout<<",";
  comma=true;
  std::cout<<"{\"bits\":"<<bit<<",\"N\":"<<HIST[bit]<<",\"weight_units\":"<<HIST_UNITS[bit]<<"}";
 }
 std::cout<<"]\n}\n";
 return 0;
}
