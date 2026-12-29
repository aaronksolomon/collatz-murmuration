#!/bin/bash
# FM01 COBALT1/04 run 3: the four exhaustive searches, frozen in run.md before this script was started.
set -u
cd "$(dirname "$0")"
g++ -O2 -o /tmp/tube4 tube4.cpp -lquadmath && g++ -O2 -o /tmp/sq2peak sq2peak.cpp || exit 1
stamp() { echo "## $1 $(TZ=America/Los_Angeles date '+%H:%M:%S')"; }
{
stamp "tube4 X=1e10 start"
/tmp/tube4 1e10 0 2973017788 > /tmp/t4a.out & /tmp/tube4 1e10 2973017788 -1 > /tmp/t4b.out & wait
cat /tmp/t4a.out /tmp/t4b.out
stamp "sq2peak Y=1e10 start"
/tmp/sq2peak 1e10 0 1767766953 > /tmp/spa.out & /tmp/sq2peak 1e10 1767766953 -1 > /tmp/spb.out & wait
cat /tmp/spa.out /tmp/spb.out
stamp "sq2len L=6000 start"
python3 sq2len.py 6000 0 250000 > /tmp/sla.out & python3 sq2len.py 6000 250000 -1 > /tmp/slb.out & wait
cat /tmp/sla.out /tmp/slb.out
stamp "units K=1000000 start"
python3 units.py 1000000
stamp "end"
} > run3.out 2>&1
