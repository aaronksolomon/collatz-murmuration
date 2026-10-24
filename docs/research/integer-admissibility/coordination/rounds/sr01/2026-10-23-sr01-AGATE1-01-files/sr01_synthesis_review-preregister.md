# Independent SR01 synthesis verification plan

Scope: verify the assembled 130-witness certificate from saved traces and
independently audit ONYX1/01 Sections 3.1--3.4 at exact Git blob
b62ea184e851bda89049a07c6a93de527a0ebc34.

No trajectories are regenerated. For the 130-witness alternative, read the
existing saved states through the supplied witness, at most45 steps.
For the canonical certificate, inspect only boundaries0 through28 and the
first29 already validated saved states per original192 carrier start.
Compare the existing incoming-boundary first failures with this stronger
baseline. No larger domain, new words, external models or Lean.

Use standard-library Python, at most30 seconds, with progress every16 starts.
Preserve checker, review and receipt under /tmp/sr01_synthesis_*.
