// GROVE2, independent finite check of the pointwise digit windows.
// A path in the search tree is a seed prefix. One word stores one column
// of the spacetime diagram, least significant bit at time zero.
#include <algorithm>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using Clock = std::chrono::steady_clock;

int direct(U seed, int j, int rows) {
    const U mask = (U{1} << j) - 1;
    int result = 0;
    for (int t = 0; t < rows; ++t) {
        const U x = seed & mask;
        result += std::popcount((x ^ (x << 1)) & (mask - 1));
        seed = x * 3;
    }
    return result;
}

void require(bool ok, const std::string& label, int j, int rows, U seed) {
    if (!ok) {
        std::cerr << "failure " << label << ' ' << j << ' ' << rows << ' ' << seed << '\n';
        throw std::runtime_error(label);
    }
}

void carry_checks() {
    U tests = 0;
    for (int j = 4; j <= 12; ++j) {
        const U size = U{1} << j;
        const int n = j - 1;
        for (U seed = 1; seed < size; seed += 2) {
            U x = seed;
            int total = 0;
            for (int rows = 1; rows <= 20; ++rows) {
                const int u = direct(x, j, 1);
                x = 3 * x % size;
                const int v = direct(x, j, 1);
                total += u;
                const int delta = 2 * rows * n - 3 * total;
                require(2 * u + v <= 2 * n + 1, "two rows", j, rows, seed);
                require(delta + rows + n >= 0, "ceiling", j, rows, seed);
                require(direct(7 * seed, j, rows) <= 6 * delta + 11 * rows + 8 * n,
                        "sevenfold", j, rows, seed);
                ++tests;
            }
        }
    }
    std::cerr << "carry checks " << tests << '\n';
}

struct Scores {
    int low = 1000000, high = -1;
    std::vector<U> minima, maxima;

    void record(U x, int t) {
        if (t < low) {
            low = t;
            minima.clear();
        }
        if (t > high) {
            high = t;
            maxima.clear();
        }
        if (t == low) minima.push_back(x);
        if (t == high) maxima.push_back(x);
        if (minima.size() > 8192 || maxima.size() > 8192)
            throw std::runtime_error("tie list capacity exceeded");
    }
};

std::string join(const std::vector<U>& v) {
    std::string out;
    for (U x : v) {
        if (!out.empty()) out += ' ';
        out += std::to_string(x);
    }
    return out;
}

struct Search {
    const int j, rows;
    const U size, mask;
    const Clock::time_point stop;
    int lower[64][64]{}, upper[64][64]{};
    U nodes = 0, cut = 0, leaves = 0;
    Scores scores;

    Search(int width, Clock::time_point deadline)
        : j(width), rows((16 * j + 24) / 25), size(U{1} << j),
          mask((U{1} << rows) - 1), stop(deadline) {
        U periodic = 0;
        for (int i = 0; i < j; i += 3) periodic |= U{1} << i;
        const int one = direct(1, j, rows), cycle = direct(periodic, j, rows);
        scores.low = std::min(one, cycle);
        scores.high = std::max(one, cycle);
        // h forced temporal flips in the next column imply at least
        // floor(h/2) of each digit. A column with b ones forces at
        // least b flips in its successor, so these ranges enclose it.
        for (int q = 1; q <= j; ++q) {
            for (int h = 0; h <= rows; ++h) {
                lower[q][h] = 1000000;
                for (int b = h / 2; b <= rows - h / 2; ++b) {
                    lower[q][h] = std::min(lower[q][h], b + lower[q - 1][b]);
                    upper[q][h] = std::max(upper[q][h], b + upper[q - 1][b]);
                }
            }
        }
    }

    bool checkpoint() const {
        std::cerr << "width " << j << " nodes " << nodes << " covered " << leaves + cut
                  << " min " << scores.low << ' ' << join(scores.minima)
                  << " max " << scores.high << ' ' << join(scores.maxima) << '\n';
        return Clock::now() < stop;
    }

    // z is bit i XOR bit i-1. d marks a temporal flip of bit i.
    // The current seed contains positions 0 to i inclusive.
    void visit(int i, U seed, U z, U d, int total) {
        if ((++nodes & ((U{1} << 21) - 1)) == 0 && !checkpoint())
            throw std::runtime_error("time limit, current width incomplete");
        const int q = j - 1 - i;
        if (!q) {
            scores.record(seed, total);
            ++leaves;
            return;
        }
        const U flips = z | d;
        const int h = std::popcount(flips);
        if (total + lower[q][h] > scores.low && total + upper[q][h] < scores.high) {
            cut += U{1} << q;
            return;
        }
        // Exclusive prefix XOR of the temporal flips of the next z.
        U next = flips << 1;
        next ^= next << 1;
        next ^= next << 2;
        next ^= next << 4;
        next ^= next << 8;
        next ^= next << 16;
        if (rows > 32) next ^= next << 32;
        next &= mask;
        const int weight = std::popcount(next);
        const U same = seed | ((seed & (U{1} << i)) << 1);
        const U new_d = z & ~d;
        visit(i + 1, same, next, new_d, total + weight);
        visit(i + 1, same ^ (U{1} << (i + 1)), mask ^ next, new_d, total + rows - weight);
    }

    void report() {
        if (!checkpoint()) throw std::runtime_error("time limit before next width");
        // Representatives are 1 mod 4. Their first change column is 1010...
        const U first = mask & 0x5555555555555555ULL;
        visit(1, 1, first, mask, std::popcount(first));
        require(cut + leaves == size / 4, "coverage", j, rows, 1);
        require(!scores.minima.empty() && !scores.maxima.empty(), "missing tie", j, rows, 1);

        // Negation complements all bits except the bottom bit.
        const int shift = rows % 2;
        Scores all;
        auto include = [&](U x, int score) {
            require(direct(x, j, rows) == score, "witness", j, rows, x);
            require(direct(size - x, j, rows) == score - shift, "opposite", j, rows, x);
            all.record(x, score);
            all.record(size - x, score - shift);
        };
        for (U x : scores.minima) include(x, scores.low);
        if (scores.low != scores.high)
            for (U x : scores.maxima) include(x, scores.high);
        std::sort(all.minima.begin(), all.minima.end());
        std::sort(all.maxima.begin(), all.maxima.end());
        if (j <= 20) {
            Scores slow;
            for (U x = 1; x < size; x += 2) slow.record(x, direct(x, j, rows));
            require(slow.low == all.low && slow.high == all.high &&
                    slow.minima == all.minima && slow.maxima == all.maxima,
                    "direct enumeration", j, rows, 1);
        }
        bool unit = false, narrow = false, broad = false;
        for (U x : all.minima) unit |= x == 1 || x == size - 1;
        for (U x : all.maxima) {
            const U r = (7 * x) % size;
            narrow |= r == 1 || r == size - 1;
            broad |= narrow || r == 3 || r == size - 3;
        }
        std::cout << j << ',' << rows << ',' << all.low << ',' << join(all.minima)
                  << ',' << all.high << ',' << join(all.maxima) << ',' << unit
                  << ',' << narrow << ',' << broad << ',' << nodes << ',' << leaves
                  << ',' << cut << ',' << size / 2 << std::endl;
    }
};

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    const int start = std::stoi(argv[1]), end = std::stoi(argv[2]), seconds = std::stoi(argv[3]);
    if (start < 8 || end > 60 || end < start || seconds < 1) return 2;
    const auto deadline = Clock::now() + std::chrono::seconds(seconds);
    carry_checks();
    std::cout << "j,J,min,argmin,max,argmax,unit,sevenths,one_or_three_sevenths,"
                 "nodes,scored_reps,pruned_reps,odd_seeds" << std::endl;
    for (int j = start; j <= end; ++j) Search(j, deadline).report();
    std::cerr << "completed " << start << " through " << end << '\n';
}
