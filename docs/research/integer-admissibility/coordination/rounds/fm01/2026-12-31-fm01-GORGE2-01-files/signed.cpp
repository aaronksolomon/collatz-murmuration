#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using Mass = std::int64_t;
constexpr Mass D = Mass(1) << 60;
constexpr int H = 13, Z = 131072, W = 2*Z+1, N = (H+1)*W;
constexpr int A = 1100000;
int power[H+2] = {1};

int index_of(int g, int z) {
    int sign = 1;
    if (g < 0 || (g == 0 && z < 0)) {
        g = -g;
        z = -z;
        sign = -1;
    }
    assert(g <= H+1 && std::abs(z) <= A);
    int tag = (g <= H && std::abs(z) <= Z) ?
        g*W+z+Z : N+g*(2*A+1)+z+A;
    return sign*(1+tag);
}

Mass norm(const std::vector<Mass>& a) {
    Mass t = 0;
    for (auto v : a) t += std::abs(v);
    return t;
}

Mass direct(int n) {
    Mass score = 0;
    for (int i = 0; i < (1<<n); ++i) {
        int x = i, y = i+1, g = 0;
        for (int j = 0; j < n; ++j) {
            g += (y&1)-(x&1);
            x = (x&1) ? (3*x+1)/2 : x/2;
            y = (y&1) ? (3*y+1)/2 : y/2;
            if (g == 0 && std::abs(x-y) <= 1) {
                score += y-x;
                break;
            }
        }
    }
    return score*(D>>n);
}

int main() {
    for (int j=1; j<=H+1; ++j) power[j] = 3*power[j-1];
    std::vector<std::array<int,2>> next(N);
    for (int g=0; g<=H; ++g) for (int z=(g ? -Z : 0); z<=Z; ++z) {
        for (int e=0; e<2; ++e) {
            int f = (z+e+2*Z)%2, h = g+f-e;
            int r = power[std::max(e-g,f)]*z
                  + power[std::max(0,-h)]*f-power[std::max(0,h)]*e;
            assert(r%2 == 0);
            next[index_of(g,z)-1][e] = index_of(h,r/2);
        }
    }
    std::vector<Mass> v(N), w(N), out((H+2)*(2*A+1));
    const int one = index_of(0,1)-1, zero = index_of(0,0)-1;
    v[one] = D;
    Mass lost = 0, score = 0, sent = 0;
    std::cout << "n,score,lost,inside,exit_net,exit_gross,bound" << std::endl;
    for (int n=1; n<=1024; ++n) {
        std::fill(w.begin(),w.end(),0);
        for (int i=0; i<N; ++i) if (v[i]) {
            Mass half = v[i]/2;
            lost += std::abs(v[i]%2);
            for (int link : next[i]) {
                assert(link);
                Mass x = link>0 ? half : -half;
                int k = std::abs(link)-1;
                if (k < N) w[k] += x;
                else {
                    out[k-N] += x;
                    sent += std::abs(x);
                }
            }
        }
        score += w[one];
        w[one] = w[zero] = 0;
        v.swap(w);
        if (n<=12) assert(score == direct(n) && sent == 0 && lost == 0);
        if (n==12 || n%64==0) {
            Mass inside = norm(v), outside = norm(out);
            assert(std::abs(score)+inside+sent+lost <= D && outside <= sent);
            std::cout << n << ',' << score << ',' << lost << ',' << inside << ','
                      << outside << ',' << sent << ',' << inside+outside+lost
                      << std::endl;
        }
    }
}
