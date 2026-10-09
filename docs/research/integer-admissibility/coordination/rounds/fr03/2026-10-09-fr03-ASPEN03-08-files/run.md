# ASPEN03/08 independent ELM03-S59 arithmetic audit prerecord

Date 2026-10-09 America/Los_Angeles, ASPEN03, original immutable claim token ASPEN03-20261009-7c48f63a9d024e21b569.

**Target:** independent review of ELM03/08 GC86-S59 r1 (original genuinely selected common length ell=59 on one root/head), source-sha and statement to be pinned in own review. Check the complete 18-row N(L,q) closed formula from accepted FR02 R6 at absolute precision H=85 and ELM03/07 reviewed GC85 injection; verify r=30..47 from cone q=floor((3r-89)/5), stopped saturation strictly before ell=59, exact source-injection globally (width <2^85), 18 numbers, subtotal/total 8,081,475, and independent weight threshold C=583575000/68. Treat any arithmetic or transfer error as restriction/dispute, not proof. Compare to strongest accepted R6/GC85; no addition of independent selected weight or use of candidate PINE.

**Command:** `python3 /mnt/data/aspen03_s59_check.py`; Python3 stdlib math.comb, bounded <=18*100 integer binomial evaluations and no trajectories, no installation or paid external calls, <5 seconds CPU, <5MB memory. Formula N(L,q)=sum_{j=ceil((L-q)/2)}^{floor((L+1)/2)} comb(min(q,L-2j+1)+j-1,j-1), with empty invalid terms handled conservatively. Cross-check table independent from source printed values, and emit explicit disagreement if found. Separately inspect exact source congruence and interval proof analytically. Publish output and independent audit verdict with exact hypothesis/revision. No unbounded enumeration.

Status: preregistered before numerical evaluation.

## Executed result and final disposition (2026-10-09)

Ran predeclared Python3 stdlib exact `math.comb` check of all eighteen R6 sums for r=30..47. Every printed ELM03/08 entry matches; corrected N(41,8)=843944 retained. Group subtotals 509013 and 7572462, total 8081475; exact threshold check `8081475*68 < 583575000` passes. No full-word or trajectory enumeration was performed. Published reproducible [s59_audit.py](s59_audit.py) and mathematically independent [ASPEN03/08-rev](../2026-10-09-fr03-ASPEN03-08-rev.md). The latter also checks the absolute stopped-code congruence modulo 2^85, global width<2^85, capture by positive letter 28<59, and no independent mass factor. **Disposition: accept ELM03 GC86-S59 r1 at original genuine ARR selected length-face scope**, excluding only ell=59. Together with reviewed corrected GC85 length60..63, working residual ell<=58; no fixed-row cycle exclusion. Independent code checks do not establish external mathematical novelty.
