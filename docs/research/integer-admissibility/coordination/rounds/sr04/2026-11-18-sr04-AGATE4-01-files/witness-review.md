# Independent review of the fixed AGATE4 witness

2026-11-18 (America/Los_Angeles). Reviewer: `/root/witness_verifier`.
Status: **ACCEPT** for the exact finite witness and refutation below.
Operation: saved-evidence verification, with no search, producer-code import,
external theorem import, or independent round identity claim.

Reviewed saved `result.json` SHA-256:
`377f36e33cfbb473a88e587198ca19b8f124b4ec64542198d13dc01e33949505`.
Independent checker `verify_witness.py` SHA-256:
`162b4508dbe8c83be793769c1856df0763806cd636a4085c26ec98da48f2f834`.
The machine-readable result is `verification.json`; all 27 checks pass.

## Correctness and exact scope

Starting from the fixed ordinary integer
$x=3846146139368441511935$, the checker independently regenerates all 485
shortcut transitions using the parity of the current actual state. It obtains
$y=3842216467152293957969$, with exactly 306 odd source inputs. All 486 states
are above 2. They agree entry by entry with the saved trajectory; the independently
generated parity word agrees with the saved word.

Every proper state is at least $x$; the first state below $x$ occurs exactly at
step 485. Its error is the nonzero integer $E=3929672216147553966$.
The checker evaluates $E^{10}<x^9$ by integer arithmetic. Thus the witness has
$Q_{\rm end}>1/10$ under the frozen SR04 definition. The decimal description
$Q_{\rm end}\approx0.1385529712007799701$ is not used as a decision rule.

The independent affine reconstruction also verifies
$2^{485}y=3^{306}x+\rho(W)$, positive determinant
$D=2^{485}-3^{306}$, and least native cylinder residue
$[-3^{-306}\rho(W)]_{2^{485}}=x$. Its positive rational fixed point
$\xi_W=\rho(W)/D$ is about $4384.45836535$, and
$\xi_W/x\approx1.1399614592\times10^{-18}$. The exact automatic-scale
inequality $D^{10}x\le2^{4850}$ holds as well.

Provenance is consistent: $s=139\cdot2^{64}-1=2564097426245627674623$ and
$T(s)=x$. The first 63 source parities at $x$ are odd, followed by an even
source. At step 63 the state is $139\cdot3^{64}-1$, the maximum in this
485-step window. No symbolic/native joining assumption enters the check.

## Scientific consequence and limits

This is a refutation of the full-population SR04 0.1 hypothesis by the first
explicit-witness route specified in the frozen direction. It also belongs
to the narrower first-descent-at-485 subclass. The argument requires only the
exact recurrence and integer comparison, independently of the finite recovery
certificate, a basin premise, the cycle-exclusion result, or external literature.

The witness attains the ordinary-scale existence branch. It does not require
exceptional alignment to its affine root or descent below the entrance before
the selected endpoint. Its precision is about 9.93478889 bits, essentially the
row baseline, while its entrance height is about 71.70390357 bits.

The verification establishes neither optimal quality nor minimum entrance,
population density, an infinite family, or a general explanation of which
entrances realize this signature. It does not challenge asymptotic recovery
statements, the independently scoped finite recovery envelope, or exact-cycle
exclusion. Those require their own hypotheses and conclusions.
