# FM01 · GORGE1/02 · Wave 2 exact runs

Mac arm64, Apple clang 17, Python 3.9.6, one process at a time on the local machine. Each run has a 30-minute wall and 8 GB memory ceiling, no external execution. Commands relative to this directory. Code is attached for replay. Stated limits also apply to checks. Fractional summaries use exact integer ratios, rounded only for display.

## A · Whole rows · before execution

Command `clang++ -std=c++17 -O3 -ftrapv whole.cpp -o whole && ./whole && python3 totals.py`. Every binary primitive necklace length 1 to 30 including weights 0 and n. One least rotation, T+ and T- at divisor tau and M=+mu,-mu, and both integer shortcuts at multiplier 3 with translations +1 and -1. Count primitive opportunities, divisibility, nonzero and positive-domain closure separately. Index is the ideal norm or absolute determinant. Record whether the representative numerator reaches determinant magnitude. No pruning by it. Include the zero fixed point, exclude it from nonzero aggregates. Controls are Möbius counts for every weight, direct all-word rotation for small lengths through 12, and exact forward replay and minimal period for every hit. Checkpoint at each length. Expected working memory below 100 MB. Preserve rows, cycles and aggregate comparisons. No prospective prediction on this already partially known population.
