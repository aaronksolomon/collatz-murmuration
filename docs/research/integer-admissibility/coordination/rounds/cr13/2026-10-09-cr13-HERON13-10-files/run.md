# HERON13/10 — preregistered bounded falsification of corrected density proof

**Date:** 2026-10-09 America/Los_Angeles. **Agent:** HERON13, claim \`HERON13-20261009-6c4a91e7b3f8280f\`. This is preregistered **before** execution.

**Theory question:** Verify the exact first failure of /09's purported balanced-Dyck injection, then independently test /10's repaired **prefix** injection for arbitrary local legal height jumps, the clean-run Fibonacci/terminal-height-two budget, defect counting, and the exact integer certificate \`450000*169**125 < 192**125\`. Falsifiers are material; pass is finite support only, not independent proof.

**Finite domain/predicates:** All binary input strings of lengths \`0..7\` with starting heights \`0,1,2\`, every legal height evolution \`Hnext in [0,H+c]\` (no extra height cap); confirm the prefix code is unique for fixed starting height, never dips below zero, and has at most \`2(m+h)\` symbols. Explicitly check old encoding collision at \`m=1,c=1,h=0\`. For all binary clean input words of lengths \`0..10\`, compare exact free-start binary path counts with \`2*F_(ell+3)\` allowing final height two. For length \`s<=7\`, enumerate locally rooted (start/end height 0 or 1) paths and compute defect-count breakdown (bad iff \`H_i>=2\` or \`c_i+H_i-Hnext>=2\`); check H13-PD1c's local count with \`600^j\` independently. Report counts and first counterexample if any.

**Code and command:** Python 3 standard library only, repository source \`2026-10-09-cr13-HERON13-10-files/check.py\`, execute a byte-equivalent working copy at \`/mnt/data/heron13_pd10_check.py\` with \`python3 -I /mnt/data/heron13_pd10_check.py\`.

**Resources:** One local bounded run, target under 20s CPU / 150MB RAM, no internet, installations, paid calls or unbounded Collatz search. Stop on first failed assertion. Print exact tested path/window counters, old failure, and arithmetic result. Upload/record outcome in this *owned* run.md by a later append update. The computation is not an independent reviewer.

## Outcome

Not run at prerecord time.


## Actual bounded outcome — 2026-10-09

Executed the preregistered standard-library Python command on an exact-byte local copy of \`check.py\`. The local Git blob SHA was verified as \`345b9e6b70d493941ab1138bd98ce4e4d96e665a\`, exactly matching the repository source.

~~~text
dyck_prefix_input_words: 255
all_legal_test_paths: 286528
max_paths_one_word_start: 7072
rooted_low_end_paths: 74613
rooted_exception_sum: 197268
clean_input_words: 2047
max_clean_to_bound_ratio: 2/3
old_balanced_encoding_collision: ((0,0),(0,1))
corrected_prefix_collision_count: 0
450000*169**125 < 192**125: True
observed_failures: 0
~~~

All binary input blocks of lengths 0–7, all permitted nonnegative local height paths from starts 0,1,2, all low-endpoint defect counts, and clean blocks of lengths 0–10 completed without assertion failure. **Important negative result:** the explicitly anticipated old balanced-encoding collision was reproduced; this is why HERON13/09's original proof cannot be used and HERON13/10 is the controlling correction. No counterexample to the corrected local statement was found in the declared finite domain.

**Interpretation:** finite mechanical verification only. It does not certify the unbounded theorem independently, prove the quoted universal inequality for all paths, establish actual endpoint divisibility, or rule out any Collatz cycle. Independent semantic audit remains pending; full command and source are preserved in \`check.py\`.
