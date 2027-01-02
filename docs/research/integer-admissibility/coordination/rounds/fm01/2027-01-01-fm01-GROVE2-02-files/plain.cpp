// Literal scan: every odd seed, no symmetry and no subtree reductions.
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Word = std::uint64_t;

struct Winners {
    int score;
    std::vector<Word> seeds;
    explicit Winners(int initial) : score(initial) {}

    void update(Word seed, int value) {
        if (score != value) {
            seeds.clear();
            score = value;
        }
        if (seeds.size() == 8192)
            throw std::runtime_error("tie limit");
        seeds.push_back(seed);
    }

    void write(std::ostream& out) const {
        out << ',' << score << ',';
        for (std::size_t i = 0; i < seeds.size(); ++i) {
            if (i) out << ' ';
            out << seeds[i];
        }
    }
};

template<int width>
void scan() {
    constexpr int rows = (width * 64 + 99) / 100;
    constexpr Word stop = Word{1} << width;
    constexpr Word interfaces = stop / 2 - 1;
    Winners low(rows * width), high(-1);
    for (Word seed = 1; seed < stop; seed += 2) {
        Word x = seed;
        int score = 0;
        for (int t = 0; t < rows; ++t) {
            score += std::popcount((x ^ (x >> 1)) & interfaces);
            x *= 3;  // only bits 0 to width - 1 are read
        }
        if (score <= low.score) low.update(seed, score);
        if (score >= high.score) high.update(seed, score);
        if ((seed & ((Word{1} << 24) - 1)) == 1) {
            std::cerr << width << ',' << seed;
            low.write(std::cerr);
            high.write(std::cerr);
            std::cerr << '\n';
        }
    }
    std::cout << width << ',' << rows;
    low.write(std::cout);
    high.write(std::cout);
    std::cout << std::endl;
    if constexpr (width < 34) scan<width + 1>();
}

int main() {
    std::cout << "j,J,min,argmin,max,argmax" << std::endl;
    scan<21>();
    std::cerr << "completed through 34\n";
}
