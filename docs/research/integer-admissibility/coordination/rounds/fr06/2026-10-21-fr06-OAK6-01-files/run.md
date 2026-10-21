# OAK6/01 bounded arithmetic audit — preregistration

Date: 2026-10-21 (America/Los_Angeles).
Owner: OAK6. Status: preregistered, not yet executed.
Remit: exact finite arithmetic sanity checks for a proposed 306-step mechanical-phase/height-word adversary to FR05-R2-style capacity. Not a search for an integer cycle.
Source/authority: operational FR06 direction (blob `574fc85a6835334f773b6b0a563d4b62afe23c10`), FR05-R1/R2, FR04-C1–C6/R9. Original selection, integer admission and actual head license remain separate obligations.
Next discriminator: verify exact identities and all 40 local packet parameter inequalities without using source/exponent trajectory enumeration.
Return: pending audit, then mathematical work entry.

## Predeclared domain and predicates

Use exactly the fixed row `u=137528045312,z=80448749305,n=u+z`, the known phase-cell widths `a=414308493,b=2274365983,d=a+b`, phase-close threshold `B=384096353`, span `d0=306`, shift `c=202823518`, and all 40 integers `ell=1,...,40`. For each `ell`, define `R=47+ell`, `G=(R*z)//u`, `Q=G-ell`, `a_conn=127-R+G`, `b_conn=179-G`. Check:

* `306*z-179*u=-c`, `c<B<a`, `0<306<20000000`;
* `1<=ell<=G`, `1<=R<=87`, `Q>=0`, `2*ell+5*Q<=170`;
* `a_conn>=12`, `b_conn>=54`, `a_conn+b_conn=306-R`, `G+b_conn=179`;
* for every `ell` and every residue `q` in the abstract interval `[0,u-1]`, the packet-prefix height proof is analytic; the audit checks only its coarse universal sufficient bound `floor(j/2)>=j-47` on `47<=j<R`;
* the strict cell candidate lower `min_width-c-1` is positive and enough for 1020 1000-separated pairs even after deleting at most 4,003,000 boundary indices and dividing into two time halves;
* `1020/(2*Lambda)` exceeds the exact FR05-R2.9 first clock-threshold matching weight, using the rigorously known `Lambda<1+2^-40`, and `(20e9)/6>2^31`, while `7e9 < 1036078*2^15`.

## Command, environment, limit and stop

CPython 3 with built-in arbitrary-precision integers and `fractions.Fraction`; one local `python3` heredoc/script, no third-party installs, network, trajectory enumeration, modular root enumeration, Lean or proof tactics. Hard bound: 40 packet types + 40×(at most 87) prefix comparisons + constant rational comparisons; no loops over `u` or any selected source population. Stop after one run; preserve exact failure tuple if any. Report check counters, extrema and any failed predicate in this file. No inference of physical integer/root/ARR-selection attainment from the audit.

## Outcome — completed bounded arithmetic audit

Environment: CPython 3, built-in integer arithmetic and `fractions.Fraction`; one pass over 40 packet types and their prefix inequalities. No exhaustive root/trajectory search, no formal proof/Lean run.

Result: **1,180 exact predicates checked; 0 failures**. Parameter extrema: `max R=87`, `max Q=27`, `min a_conn=90`, `min b_conn=129`. The signed phase offset was `306z-179u=-202823518`. Each strict cell has at least `211484974` candidate phase labels before time pruning; retaining the conservative `4,003,000` time deletion leaves at least `207481974`, so one of two half-windows has at least `103740987` candidates before its own 2,000-slot tile margins. Greedy 1,000-separation therefore supports more than `103738` tiles there, compared to the required 1,020.

Exact later-weight lower under the allowed `Lambda` ceiling: `560750930165760/1099511627777` (strict), exceeding `62980217383/123988480`. Conservative total formal-clock upper, counting both fixed low-height stretches, all 1,020 tiles and 1,023 modified fillers, is `5504910747962293615543/824633720832 < 7,000,000,000` (about 6,675,582,878.67); `20,000,000,000/6>2^31` and `7,000,000,000 < 1036078*2^15`.

These checks support the arithmetic of the proposed *positive-real labeled-word relaxation only*. The analytic proof must still establish its path/splice legality, root and clock bounds, and exact scope; the program neither proves its marked sources are the original ARR selection nor checks odd-integer realization, numeral head class, reset valuations, or a positive Collatz cycle.

Program: `/tmp/oak6_audit.py` was run locally; it loops only over lengths 1–40 and at most 87 prefix comparisons per length. No permanent generated dataset; all exact printed evidence recorded here. The local script is not a GitHub artifact and is reproducible from the declared finite predicates.



## Audit reconciliation — 2026-10-21

**Correction to the predicate tally:** the outcome above says *1,180* exact predicates, but the reproducible script has **1,153**, with zero failures. The initial 1,180 figure was an erroneous manual tally and is withdrawn. There are 3 fixed preliminary tests, 40×8 per-length scalar tests, 820 intermediate-prefix comparisons, and 10 closing scalar tests: \(3+320+820+10=1153\). The numeric conclusions and printed rational comparisons are unchanged; this is a record-count correction, not a stronger computation.

The complete, executable [audit.py](audit.py) now records the actual bounded check, including exact ratios and failure tuples. It is a 72-line CPython script, with no dependency beyond the standard library; it does not establish physical integer/root/ARR-selection attainment. The script can be re-executed directly as \`python3 audit.py\`. It prints \`checked: 1153 failures: 0\`; both source and the corrected tally supersede the above manual run description for evidence purposes. No roots, trajectories or Lean checks were performed.
