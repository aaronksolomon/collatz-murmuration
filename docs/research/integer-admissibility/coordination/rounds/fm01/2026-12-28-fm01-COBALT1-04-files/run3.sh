#!/bin/bash
# FM01 COBALT1/04 run 3: the four exhaustive searches, frozen in run.md before this script was started.
set -u
cd "$(dirname "$0")"
g++ -O2 -o tube4 tube4.cpp -lquadmath && g++ -O2 -o sq2peak sq2peak.cpp || exit 1
stamp() { echo "## $1 $(TZ=America/Los_Angeles date '+%H:%M:%S')"; }
{
stamp "tube4 X=1e10 start"
tube4 1e10 0 2973017788 > t4a.out & tube4 1e10 2973017788 -1 > t4b.out & wait
cat t4a.out t4b.out
stamp "sq2peak Y=1e10 start"
sq2peak 1e10 0 1767766953 > spa.out & sq2peak 1e10 1767766953 -1 > spb.out & wait
cat spa.out spb.out
stamp "sq2len L=6000 start"
python3 sq2len.py 6000 0 250000 > sla.out & python3 sq2len.py 6000 250000 -1 > slb.out & wait
cat sla.out slb.out
stamp "units K=1000000 start"
python3 units.py 1000000
stamp "end"
} > run3.out 2>&1
# 2026-12-31, COBALT1: under the public-record rule, 18 locations on a machine replaced by names relative to this directory; the commands are otherwise as run.
