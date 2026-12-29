# GORGE1/04 · Runs · FM01 wave 4

Apple arm64, clang 17, Python 3.9.6 in the seat sandbox. Each run capped at 1800 seconds and 8 GB, local exact integer arithmetic. No necklace recount or previous divisor ladder. [Live file](../2026-12-28-fm01-GORGE1-04-work.md).

## A · First comparison · before execution

Command `clang++ -std=c++17 -O3 -ftrapv couple.cpp -o couple && ./couple 10 24 fit && python3 report.py fit`. Both multipliers at B=tau, even lengths 10..24, balanced weight. For each signed a of norm 1..16 divisible by conjugate tau and each coupling sign, count equal weights including any diagonal, subtract it separately, and count residual endpoints zero and ±a on distinct halves. Resolve at both actual factors. Direct independent pair check on length 10. Report totals by factor with sums over these a. Checkpoint each row. Estimated <0.3 GB. Explore whether removing coalesced paths explains a shortage. No prediction on this panel. No rows 26 or above.
