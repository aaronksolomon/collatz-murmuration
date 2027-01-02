// Exact band census. The input at time zero counts.
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <utility>

using Z = std::int64_t;
using Wide = __int128_t;

Wide sq(Z n) { return Wide(n) * n; }
bool nonnegative(Z a, Z b) {  // a + b sqrt(2)
    if (a >= 0 && b >= 0) return true;
    if (a < 0 && b < 0) return false;
    return a >= 0 ? sq(a) >= 2*sq(b) : 2*sq(b) >= sq(a);
}

int tower_ceil(int n, Z left = 1, Z right = 1) {
    // Least j >= 0 with left * (1+sqrt(2))^j >= right * sqrt(2)^n.
    Z c = (n % 2 ? 0 : right << (n/2));
    Z d = (n % 2 ? right << (n/2) : 0);
    Z a = left, b = 0;
    for (int j = 0; ; ++j) {
        if (nonnegative(a-c, b-d)) return j;
        Z next = a + 2*b;
        b += a;
        a = next;
    }
}
int integer_ceil(int n) {
    Z p = 1;
    int j = 0;
    while (p < (Z(1) << n)) { p *= 5; ++j; }
    return j;
}

struct Scan {
    Z count = 0, ties = 0, a = 0, b = 0, repeats = 0, close_edge = 0;
    int best = -1;
    void record(Z u, Z v, int visits) {
        ++count;
        if (visits > best) { best = visits; a = u; b = v; ties = 0; }
        if (visits == best) ++ties;
    }
};

void output(std::ostream& out, const char* label, int n, const Scan& z, int lo, int hi) {
    out << label << ',' << n << ',' << z.count << ',' << z.best << ',' << z.ties
        << ',' << z.a << ',' << z.b << ',' << z.repeats << ',' << z.close_edge
        << ',' << lo << ',' << hi << std::endl;
}

int main() {
    std::ofstream out("working_data/bands.csv");
    out.exceptions(std::ios::badbit | std::ios::failbit);
    out << "system,n,starts,maximum,ties,witness_a,witness_b,returning_starts,edge,lower,upper"
        << std::endl;
    for (int n = 1; n <= 24; ++n) {
        if (n > 16 && n != 20 && n != 24) continue;
        const Z X = Z(1) << n;
        Scan tower, integers;
        // The conjugate strip forces (X-1)/2 <= a < X+1 and b one of
        // the two nearest integers surrounding a / sqrt(2).
        Z floor_b = 0;
        for (Z a = X/2; a <= X; ++a) {
            while (2*sq(floor_b+1) <= sq(a)) ++floor_b;
            if ((a & 262143) == 0)
                std::cout << "tower " << n << " a " << a << " starts " << tower.count << std::endl;
            for (Z b = floor_b; b <= floor_b + 1; ++b) {
                if (sq(a+1) < 2*sq(b) || 2*sq(a) > sq(2*b+1)) continue;
                if (!nonnegative(a-X,b) || nonnegative(a-2*X,b)) continue;
                tower.close_edge += nonnegative(a-2*X+1,b);
                Z u = a, v = b;
                int hits = 0;
                bool seen = false;
                for (int i = 0; i < n; ++i) {
                    seen |= (i > 0 && u == a && v == b);
                    hits += nonnegative(u-X,v) && !nonnegative(u-2*X,v);
                    const Z r = u % 2;
                    const Z w = v + r*u;
                    v = (u+r)/2 + r*v;
                    u = w;
                }
                tower.repeats += seen;
                tower.record(a,b,hits);
            }
        }
        output(out,"tower",n,tower,n < 7 ? 1 : 2*tower_ceil(n-6,6,5)-1,
               2*tower_ceil(n)+1);
        for (Z seed = X; seed < 2*X; ++seed) {
            if ((seed & 1048575) == 0)
                std::cout << "integer " << n << " seed " << seed << std::endl;
            int hits = 0;
            Z u = seed;
            bool seen = false;
            for (int i = 0; i < n; ++i) {
                seen |= (i > 0 && u == seed);
                hits += X <= u && u < 2*X;
                u = (u % 2 ? 5*u+1 : u)/2;
            }
            integers.repeats += seen;
            integers.record(seed,0,hits);
        }
        output(out,"integer",n,integers,integer_ceil(n-1),integer_ceil(n));
        std::cout << "completed " << n << " maxima " << tower.best << ' '
                  << integers.best << std::endl;
    }
    return 0;
}
