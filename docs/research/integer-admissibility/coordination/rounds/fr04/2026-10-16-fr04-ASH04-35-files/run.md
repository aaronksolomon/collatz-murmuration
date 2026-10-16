# ASH04 E1/35 fixed-fixture prerecord and execution boundary

Source baseline: fixed CPR1/14 witness Git blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`; new [E1 producer](e1_joint_probe.py), [tests](test_e1_joint_probe.py), [config](saved_config.json), [proposal](experiment-proposal.md).

Allowed in author scope: small **fixed correctness fixtures only**, already hand-checked 7 and 27 actual odd paths. Execution of whole saved CPR1/14 witness analysis and any empirical or adversarial root panel is assigned to Codex, after independent BIRCH review. This file records **no author executable test run**; Python3.12 tests need runtime reproduction. Numerical conclusions cannot be advertised as executed research results based on publication alone.

Use: `python3.12 -m unittest test_e1_joint_probe -v`, followed (if Codex approves and provides the tracked witness file) by `python3.12 e1_joint_probe.py --witnesses /path/to/witnesses.json --output-dir /path/to/durable-output --max-seeds 3 --max-steps 2048`.

First falsifiers: wrong odd full valuation, wrong exact affine defect, empty source cylinder described as near-return, root phase rotation, source outside declared native class, mutated exponent inaccurately accepted, assumed global ARR/H7/H8/cyclic completion. On interruption preserve existing complete JSONL and label output partial; do not treat an incomplete last row as a negative result. Current code writes at completed seed boundaries; any Codex detached empirical series should add its reviewed supervisor/durable partial-run wrapper before hard-wall execution.

No extras under CPR1/21: the shared two-producer maximum is one process at a time, 5 minutes per producer/10 minutes combined, 2048 seeds total, 2 million transitions total, 1 million scored assignments per producer, 512-bit states, 1 GiB memory and 256 MiB output ceilings, all of which require active enforcement in Codex's wrapper. This saved-path initial check is far smaller.
