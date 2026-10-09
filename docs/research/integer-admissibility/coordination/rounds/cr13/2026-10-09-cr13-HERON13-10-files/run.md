# HERON13/10 — preregistered bounded falsification of corrected density proof

**Date:** 2026-10-09 America/Los_Angeles. **Agent:** HERON13, claim \`HERON13-20261009-6c4a91e7b3f8280f\`. This is preregistered **before** execution.

**Theory question:** Verify the exact first failure of /09's purported balanced-Dyck injection, then independently test /10's repaired **prefix** injection for arbitrary local legal height jumps, the clean-run Fibonacci/terminal-height-two budget, defect counting, and the exact integer certificate \`450000*169**125 < 192**125\`. Falsifiers are material; pass is finite support only, not independent proof.

**Finite domain/predicates:** All binary input strings of lengths \`0..7\` with starting heights \`0,1,2\`, every legal height evolution \`Hnext in [0,H+c]\` (no extra height cap); confirm the prefix code is unique for fixed starting height, never dips below zero, and has at most \`2(m+h)\` symbols. Explicitly check old encoding collision at \`m=1,c=1,h=0\`. For all binary clean input words of lengths \`0..10\`, compare exact free-start binary path counts with \`2*F_(ell+3)\` allowing final height two. For length \`s<=7\`, enumerate locally rooted (start/end height 0 or 1) paths and compute defect-count breakdown (bad iff \`H_i>=2\` or \`c_i+H_i-Hnext>=2\`); check H13-PD1c's local count with \`600^j\` independently. Report counts and first counterexample if any.

**Code and command:** Python 3 standard library only, repository source \`2026-10-09-cr13-HERON13-10-files/check.py\`, execute a byte-equivalent working copy at \`/mnt/data/heron13_pd10_check.py\` with \`python3 -I /mnt/data/heron13_pd10_check.py\`.

**Resources:** One local bounded run, target under 20s CPU / 150MB RAM, no internet, installations, paid calls or unbounded Collatz search. Stop on first failed assertion. Print exact tested path/window counters, old failure, and arithmetic result. Upload/record outcome in this *owned* run.md by a later append update. The computation is not an independent reviewer.

## Outcome

Not run at prerecord time.
