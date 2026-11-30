// Scan exact merged entrance intervals. Emit every full-length survivor for exact scoring.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>

struct Trace {
    uint64_t end;
    unsigned steps = 0;
    unsigned odds = 0;
};

Trace follow(uint64_t start, unsigned limit) {
    Trace t{start};
    while (t.steps < limit && t.end > 2) {
        if (t.end & 1) {
            if (t.end > (std::numeric_limits<uint64_t>::max() - 1) / 3)
                throw std::overflow_error("3x+1 overflow");
            t.end = (3*t.end + 1)/2;
            ++t.odds;
        } else {
            t.end /= 2;
        }
        ++t.steps;
    }
    return t;
}

int main() {
    auto onyx = follow(11750041759, 485);
    auto small = follow(41, 62);
    if (onyx.end != 11738036600 || onyx.odds != 306 || small.end != 40 || small.odds != 39)
        throw std::runtime_error("control failed");
    std::ofstream progress("intervals.tsv"), survivors("survivors.tsv");
    progress.exceptions(std::ios::badbit | std::ios::failbit);
    survivors.exceptions(std::ios::badbit | std::ios::failbit);
    progress << "lo\thi\tstarts\tsurvivors\tlongest\twitness\n";
    survivors << "start\tend\todds\n";
    uint64_t lo, hi, total=0, previous=0;
    while (std::cin >> lo >> hi) {
        if (lo <= previous || hi < lo) throw std::runtime_error("invalid interval");
        unsigned longest=0, full=0;
        uint64_t witness=lo;
        for (uint64_t x=lo; x<=hi; ++x) {
            auto t=follow(x,485);
            if (t.steps>longest) { longest=t.steps; witness=x; }
            if (t.end>2) {
                survivors << x << '\t' << t.end << '\t' << t.odds << '\n';
                ++full;
            }
        }
        previous=hi;
        total+=hi-lo+1;
        survivors.flush();
        progress << lo << '\t' << hi << '\t' << (hi-lo+1) << '\t' << full << '\t' << longest << '\t' << witness << std::endl;
    }
    if (!std::cin.eof() || total != 6137423) throw std::runtime_error("incomplete domain");
    std::cout << "Primary replay completed " << total << " starts\n";
}
