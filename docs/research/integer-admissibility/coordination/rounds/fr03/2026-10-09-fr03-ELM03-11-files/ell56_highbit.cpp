// FR03 ELM03/11: one-height-bit audit of only the ell56-vs-ell58
// NEW H85 first-saturation codes for the two r=46,47 renewals.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
using U=unsigned __int128;
constexpr int H=85;
constexpr U MASK=(U(1)<<85)-1;
constexpr U LMIN=(U(1)<<71)-(U(1)<<31);
constexpr U U0=(U(1)<<76)+(U(1)<<36);
constexpr uint64_t MAX_CODES=10000000ULL, MAX_NODES=40000000ULL;
U invPow3[128]{};
uint64_t allCodes=0,nodes=0,excessCodes=0,high=0,low=0;
uint64_t currentAll=0,currentExtra=0,currentHigh=0,currentLow=0;
uint64_t digest=14695981039346656037ULL;
U firstH0=0;
bool hasH0=false;
auto start=std::chrono::steady_clock::now();
std::string dec(U x){if(x==0)return "0";std::string s;while(x){s+=char('0'+x%10);x/=10;}std::reverse(s.begin(),s.end());return s;}
void check(){
    if(allCodes>MAX_CODES || nodes>MAX_NODES)throw std::runtime_error("code/node bound reached");
    if((nodes&((1ULL<<19)-1))==0 &&
       std::chrono::duration_cast<std::chrono::seconds>(std::chrono::steady_clock::now()-start).count()>90)
       throw std::runtime_error("90s bound reached");
}
void output(int r,int k,int spent,int exponent,U rhoNext){
    ++allCodes; ++currentAll;
    const int terminalNeeded=std::max(0,H-exponent-2);
    if(spent+terminalNeeded<=10)return;  // Old ell58 code, not a newly admitted code.
    const U residue=U(0-rhoNext*invPow3[r+k+1])&MASK;
    ++currentExtra; ++excessCodes;
    const uint64_t lo=uint64_t(residue),hi=uint64_t(residue>>64);
    digest^=lo;digest*=1099511628211ULL;digest^=hi;digest*=1099511628211ULL;
    if(residue<LMIN || residue>=U0){++high;++currentHigh;}
    else{++low;++currentLow;if(!hasH0){firstH0=residue;hasH0=true;}}
}
void recurse(int r,int k,int spent,int exponent,U rho){
    ++nodes;
    if((nodes&((1ULL<<19)-1))==0)check();
    if(k>=56 || exponent>=H)return;
    U next=(3*rho+(U(1)<<exponent))&MASK;
    const int need=std::max(0,H-exponent-2);
    if(spent+need<=11)output(r,k,spent,exponent,next);
    for(int d=0;d<=11-spent;d++){
        int nextExp=exponent+2+d;
        if(nextExp>=H)break;
        recurse(r,k+1,spent+d,nextExp,next);
    }
}
int main(){try{
    U inv3=1;for(int j=0;j<8;j++) inv3=inv3*(U(2)-U(3)*inv3);
    inv3&=MASK;if((3*inv3&MASK)!=1)throw std::runtime_error("inverse failure");
    invPow3[0]=1;for(int j=1;j<128;j++)invPow3[j]=(invPow3[j-1]*inv3)&MASK;
    std::cout<<"ell=56 r=46..47 H=85 qnew=11 qold=10\n";
    for(int r: {46,47}){
        currentAll=currentExtra=currentHigh=currentLow=0;
        U pow3=1;for(int j=0;j<r;j++)pow3=(pow3*3)&MASK;
        recurse(r,0,0,r,(pow3-(U(1)<<r))&MASK);
        uint64_t expected=r==46?2496144:1352078;
        std::cout<<"r="<<r<<" all="<<currentAll<<" new="<<currentExtra
                 <<" high="<<currentHigh<<" h0_possible="<<currentLow
                 <<" expected_extra="<<expected<<"\n";
        if(currentExtra!=expected || currentHigh+currentLow!=currentExtra)
            throw std::runtime_error("new-code count disagrees with closed N delta");
    }
    if(excessCodes!=3848222)throw std::runtime_error("total delta mismatch");
    const uint64_t fullDelta=9728992, baseWeight512=60469970;
    const uint64_t weightedUpper512=baseWeight512+512*fullDelta-256*high;
    const bool strict=U(68)*weightedUpper512<U(512)*U(583575000);
    std::cout<<"total_all="<<allCodes<<" nodes="<<nodes<<" new="<<excessCodes
             <<" high="<<high<<" h0_possible="<<low<<" hash=0x"<<std::hex<<digest<<std::dec<<"\n";
    std::cout<<"first_h0_residue="<<(hasH0?dec(firstH0):"none")<<"\n";
    std::cout<<"weightedUpper512="<<weightedUpper512<<"/512"
             <<" compulsoryLower=583575000/68"
             <<" strictBelow="<<(strict?"yes":"no")<<"\n";
    return 0;
}catch(const std::exception& e){std::cerr<<"INCOMPLETE: "<<e.what()<<"\n";return 2;}}
