// Exact finite certificate for the common 48-bit reference head.
// Build: g++ -O3 -std=c++17 verify_head48.cpp -o verify_head48
// Run:   ./verify_head48         (direct iteration from every root)
//        ./verify_head48 affine  (independent reference-head initialization)
// No external libraries, floating-point arithmetic, or convergence assumptions.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
using UInt = __uint128_t;

std::string decimal(UInt x) {
    std::string s;
    do { s.push_back(char('0' + unsigned(x % 10))); x /= 10; } while (x);
    std::reverse(s.begin(), s.end());
    return s;
}

int main(int argc, char** argv) {
    try {
        const bool affine = argc == 2 && std::string(argv[1]) == "affine";
        if (argc > 2 || (argc == 2 && !affine)) {
            std::cerr << "Usage: verify_head48 [affine]\n";
            return 2;
        }
        const UInt entrance = UInt(71106568281083ULL);
        const UInt modulus = UInt(1) << 48;
        const UInt root_cap = UInt(1) << 75;
        const std::uint64_t count = std::uint64_t(1) << 27;
        const UInt umax = ~UInt(0);
        if (!(0 < entrance && entrance < modulus) ||
            7153 * entrance + 1568693 != 1807 * modulus ||
            entrance + UInt(count - 1) * modulus >= root_cap ||
            entrance + UInt(count) * modulus <= root_cap)
            throw std::runtime_error("Incorrect root-class coverage");

        // Reference numerator after 48 steps is -3324010 / 7153.
        // The first 48 bits contain 31 ones and 3^31 = 617673396283947.
        const UInt power3 = UInt(617673396283947ULL);
        std::map<unsigned, std::uint64_t> histogram;
        unsigned maximum_depth = 0, worst_ones = 0;
        std::uint64_t worst_index = 0;
        UInt worst_root = 0, largest_state = 0;
        for (std::uint64_t i = 0; i < count; ++i) {
            const UInt x = entrance + UInt(i) * modulus;
            UInt state = x;
            unsigned depth = 0, ones = 0;
            int score = 0;
            if (affine) {
                const UInt coefficient = UInt(1807) + UInt(7153) * i;
                if (coefficient > umax / power3)
                    throw std::overflow_error("Affine multiplication overflow");
                const UInt numerator = power3 * coefficient - 3324010;
                if (numerator % 7153)
                    throw std::runtime_error("Nonintegral affine initialization");
                state = numerator / 7153;
                depth = 48; ones = 31; score = 47;
            }
            bool rejected = false;
            while (depth < 482) {
                largest_state = std::max(largest_state, state);
                const unsigned odd = unsigned(state & 1);
                ++depth; ones += odd;
                score += int(65 * odd) - 41;
                if (odd) {
                    if (state > (umax - 1) / 3)
                        throw std::overflow_error("Shortcut step overflow");
                    state = (3 * state + 1) / 2;
                } else state /= 2;
                if (score <= 0) { rejected = true; break; }
            }
            if (!rejected)
                throw std::runtime_error("Unrejected root: " + decimal(x));
            if (score != int(65 * ones) - int(41 * depth))
                throw std::runtime_error("Score inconsistency");
            ++histogram[depth];
            if (depth > maximum_depth) {
                maximum_depth = depth; worst_index = i;
                worst_root = x; worst_ones = ones;
            }
        }
        if (maximum_depth != 482 || worst_index != 24839804 || worst_ones != 304)
            throw std::runtime_error("Unexpected summary");
        std::uint64_t total = 0;
        for (const auto& item : histogram) total += item.second;
        if (total != count) throw std::runtime_error("Incomplete coverage");
        std::cout << "PASS\nmode=" << (affine ? "affine" : "direct")
                  << "\ncount=" << count << "\nmax_depth=" << maximum_depth
                  << "\nworst_index=" << worst_index << "\nworst_root="
                  << decimal(worst_root) << "\nworst_ones=" << worst_ones
                  << "\nlargest_state=" << decimal(largest_state) << "\n";
        std::cout << "histogram=";
        for (const auto& item : histogram)
            std::cout << item.first << ':' << item.second << ',';
        std::cout << '\n';
    } catch (const std::exception& e) {
        std::cerr << "FAIL: " << e.what() << '\n';
        return 1;
    }
}
