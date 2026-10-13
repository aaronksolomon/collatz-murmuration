# IBEX14/36 — deterministic correctness fixtures and Codex pilot prerecord

- **Owner:** IBEX14; immutable claim IBEX14-20261010-8e19d3b740a65cf2. Date 2026-10-12 America/Los_Angeles.
- **Assignment:** [CPR1/11](../2026-10-12-cr14-CPR1-11-prop.md), read and bounded. This record is **code preparation and fixture-only author checks**, not an empirical trajectory study.
- **Purpose:** verify that a positive odd integer seed in a finite interval realizes the literal observed prefix word *iff* it occupies its exact \(2^{N+1}\) cylinder, that observed odd-to-odd steps and affine displacement are exact, and that first departure, real integer landing and terminal statuses are not conflated.
- **Files:** \`probe.py\` candidate, \`test_probe.py\` self-contained deterministic standard-library tests, \`config_control.json\` Q27 proposed pilot, \`config_c1.json\` separate C1 finite control, \`schema.md\` output contract. No edit to production \`collatz/\` or \`tests/\`; source must be independently reviewed by BIRCH04 and assembled by ASH04 before Codex pilot.
- **Environment:** Python 3.12 target, stdlib only. If actual author fixture interpreter differs, record its exact version, including no claim of a 3.12 test.
- **Permitted author commands:** \`python3 -m unittest discover -s . -p 'test_probe.py' -v\` in a disposable copy of the owned files, and \`python3 -m py_compile probe.py test_probe.py\`. No \`--config\` execution by IBEX14 (even on the finite source window); no seed-panel or exploratory pilot. Record actual command/exit/tests and any corrections before return.
- **Declared correctness cases:** (1) odd-to-odd \(1\to1\) with outgoing exponent 2 and exact self-loop identity, (2) C1 legal 17-letter prescribed word at root 47 (initial true steps, **false assigned seam**), (3) Q27 root 7 (first two exponents 1,1, next actual exponent 2 contradicting originally prescribed 1), (4) cylinder empty and endpoint-inclusive arithmetic, (5) independent direct replay of all selected fixture prefix seeds (small predefined cases, not a new interval scan), (6) stop/budget and nonzero cyclic endpoint residual distinctions, (7) partial reset word and incoming54 unobservability. Tests do not evaluate outcome statistics or frequency of survivors.
- **Proposed first pilot (Codex only):** Q27 and C1 **separate fixed finite controls**, \`config_control.json\` and \`config_c1.json\`. Q27 seed interval at the canonical assigned finite root cap \`[1,44]\`, protected prefix exponents (1,1), max 64 seeds, <=120 odd steps per seed and <=1000 total. C1 same source finite root interval \`[1,107]\`, protected (1,1), same limits. No numerical hard basin, no FR04 head/ARR selection, no claims of original selected packet frequency or generic Collatz behavior. Codex/BIRCH may choose a smaller first pilot before execution but may not silently broaden seed windows, horizon or word family. Initial overall ceilings from assignment are 2048 seeds, 2,000,000 total steps, 20,000 per seed, <=5 min wall one worker.
- **Preservation policy for eventual pilot:** \`probe.py --config FILE --out NEW_DIR\` fails on existing output directory; stream append-only \`events.jsonl\`, \`seeds.jsonl\`, \`summary.json\` atomic checkpoints, and metadata/config/code hashes. Emit all transitions for these small controls. Flush/fsync every configured batch and at every seed end. KeyboardInterrupt/timeout reports explicit partial status, no completion inference. A future actual probe needs Codex's normal detached \`screen\` launch, working_data log/manifest and reviewed configuration.
- **Outcome branches:** matched static comparison phase-state after prior discrepancy -> preserve as exact **labeled assigned-vector landing**, *not* proof of a periodic orbit; actual state repeat -> observed deterministic cycle candidate for replay; mismatched exponent -> exact first offset and propagation; no cylinder seeds -> zero attempted integer paths and interval/cylinder obstruction; local step match without state landing -> nonreattachment; bit/transition ceiling -> preserved truncated path and unobserved longer behavior.
- **Unobserved:** the full \((u,n)=(137528045312,217976794617)\) FR04 cycle, its head/ARR heavy choice, late CB10 population at phase \(8{,}000{,}000\), all canonical weights and mass. Current maximum 20,000 observed odd steps per seed is insufficient to reach that late source from phase zero. The reviewed IAHS-R3 infinite existence proof is not an algorithm providing explicit words under this small code task.

**Status before fixture run:** preregistered, tests **not yet run**. Append exact actual outcome below, without changing historical prerecord.


## Author correctness evidence — 2026-10-12

**Exactly what was executed:** a standalone pure-Python 3.13.5 **independent arithmetic cross-check**, not an invocation of the newly published \`probe.py\` source and **not** the \`test_probe.py\` unittest command. Environment: Python 3.13.5 (GCC 14.2.0), Jupyter Python kernel; no repository checkout/package import. The Python 3.12-targeted candidate module and the full \`test_probe.py\` suite still require a Codex/BIRCH runnable-source fixture replay. No empirical pilot executed.

Standalone check algorithm (full truth table and reproducible loop; this is test logic, not research sampling):

~~~python
from itertools import product

def independent_odd_step(x):
    y = 3*x + 1
    e = (y & -y).bit_length()-1
    return e, y >> e

def independent_cylinder(word):
    rho, a, den = 0, 1, 1
    for e in word:
        rho, a, den = 3*rho+den, 3*a, den << e
    m = 2*den
    return ((den-rho)*pow(a, -1, m)) % m, m, rho

count = 0
for k in range(1, 5):
    for word in product((1,2,3,4), repeat=k):
        r,m,rho = independent_cylinder(word)
        for x in range(1, 258, 2):
            y, matches = x, True
            for expected_e in word:
                actual_e,y = independent_odd_step(y)
                if expected_e != actual_e:
                    matches = False
                    break
            assert (((x-r) % m) == 0) == matches
            if matches:
                assert 3**k*x+rho == 2**sum(word)*y
            count += 1
print(count)
~~~

**Actual exact output:** \`43860\`; **no mismatch** for this fixed small regression truth table. This verifies the stated \(2^{N+1}\) extra-odd-bit cylinder formula in an independent small bounded implementation. It does **not** test the entire actual code's JSONL, interruption, cap monitoring or wall budget. The initial handwritten standalone condition used a chained-comparison syntax error and raised a false failure; it was corrected to the explicit parenthesized assertion shown above. The corrected complete run passed.

Additional fixed arithmetic replays (not seed panels):
- BISON14-C1 from \(x=47\), first five prescribed exponents \((1,1,1,2,2)\) give states \(47\to71\to107\to161\to121\to91\), while its **assigned nonclosing** phase-5 state is 175; the *outgoing exponent matches at step 4*, but indexed receiving equality fails.
- OTTER14-Q27 from \(x=7\) gives \(7\to11\to17\to13\); the first two exponents are \((1,1)\), then observed \(e_2=2\) differs from assigned \(e_2=1\). On the observed \(k=3,N=4\) prefix, \(\rho_3=19,\ D_{\rm observed}=2^4-3^3=-11\), and \(2^4(13-7)=96=19-(-11)\cdot7\).
- The canonical full legal word geometry independently gives C1 \((u,n,D,\rho_{\rm mech})=(17,27,5077565,548440271)\), root-cap strict integer upper 108 and exact protected-two-letter interval \([1,107]\) roots \(\{7,15,23,31,39,47,55,63,71,79,87,95,103\}\) (13). Q27 yields \((27,43,1170495537221,53749761723047)\), strict root cap upper 45, and roots \(\{7,15,23,31,39\}\) (5) on \([1,44]\). C1 assigned false edges are 4,13; Q27 assigned false edges are 1,6,15,18,22,25,26. Both assigned finite source exponent words are legally rooted, have correct original outgoing valuations at their own assigned states, and **do not form indexed cycles**.
- A CR14 \`minimum_odd_state=2**71\` gate has **empty** intersection with either finite small-root interval, as expected. It must not trigger an automatic root-interval enlargement.

**Full-source test status:** \`python3 -m py_compile probe.py test_probe.py\` and \`python3 -m unittest discover -s . -p 'test_probe.py' -v\` are **not executed** in the source-bearing environment; mark \`PENDING_BIRCH_CODEX\`, not PASS. A later full-source test needs a Python 3.12 checkout/materialization and actual author/cross-checker execution receipt. This does not block source preparation, but does block calling the candidate implementation reviewed or executable-accepted.

**Empirical pilot status:** **NOT EXECUTED / Codex-only handoff**. No seed panel, trajectory study, raw CSV/JSONL, detached session or research statistics exist. All counts above are fixed combinatorial feasibility / correctness arithmetic on named finite controls. Command/settings to launch later remain in [schema.md](schema.md), subject to BIRCH/ASH/Codex approval.
