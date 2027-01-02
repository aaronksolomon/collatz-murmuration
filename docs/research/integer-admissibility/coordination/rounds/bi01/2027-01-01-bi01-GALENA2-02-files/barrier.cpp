// Direct finite subsolutions for the two fair stopping payoffs.
// Keep both orders of the pair, including at a tie.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

namespace {
using Units = std::uint32_t;
constexpr Units one = 1000000000;
static_assert(UINT32_MAX >= 4000000000ULL);

struct Pay {
    Units hit;     // 1 at either sign
    Units tilt;    // 0, 1, 2 at +1, fusion, -1
};

Pay average(Pay a, Pay b) {
    return {(a.hit + b.hit) / 2, (a.tilt + b.tilt) / 2};
}

struct Least {
    Units value = 3 * one;
    int gap = 0;
    int offset = 0;

    void include(Units v, int g, int z) {
        if (v < value) {
            value = v;
            gap = g;
            offset = z;
        }
    }

    void print(const char* label, Units target) const {
        std::cout << label << ' ' << value << ' ' << gap << ' ' << offset
                  << " target " << target << " pass " << (value >= target) << std::endl;
    }
};

void check(int height, int radius, int layers, Pay boundary) {
    const int stride = 2 * radius + 1;
    const int outside = (2 * height + 1) * stride;
    const int middle = outside / 2;
    std::vector<Pay> lower(outside + 1), next(outside + 1);
    std::vector<std::array<int, 2>> children(outside);
    auto index = [=](int g, int z) {
        if (std::abs(g) > height || std::abs(z) > radius) return outside;
        return middle + g * stride + z;
    };
    std::vector<int> power(height + 2, 1);
    for (int k = 1; k <= height + 1; ++k) power[k] = 3 * power[k - 1];

    for (int pos = 0; pos < outside; ++pos) {
        const int g = pos / stride - height;
        const int z = pos % stride - radius;
        assert(index(g, z) == pos);
        for (int left : {0, 1}) {
            const int right = left ^ (std::abs(z) % 2);
            const int gap = g + right - left;
            const int factor = g > 0 ? right : g < 0 ? left : std::max(left, right);
            const int twice = (factor ? 3 : 1) * z
                + right * power[std::max(0, -gap)] - left * power[std::max(0, gap)];
            assert(twice % 2 == 0);
            children[pos][left] = index(gap, twice / 2);
        }
    }

    auto freeze = [&](std::vector<Pay>& f) {
        f[middle + 1] = {one, 0};
        f[middle] = {0, one};
        f[middle - 1] = {one, 2 * one};
        f[outside] = boundary;
    };
    freeze(lower);
    std::cout << "box " << height << ' ' << radius << " states " << outside << std::endl;
    for (int n = 1; n <= layers; ++n) {
        for (int j = 0; j < outside; ++j)
            next[j] = average(lower[children[j][0]], lower[children[j][1]]);
        const Pay first = next[middle + 1];
        if (n == 2) assert(first.hit == one / 4 && first.tilt == 0);
        if (n % 32 == 0 || n == layers)
            std::cout << n << ' ' << first.hit << ' ' << first.tilt << std::endl;
        freeze(next);
        lower.swap(next);
    }

    Least signs, weighted;
    int entries = 0;
    for (int j = 0; j < outside; ++j) {
        const int g = j / stride - height;
        const int z = j % stride - radius;
        const Pay now = lower[j];
        assert(now.hit <= one && now.tilt <= 2 * one);
        if (std::abs(j - middle) <= 1) continue;
        const Pay update = average(lower[children[j][0]], lower[children[j][1]]);
        assert(now.hit <= update.hit && now.tilt <= update.tilt);
        if (g != 0 && z % 3 == 0) continue;
        if (std::abs(g) == height || 2 * std::abs(z) + power[std::abs(g)] > radius) {
            signs.include(now.hit, g, z);
            weighted.include(now.tilt, g, z);
            ++entries;
        }
    }
    std::cout << "entries " << entries << std::endl;
    signs.print("sign", boundary.hit);
    weighted.print("weight", boundary.tilt);
}
}  // namespace

int main() {
    check(10, 8192, 640, {870000000, 880000000});
    check(13, 131072, 1600, {915000000, 900000000});
    std::cout << "complete" << std::endl;
}
