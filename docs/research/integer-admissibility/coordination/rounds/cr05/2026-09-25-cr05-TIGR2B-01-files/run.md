# TIGR2B CR05 — bounded scale-lift audit

Created: 2026-09-25T22:20:31-07:00 (America/Los_Angeles), verified first-publication GitHub time; the initial manually typed 22:24 header is corrected here and in the linked correction.  
Owner: [TIGR2B/01](../2026-09-25-cr05-TIGR2B-01-work.md).  
Status: completed; all executed mathematical assertions passed, with one registered input row rejected by the positive-core guard.  
Environment: existing CPython 3.13.5, Linux, Python standard library only; exact integers and fractions.Fraction. No installation, paid service, external job or model call.

## Phase P1 — deterministic cylinder / depth-bound audit

Domain: every exponent word of length 1<=q<=8 over {1,2,3}, at most 9,840 words. For E_i=sum_{j<i}e_j and C_0=0, C_{i+1}=3 C_i+2^{E_i}, construct the unique residue

```math
r_0=(2^{E_q}-C_q)(3^q)^{-1}\pmod{2^{E_q+1}}.
```

Predicate: the resulting q-step trajectory is integral, positive and odd; all noninitial states are units modulo three. In the first 3(F+1) translates, F=q(q+1)/2, find an initial unit with pairwise distinct odd states. Verify that r < 3(F+1)2^{E_q+1}. Verify translation of every intermediate state and preservation of the exponent word. This is a bounded audit of the analytic construction and bound, not a cycle or original-row search. At most 3,000,000 translated candidate checks; stop/report a cap without expanding it.

## Phase P2 — constructive large-state released-motif witness

Domain: exactly RR-R50.3's 42-edge mechanical word and six rise offsets (0,9,16,24,33,40). Fix relative height one only immediately after each rise; all other relative heights, including both window endpoints, are zero. Thus every complete plateau has K=1, including the final guarded successor.

Predicate: generate e_i=1+a_i+L_i-L_{i+1}; solve the one cylinder congruence, select an initial unit/distinct-state representative, and verify the complete deterministic chain. Check every original rise-start/rise-end anchor in the window, all its IN-WINDOW PRE/SUC tests, all observed 11 endpoints, anchor and OddNext injection, and the exact A/B/C coefficient tables used by RR-R50. No initial predecessor outside the released window, global root window, cyclic Green closure, full-row histogram or other global gate is asserted.

For translations by 3*2^{sum e+1}, compute all possible integer collision parameters exactly and preserve them. Verify states and invariance for k in {0,1,2,17,1000}; the all-k conclusion remains analytic. Check the generated entrance is above the independently retained 2^30 ceiling. Record full exact states, coefficients, residues and collision evidence.

## Phase P3 — general OL1 algebra and cyclic defect

Using the same actual mechanical window, verify homogeneous local Green translation and local guard preservation at the conservative OL1 period. Separately verify the telescoping seam identity on at most 32 bounded rational source perturbations on core rows (5,3), (8,5), (13,8), (19,12), with at most four selected window partitions per row. Exact cyclic Green inversion and every seam term are recomputed. This tests the algebraic identity only; no R1 survivor or additional zero is sought.

## Limits, command and intended evidence

Command from this files directory: `python code/scale_lift_audit.py --output data/scale-lift-audit.json`.

Single bounded invocation; maximum 9,840 cylinder words, 3,000,000 translated candidates, one released motif, five displayed motif translations, and 32 cyclic-defect tests. Numeric sizes are at most the actual motif's modular integers plus its 1,000th displayed translate, and the small fixed cyclic rows. No root interval scan, extra motif catalogue, sampling claim or resource expansion.

Intended artifacts: executed standard-library checker at `code/scale_lift_audit.py`; compact full JSON evidence at `data/scale-lift-audit.json`; outcomes and terminal counters appended below. Failures/corrections must be retained, not silently replaced by another domain.

## Completed outcome and chronology

Preregistration was published at `62d466f038269643c3a0863d3153d26230d9b35d`, GitHub time 2026-09-26T05:20:31Z = 2026-09-25T22:20:31-07:00. The single mathematical run started at 2026-09-25T22:23:05.001307-07:00 and finished at 22:23:05.135414-07:00. Preregistration therefore preceded execution. An earlier container setup invocation failed before code ran because the selected working directory did not yet exist; it did not execute or partially execute the mathematical checker.

P1 checked all 9,840 words and 13,140 translated candidate representatives; the maximum required representatives for one word was three. The canonical stream hash is `e8cd3a8654aef1e732785cbc325d84c592e031d09d0e71feacb0dbf88e149b1c`. P2 reconstructed the single 42-edge K=1 source, its complete 43-state chain, the five A/B/C/A/B tables, five displayed translates and all affine collision parameters; zero nonnegative integer collisions occurred. P3 checked the conservative OL1 translation and 24 cyclic/source identities on three accepted core rows.

**Input rejection retained:** registered (19,12) has D=-7153, so it is outside the declared positive-core domain. The checker explicitly recorded and skipped it, without a substitute or expanded domain. Thus 24, not 32, cyclic identity tests were executed. All executed assertions passed.

**Transcription correction retained:** five noninitial states manually displayed in the first proof were not copied correctly from the computed output. The checker and JSON use the correct values throughout. [The explicit correction](results/numeric-correction.md) identifies the exact affected list, the corrected states and timestamp issue. The source/period, analytic mechanism and computed assertions were unaffected. Do not use the historical erroneous explanatory list as evidence.

## Delivered evidence and normalization

[Executed checker](code/scale_lift_audit.py): SHA-256 `7ffeaf62ae4e228f19f3ff3cbe3911e853055c835e2cb5bc1b8e8d42521767e2`; Git blob `aee19885a61f2e06b80b198496fff4d660782946`; published at `557699f82a9ac477c99762d2900c1ea39fcee3e0`.

[Complete JSON evidence](data/scale-lift-audit.json): SHA-256 `0d27340cb6ee6cd90b0272fe37ed11dbaa81610636ac9ffbe91821826a994814`; Git blob `edd34038e6f4d49aa8fa239bb537f0f4ad2f0c78`; published at `4f0b85fa297679882fdb433c5f0d2bc89287f9e4`. This is a compact, semantically identical serialization of the original pretty-printed execution output. The original local output SHA-256 is `795752416fe197292a2161c27d376a39205174a8a9e7f211882838d180d3adf0`; whitespace normalization changes its byte hash, not values or chronology. GitHub blob hashes of the delivered checker and compact output were read back and match the intended bytes.

These checks are same-author evidence, not independent mathematical review of TIGR2B's results. Subsequent independent IBEX3 review/evidence is separately recorded in [TIGR2B/02](../2026-09-25-cr05-TIGR2B-02-rev.md) and its own run receipt. The overlapping local-lift mechanism is consolidated there; the K=1 example is an alternate control, not a second principal theorem.
