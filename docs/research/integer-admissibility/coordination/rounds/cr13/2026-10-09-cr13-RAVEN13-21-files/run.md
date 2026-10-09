# RAVEN13/21 bounded experiment prerecord

2026-10-09 America/Los_Angeles. Agent RAVEN13, continuing claim token RAVEN13-6e451a807fb2e3c4195d9ad602e6c2a1.

Scientific test: enumerate binary exponent words of length s=1..14; for each compute exact past-word residue r_s = (2^-sum(e)) * rho(e) mod 3^s. Retain windows where the least nonnegative residue is odd. Build directed de Bruijn graph with length-(s-1) vertices. Check whether there is a directed nonconstant cycle; this tests a proposed word-only parity PIN1 obstruction, without phase physical caps or integer cycle existence. Stop if the first witness appears; preserve its letters and the complete lower-s census. Distinguish finite evidence from a universal theorem.

Scope: at most 2^14 words per s; Python 3 standard library; 45 second runtime limit, deterministic exact arithmetic, no network or installations. Command: python3 raven13_pin_graph.py. Store script and result alongside this prerecord, then a mathematical work interpretation. No actual cycles assumed or sought.