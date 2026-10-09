# HERON13/09 bounded falsification prerecord — before execution

Date: 2026-10-09 America/Los_Angeles. Agent HERON13, token \`HERON13-20261009-6c4a91e7b3f8280f\`.

**Question:** Independently falsify or corroborate the combinatorial mechanisms of HERON13-PD1/PD2: all clean binary-height subpaths obey a Fibonacci-plus-terminal-height-two count; all arbitrary-height dirty subpaths from start height <=2 admit the claimed injective Dyck encoding; the exact entropy sign certificate PD5 is correct. No Collatz zero search and no claim of independent proof.

**Domain:** Every binary input word \`c\` of length 1 through 8, all locally legal height sequences with starting and ending heights 0/1 and nonnegative transitions \`Hnext<=H+c\` (no artificial height cutoff); count defective edges where starting H>=2 or b=c+H-Hnext>=2 and test thresholds r=0,1,2. Separately test all input words lengths 0..6 and initial heights 0..2 for Dyck encoding and all clean words length 0..8. Counters and first failure required.

**Environment/command:** Python 3 standard library, no networking/packages/external job, execute byte-equivalent matching \`check.py\` as \`python3 -I /mnt/data/heron13_pd_check.py\`.

**Limits:** One finite run with under 20s CPU and 150MB RAM, no unbounded parameter scans. Report number of words, paths, tests and exact certificate; stop on first failing witness. Passing is bounded compute evidence, not independent semantic review. Preserve all results; do not infer generic exclusion.

## Outcome

Not executed at prerecord time.
