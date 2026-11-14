# SR03 trajectory illustrations

Date: 2026-11-13. Authorization: maintainer requested actual maps of the
constructed SR03 counterfamilies and their addition to the existing
`notebooks/nb explainers/ia-closure-geometry.ipynb`.
Operation: deterministic finite illustrations and rendering, not a population
probe, search, new theorem or promotion of SR03 mathematics.

Source baseline: `9e822206196c2e87bf8872ee62d14cf8d2bbc6a8`;
TOPAZ3/02 §§2.3,5.3–5.4,6.3 and ONYX3/02 §§5.5,8.

## Fixed cases and checks

- TOPAZ overlapping windows: scales 64,256,1024; odd runs
  `(floor(sqrt(M)), M+floor(sqrt(M)), floor(sqrt(M)))`, two unit separators.
- TOPAZ critical return: `(n,u)=(485,306)` with two odd runs, separating
  halving length 179, and first odd length 17,153,289. These instantiate
  early/interior/late critical profile allocations.
- ONYX common-future pair: `(n,u)=(485,306)`, spacing 6, least native sources
  (no full-word lift); first merger at step 9 and source gap 70.
- TOPAZ growing-count construction T3.103: run counts 2,3,4, fixed
  approximant `(n,u)=(24727,15601)`; all meet `u>=r^6`. These are finite
  illustrations of the family, not empirical proof of its growing-r limit.

Eleven native trajectories; at most 32768 steps and 65536 entrance bits
per example. One short positive rational closed profile is a labeled
comparison, not another native trajectory. Every prescribed parity and
integer transition is checked, as are merger equality, actual counts,
endpoint error and the finite observed minimum. No continuation past the
declared word or basin inference is authorized by this illustration.

If any formula/native check fails, stop that example and preserve the error;
repair the source translation before plotting it. If a finite member is far
from the source's asymptote, report the measured coordinates rather than
asserting it attains the limit. A valid map illustrates the theorem and its
scope; it does not establish uniformity, a new exclusion or all-time precision.

## Execution and preservation

Reusable exact constructors: `collatz/sr03_examples.py`; display helpers:
`collatz/sr03_example_plots.py`. Standalone rendering command:
`.venv/bin/python tools/generate_sr03_trajectory_maps.py`.
This fixed fixture/rendering operation is not a probe requiring a detached
search session. It prints each completed case and each saved figure; allows
at most 40 seconds per fresh Chrome process and a five-minute whole-job
budget. No package installation, network research execution or external model.

Exact words, starts/endpoints in hexadecimal, finite precision summaries,
source hashes, progress and QA PNGs are saved under
`working_data/ia-closure-notebook/sr03-wave2/`, with one `manifest.json`.
The notebook carries the reproducible input fields and plot outputs; ignored
local QA files are not a clean-clone dependency. Existing notebook outputs
remain intact. Scientific statements remain linked to their reviewed sources;
this rendering does not adopt them into the canonical result stack.
