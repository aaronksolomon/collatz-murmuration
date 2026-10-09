// FIR03/09 preregistered finite H85 absolute-code/residue/weight extension, ell=55..57.
// Accepted R6 source-cylinder grammar; no Collatz trajectories, no roots sampled.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
using U=unsigned __int128;using u64=uint64_t;
static constexpr int H=85,RMAX=47,BITS=20;
static constexpr u64 EXPECT[3]={28237738ULL,20800518ULL,15669463ULL};
static const U MASK=(U(1)<<85)-1,ROOTCAP=U(1)<<75,WNUM=U(1)<<95;
static std::array<U,120> INVPOW;
static int ell=55;
static u64 allnodes=0,allcodes=0;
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
 u64 result=0;
 for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j)
   result+=binom(std::min(q,L-2*j+1)+j-1,j-1);
 return result;
}
struct Cell{int r,j;U inverse;u64 count=0,units=0,low=0;};
void emit(int E,U rho,Cell&c){
 if(E>=H)fail("prefix crossed early");
 U numerator=(3*rho+(U(1)<<E))&MASK;
 U a=(U(0)-numerator*c.inverse)&MASK;
 if(!a || !(a&1))fail("source residue zero/even");
 U ap1=a+1;
 if((ap1&((U(1)<<(c.r+1))-1)) || !((ap1>>(c.r+1))&1))
   fail("source v2(a+1) mismatch, ell="+std::to_string(ell)+" r="+std::to_string(c.r));
 u64 cost;
 if(a<=ROOTCAP){cost=u64(1)<<BITS;++c.low;}
 else{
   cost=u64((WNUM+a-1)/a);
   if(cost==0 || cost>(u64(1)<<BITS))fail("ceil residue price invalid");
 }
 ++c.count;c.units+=cost;++allcodes;
}
void enumerate(int remaining,int budget,int E,U rho,Cell&c){
 if(++allnodes>250000000ULL)fail("preregistered 250m node limit");
 if(!remaining){emit(E,rho,c);return;}
 U next=(3*rho+(U(1)<<E))&MASK;
 for(int d=0;d<=budget;++d)enumerate(remaining-1,budget-d,E+2+d,next,c);
}
int main(){
 U inverse3=1;
 for(int i=0;i<8;++i)inverse3*=U(2)-U(3)*inverse3;
 inverse3 &= MASK;
 if((3*inverse3&MASK)!=1)fail("inverse3 check");
 INVPOW[0]=1;
 for(int i=1;i<(int)INVPOW.size();++i)INVPOW[i]=(INVPOW[i-1]*inverse3)&MASK;
 std::cout<<"{\"status\":\"bounded exact R6 code source-residue root-weight audit\",\"faces\":[";
 for(ell=55;ell<=57;++ell){
   u64 facecount=0,faceunits=0,facelow=0;
   if(ell!=55)std::cout<<",";
   std::cout<<"{\"ell\":"<<ell<<",\"by_r\":[";
   int rmin=ceildiv(2*ell-29,3);
   for(int r=rmin;r<=RMAX;++r){
     int L=H-r,q=(3*r+29-2*ell)/5;
     if(q<0||2*ell+5*q>3*r+29||2*ell+5*(q+1)<=3*r+29)
       fail("cone ell/r/q mismatch");
     U rho=0;
     for(int i=0;i<r;++i)rho=(3*rho+(U(1)<<i))&MASK;
     u64 rc=0,ru=0,rl=0;
     for(int j=std::max(1,ceildiv(L-q,2));j<=(L+1)/2;++j){
       int B=std::min(q,L-2*j+1);
       if(B<0||j>=ell)fail("first capture invalid");
       Cell c{r,j,INVPOW[r+j]};
       enumerate(j-1,B,r,rho,c);
       if(c.count!=binom(B+j-1,j-1))fail("prefix stars-bars mismatch");
       rc+=c.count;ru+=c.units;rl+=c.low;
     }
     if(rc!=closedN(L,q))fail("accepted R6 closed N mismatch");
     if(r>rmin)std::cout<<",";
     std::cout<<"{\"r\":"<<r<<",\"N\":"<<rc<<",\"weight_units\":"<<ru<<"}";
     facecount+=rc;faceunits+=ru;facelow+=rl;
   }
   if(facecount!=EXPECT[ell-55])fail("independent closed total mismatch");
   bool below=(U(faceunits)*68 < U(583575000ULL)*(U(1)<<BITS));
   std::cout<<"],\"codes\":"<<facecount<<",\"low_residue_count\":"<<facelow
            <<",\"weight_units\":"<<faceunits<<",\"denominator\":1048576"
            <<",\"strict_below_compulsory\":"<<(below?"true":"false")<<"}";
 }
 if(allcodes!=64707719ULL)fail("all-faces total mismatch");
 std::cout<<"],\"all_formal_codes\":"<<allcodes<<",\"all_recursive_nodes\":"<<allnodes<<"}\n";
 return 0;
}
