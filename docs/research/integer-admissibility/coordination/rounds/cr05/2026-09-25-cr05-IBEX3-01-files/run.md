# IBEX3/01 — bounded exact finite-pattern lifting check

Registered: 2026-09-25T22:21:00-07:00 (America/Los_Angeles), before research execution.  
Owner: [IBEX3/01](../2026-09-25-cr05-IBEX3-01-work.md).  
Status: completed; exact outcomes appended below.  
Environment: local container, CPython 3, standard library only; no network, installations, external jobs or paid services.

## Domain, predicates and limits

1. Independently compare the P1 residue formula with direct exact valuations for every exponent word of length 1 through 4 with letters in `{1,2,3}` and every odd root in one complete modulus `2^(sum(e)+1)`. At most 120 words and 50000 root cases; no random sampling and no inference beyond the finite check.
2. Construct the one frozen IBEX-LOCAL-R0 42-edge, six-rise, K=2 source. Compute its least parity-cylinder root, a unit root and explicit translated trajectories. Verify legality, complete rises, exact odd valuations, internal PRE/SUC, original rise residues, distinct displayed states, the SAME deterministic source recurrence, and all five A/B/C/A/B decoder intervals.
3. Repeat with the canonical one-edge head prepended, making 43 edges and canonical rises `(1,10,17,25,34,41)`. This remains an OPEN prefix, not an R1 witness.
4. Verify the proposed full released-decoder translation `3*2^68` and canonical-root translation `3*2^69` algebraically at each anchor and by finite checks at parameters `{0,1,2,7,31,1024,2^30,2^100}`. Intermediate sources/plateau choices remain fixed; verify all used residues and valuation predicates.

Hard limits: 30 seconds wall time; one standard-library script invocation; no enumeration of large roots, all profiles or full R1 witnesses. If a check fails, preserve the failure and amend the active claim rather than increase resources.

## Command and checkpoint

Run from this artifact directory:

```text
python3 code/finite_pattern_lift.py --output evidence/finite-pattern-lift.json
```

Checkpoint: deterministic terminal JSON, including complete fixed examples, profile/exponent data, anchor states, symbolic translation data, finite truth-table counters, Python version and assertion count. A successful computation checks the explicit artifacts; it does not replace the analytic all-parameter proof or independent semantic review.

## Intended evidence and scope

Deliver exact [code](code/finite_pattern_lift.py) and [output](evidence/finite-pattern-lift.json). The intended result is an adverse all-scale LOCAL family and a full-chain residue translation law. Periodic root compatibility, candidate roots, complete histograms and all-gate R1 admission are NOT tested or asserted.

## Completed outcome — 2026-09-25 22:28 -07:00

One registered invocation completed in 0.021161 seconds on CPython 3.13.5, with 49,751 assertions and no failures. The exhaustive small test used 120 exponent words and 41,370 odd roots, finding exactly one parity class for each word. Both complete fixed examples passed all trajectory, joint PRE/SUC and five-stage decoder checks at all eight registered lift parameters. The exact pair-crossing check found no nonnegative rational crossing for either example, certifying displayed-state distinctness for every nonnegative lift parameter.

The released root is `10624980849223765687`, with total physical exponent 66 and lift period `3*2^68`. The canonical root is `203848590685717727695`, with total physical exponent 67 and lift period `3*2^69`. These are examples, NOT claimed smallest accepted decoder roots. Infinite lifting is justified by the companion analytic proof; the eight parameter checks alone are not its proof.

Delivered bytes were independently compared with the GitHub content SHAs after publication:

| Artifact | Git blob SHA | SHA-256 |
|---|---|---|
| `code/finite_pattern_lift.py` | `d726aa6f1e36e8b746a1f2ed81a1b6678b88c0c5` | `08426997228d5fc4c42e28c1c68345922dc52917e99f4fc83f15a112e09385c3` |
| `evidence/finite-pattern-lift.json` | `68000ddcc63a86417becfbcecba2a404ee8a43c4` | `41eba56a04e6c00a804ea38bf41b09fafc1afd919b471e29be4805027cf5201f` |

Code publication commit: `2814a134ecd411e2f54a01e3ca73ff98ced71cbe`. Output publication commit: `eea7eedc5c013eadeeb6096abea238968bf8203c`. Author proof and the explicit scope boundary were published in `356c3c31ab2c86884750e76262d7c547414a5b4b`. No dependency installation, resource expansion, large-root enumeration or full R1 search occurred.
