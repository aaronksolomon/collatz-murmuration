# FIR5/11 — preregistered short-selected-prefix three-observation calibration

**Author:** FIR5, 2026-10-18 America/Los_Angeles. **Status at creation:** preregistered before any FIR5/11 finite executable candidate test. **Remit:** investigate CPR1/08's partial-record variable-start objection beyond MAPLE-M16's unselected reset, not to infer FR05 exclusion.

## Frozen domain and execution plan

Fix the adopted FR04 row \((u,z)=(137528045312,80448749305)\), local absolute index \(s=u/2\), canonical initial height \(h_s=3\), and a *true local* reset packet with 30 consecutive exponent-one edges, then \(e_{s+30}=2\), \(e_{s+31}=1\) (hence a first following reset at \(s+31\), corresponding to local \(r=30,\ell=1,Q=0\)). For the exact integer source family
\[
X_s(t)=2^{31}(5+8t)-1,\quad 0\le t\le255,\quad t\in\mathbb Z,
\]
run the actual accelerated positive-odd Collatz map for exactly **35 outgoing edges** per \(t\). Check the frozen 30,2,1 prefix; retain only candidates with \(3\nmid X_s(t)\), so a positive odd incoming predecessor with exponent two or three exists, and with nonnegative canonical heights under \(B_s=s+\lfloor sz/u\rfloor-3\) on the entire incoming-one/outgoing-35 local path.

For every retained candidate record, set the three further observations to the **exact** valuations \((e_{s+32},e_{s+33},e_{s+34})\). Compare exact target triples from \(\{1,2,3,4\}^3\) only. For each contiguous integer \(t\)-window \([a,a+5]\subseteq[0,255]\), test if all three two-observation conjunctions are nonempty among the **same** retained records but the three-observation conjunction is empty. Return at most the lexicographically first such window/target after first minimizing the three selected witness indices' diameter; if no result, retain full null and do not increase the bounds automatically. Also check the exact source/word calculations of reported witnesses independently by algebra in the work file.

A "successful" result is a **finite local partial-observation counterconfiguration** only. It will not prove one actual FR04 root/head attaches these source integers, nor original ARR selection, H8, 27–44 coverage, any target-scale matching or an occupied-capacity upper. It is useful only if a separate analytic construction places the *entire six-point t-window* inside one genuine-scale root-clock strip **without an artificially narrower numerical source cut** and preserves the incoming reset marker and physical floor.

**Resources:** Python 3 standard library, at most 256 initial integers, 35 accelerated steps each, at most 250 windows and 64 triples per window; exact Python integer arithmetic; no full-cycle enumeration, external jobs, Lean/Lake or repeated enlargement. Runtime environment the ChatGPT container's local Python interpreter (or equivalent). **Fixed successor:** if no candidate, return scoped finite limitation and pivot to analytic root–code attachment; if candidate, prove exact integer valuations, prefix/canonical gate, root-clock embedding and identify the earliest missing genuine FR04 gate. No theorem follows from counts alone.

## Execution outcome

To be appended only after the bounded run.
