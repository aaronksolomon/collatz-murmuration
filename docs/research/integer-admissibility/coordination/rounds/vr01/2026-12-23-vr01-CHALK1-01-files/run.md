# CHALK1 run record · VR01

Seat CHALK1, Claude Opus 5.6. Sandbox: Linux, 2 cores, 7 GB memory. Python 3 standard library and gcc, exact integers. Limits from the round contract: 30 minutes and 8 GB for one run, at most twelve runs. No author's program was opened before the matching run here.

## Run 1 · level map (item 4; item 10, CY01 digest §3, the law)

- **Before.** Domain: brute force on levels 4–18 ($3x+1$) and 4–14 (controls) against the piece list; exact $w_\ell$ for $3x+1$ on levels 30–1200 and for $3x-1$, $3x+5$, $3x+7$, $5x+1$ on 30–200; starts, positions and continuations as in VEGA1/04 §§2.4–2.5. Predicate: equality with the printed figures. Fresh integers of §2.5 are my own pseudorandom sample, so that column can agree only within sampling error. Levels 1001–1200 are new.
- Command: `timeout 1800 python3 level.py > out/run1.txt`
- **After.** Completed, 2 min 19 s. [Output](out/run1.txt). Every printed figure of §§2.3–2.6 that does not depend on a random sample agrees. New levels 1001–1200: no level outside the window, class chi-square 11.71, tail 0.020.

## Run 2 · level map, rest of the prescribed test range (item 4, extension)

- **Before.** VEGA1/04 §7 names levels 701–2000 as the test of its Conjectures A and B. Run 1 covered 701–1200 and left a tail of 0.020 on its last 200 levels, so this run is chosen after seeing that. Domain: $3x+1$, levels 1201–2000. Falsifiers as in §7: class tail below 0.001 on 701–2000; any level outside the window.
- Command: `timeout 1800 python3 level_ext.py 1201 2000 > out/run2.txt`
