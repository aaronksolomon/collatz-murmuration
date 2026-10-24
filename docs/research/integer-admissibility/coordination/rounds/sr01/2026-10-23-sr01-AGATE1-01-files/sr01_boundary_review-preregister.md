# Independent boundary-delta verification plan

Review only AGATE1/01 Entry4, the analytic appendix proposed in parent task, and saved boundary_compare.py outputs. Independently recompute each test on the192 saved traces through the same66 boundaries. No new trajectory generation, word enumeration or larger domain. Verify incoming exponent residue table, exact endpoint hulls, finite comparison summaries, guards and baseline provenance. Python standard library; at most30 seconds; stream progress every16 records. Preserve verifier, report and receipt under /tmp/sr01_boundary_* distinct from earlier review.

Before the additional fixture check: audit the explicitly supplied ten-step
tail 3440,...,91 by checking the listed recurrence equalities, its three odd
positions, exact numerator 304, and overlapping exponent bands. This is a
fixed supplied witness validation, not a trajectory or word search. No claim
is made that it joins the actual 55-step trajectory prefix from 91.
