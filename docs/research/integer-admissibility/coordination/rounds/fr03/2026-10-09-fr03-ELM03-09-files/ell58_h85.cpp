// FR03 ELM03/09: exact, bounded H=85 stopped-code source-cylinder audit.
// No trajectories or sampled random orbits: enumerate all terminal-saturation codes
// for the original genuine ARR ell=58 cone, and compute a uniformly valid
// overestimate of the canonical source weight across all licensed roots.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>

using U = unsigned __int128;
constexpr int H = 85;
constexpr int ELL = 58;
constexpr U MASK = (U(1) << H) - 1;
constexpr U LMIN = (U(1) << 71) - (U(1) << 31);
constexpr U LIFT_CUTOFF = (U(1) << 45);
constexpr uint64_t MAX_CODES = 18000000ULL;
constexpr uint64_t MAX_NODES = 120000000ULL;
constexpr uint64_t MAX_SECONDS = 90ULL;

std::array<U, 180> inv3power{};
std::array<U, 10> UPPER{};
std::chrono::steady_clock::time_point beginTime;
uint64_t globalCodes=0, globalNodes=0, totalWeight512=0;

std::string as_dec(U z) {
    if (!z) return "0";
    std::string s;
    while (z) { s.push_back(char('0' + z % 10)); z /= 10; }
    std::reverse(s.begin(), s.end());
    return s;
}

uint64_t binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    k=std::min(k,n-k);
    U ans=1;
    for(int i=1;i<=k;i++){ans=ans*U(n-k+i)/U(i);}
    if(ans > U(UINT64_MAX)) throw std::runtime_error("binomial overflow");
    return uint64_t(ans);
}

uint64_t closedN(int L, int q) {
    uint64_t total=0;
    for (int j=(L-q+1)/2;j<=(L+1)/2;j++) {
        int s=std::min(q,L-2*j+1);
        if(s<0 || j<1) throw std::runtime_error("invalid closed-N parameters");
        total+=binom(s+j-1,j-1);
    }
    return total;
}

struct Row {
    int r=0,q=0;
    uint64_t codes=0;
    uint64_t candidates=0;
    uint64_t highLift=0;
    uint64_t weight512=0;
    uint64_t nodes=0;
    uint64_t histogram[10]{};
    uint64_t hash=14695981039346656037ULL;
};

void cap_check() {
    if(globalCodes > MAX_CODES || globalNodes > MAX_NODES)
        throw std::runtime_error("bounded total-code/node quota hit");
    if ((globalNodes & ((1ULL<<20)-1)) == 0) {
        auto secs = std::chrono::duration_cast<std::chrono::seconds>(
               std::chrono::steady_clock::now()-beginTime).count();
        if (secs>int64_t(MAX_SECONDS))
            throw std::runtime_error("bounded wall-time quota hit");
    }
}

void process(Row& row, U rho, int transitions) {
    const U xres = U(0 - (rho * inv3power[transitions])) & MASK;
    row.codes++; globalCodes++;
    // Deterministic cheap checksum of the enumerated source residues.
    const uint64_t lo=uint64_t(xres);
    const uint64_t hi=uint64_t(xres>>64);
    row.hash ^= lo; row.hash *= 1099511628211ULL;
    row.hash ^= hi; row.hash *= 1099511628211ULL;

    // A genuine source X is congruent to xres mod 2^85 and must lie in
    // (x/Lambda, Lambda*2^10*x), x in [2^71+3,2^75).
    // The union over all these roots lies in (LMIN, 2^85+2^45).
    // Thus only lifts xres and xres+2^85 can occur; the latter only if
    // xres<2^45 and has height h=9, weight <2^-9.
    if (xres >= LMIN) {
        unsigned h=0;
        while(h<9 && xres>=UPPER[h]) ++h;
        row.histogram[h]++;
        row.candidates++;
        row.weight512 += (512ULL >> h);
        totalWeight512 += (512ULL >> h);
    }
    if (xres<LIFT_CUTOFF) {
        row.highLift++;
        row.weight512++;
        totalWeight512++;
    }
}

void recurse(Row& row,int k,int spent,int exponent,U rho) {
    ++row.nodes; ++globalNodes;
    if ((globalNodes & ((1ULL<<20)-1)) == 0) cap_check();
    if(k>=ELL || exponent>=H) return;
    const U rhoNext=(3*rho+(U(1)<<exponent))&MASK;
    const int terminalNeed=std::max(0,H-exponent-2);
    if(terminalNeed<=row.q-spent){process(row,rhoNext,row.r+k+1);}
    for(int d=0;d<=row.q-spent;d++) {
        int exNext=exponent+2+d;
        if(exNext>=H) break;
        recurse(row,k+1,spent+d,exNext,rhoNext);
    }
}

int main(int argc,char**argv){
    try {
        int from=29,to=47;
        if(argc==3){from=std::stoi(argv[1]);to=std::stoi(argv[2]);}
        if(from<29 || to>47 || from>to) throw std::runtime_error("r must be subset of 29..47");
        beginTime=std::chrono::steady_clock::now();
        // Newton inversion modulo 2^128, then truncate to 2^85.
        U inv3=1;
        for(int i=0;i<8;i++) inv3=inv3*(U(2)-U(3)*inv3);
        inv3 &= MASK;
        if(((inv3*3)&MASK)!=1) throw std::runtime_error("inverse-3 check failed");
        inv3power[0]=1;
        for(size_t i=1;i<inv3power.size();i++) inv3power[i]=(inv3power[i-1]*inv3)&MASK;
        for(int h=0;h<10;h++) UPPER[h]=(U(1)<<(76+h))+(U(1)<<(36+h));
        std::cout<<"H="<<H<<" ELL="<<ELL<<" r_range="<<from<<".."<<to
                 <<" maxCodes="<<MAX_CODES<<" maxNodes="<<MAX_NODES
                 <<" maxSeconds="<<MAX_SECONDS<<"\n";
        std::cout<<"r,q,L,closedN,enumeratedN,eligibleFirstLift,possibleSecondLift,weight512,hash\n";
        for(int r=from;r<=to;r++) {
            Row row; row.r=r; row.q=(3*r-87)/5;
            const int L=H-r;
            U pow3r=1;
            for(int i=0;i<r;i++)pow3r=(pow3r*3)&MASK;
            U rhoInitial=(pow3r-(U(1)<<r))&MASK;
            recurse(row,0,0,r,rhoInitial);
            const uint64_t formula=closedN(L,row.q);
            std::cout<<r<<","<<row.q<<","<<L<<","<<formula<<","<<row.codes<<","<<row.candidates
                     <<","<<row.highLift<<","<<row.weight512<<",0x"<<std::hex<<row.hash<<std::dec<<"\n";
            std::cout.flush();
            if(row.codes!=formula)throw std::runtime_error("count disagrees with accepted closed N formula");
            cap_check();
        }
        std::cout<<"TOTAL_CODES="<<globalCodes<<" TOTAL_NODES="<<globalNodes
                 <<" TOTAL_WEIGHT512="<<totalWeight512
                 <<" TOTAL_WEIGHT_UPPER="<<totalWeight512<<"/512"
                 <<" COMPULSORY_LOWER=583575000/68"<<"\n";
        // Exact rational comparison: UPPER < LOWER iff 68*totalWeight512<512*583575000.
        const bool strict=U(68)*U(totalWeight512) < U(512)*U(583575000);
        std::cout<<"STRICT_BOUND_BELOW_COMPULSORY="<<(strict?"yes":"no")<<"\n";
        return 0;
    }catch(const std::exception&e){std::cerr<<"INCOMPLETE: "<<e.what()<<"\n";return 2;}
}
