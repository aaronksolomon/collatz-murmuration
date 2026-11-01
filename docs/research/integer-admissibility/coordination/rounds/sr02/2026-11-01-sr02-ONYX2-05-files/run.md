# ONYX2/05 — preregistration: connected general-terminal closest-point rule

Date: 2026-11-01 America/Los_Angeles. Owner ONYX2. State at registration: **NOT RUN**. Authority: actual invocation under SR02 direction03. This checks the specific parameterized construction in ONYX2/05, not an ambient-root census, unit-miss catalogue, new row search or extension of any censored prior trajectory.

## Exact discriminator and fixed inputs

Does the five-candidate reduction reproduce the true closest point of every supplied native descent–rise–descent core, and, under X>2M, of its entire future? Is the terminal-future height guard necessary on an explicitly supplied control?

Terminals t in {5,7,11}; odd-rise lengths b in {1,2,3,4}; initial even counts a in {0,1,3}. For each (t,b), let P=2*3^(b-1), and find the least positive c0<=P with t*2^c0+1 divisible by 3^b. Use exactly c=c0 and c=c0+P. This specifies 3*4*3*2=72 parameter cases; do not add cases, replace null controls, optimize scores, or increase b on failure.

For each case put q=(t*2^c+1)/3^b, V=2^b*q-1, X=2^a*V, and N=a+b+c. Execute the actual shortcut map; verify every parity of 0^a 1^b 0^c and every displayed formula, exact endpoint t, peak and core minimum. Enumerate the three monotone formula lists and retain only the at-most-five bracketing candidates from the proof. Compare their earliest minimizing pair with the brute complete-core minimum for ALL cases.

First exhaust each terminal's actual future to a repeated state, preserving the repeated endpoint, and let M be the maximum of those three certified futures. For each constructed X, independently run the actual map to its first repeat, retaining every state. For cases X>2M, compare the candidate pair with the true all-time pair; verify positive error, exact whole peak max(X,t*2^c,M_t), and the conservative integer form k_star<=floor((8b+9)/5), following from k_star<(log_2 3)b+2 and log_2 3<8/5. Record the actual minimum through the closest time separately from the later all-time minimum.

For unguarded cases, still record the complete future but do not impose the guarded global theorem. In particular (t,b,c,a)=(7,1,1,0) gives X=9 and is a prescribed guard-failure control: the core's closest error is 2, but its later path has error 1. This is a known small calibration, not a newly discovered unit miss or a main research deliverable.

Verify the exact core correction product, multiplying (3x+1)/(3x) only at actual odd sources, equals 1+(3^b-2^b)/(3^b*V). Check the adopted fixed-row scalar 1000*2^10456>1001*3^6597, plus 2^6597>2000, by exact integers. These fixed scalar checks do not verify the all-word analytic implication independently.

## Command and ceilings

`python -S -u check_terminal_class.py`

Standard library only, no installation, network, external job or formal checker. Limits: 72 parameter cases, at most240 modular exponent trials, 400 native updates per orbit, 30,000 total native updates including the three terminal traces, 256 bits per trajectory state, 30 seconds wall time, 256 MiB address space where supported. Evidence <=5 MiB. The fixed-row power comparison is explicitly exempt from the 256-bit *trajectory-state* limit; its integers have fewer than11,000 bits.

Preserve code and SHA-256, flushed JSONL progress, every full native path, exact parameter values/candidate pairs/minimizers, source counts to the closest point, signed residual, peak and its earliest time, core and all-time minima, guard classification, scalar flags and a compact JSON receipt with environment and counters. Floating logs are unnecessary for any acceptance test.

## Failure, censoring and scope

A native mismatch, candidate-rule mismatch on a guarded case, overflow/state bound, unavailable terminal cycle, or resource limit stops the affected assertion and records the exact failed input/partial output. If an orbit hits a cap, mark it CENSORED and make no all-time claim. Do not extend limits or search a replacement. Unexpected equality to the original X is EXACT RETURN and must be retained, not omitted from a denominator or log calculation.

PASS establishes only these supplied finite controls. The complete-family proof, external short-horizon license and new source assembly still need noncoauthor semantic review; author replay is not that review. Existing evidence and frozen prior returns remain unchanged.
