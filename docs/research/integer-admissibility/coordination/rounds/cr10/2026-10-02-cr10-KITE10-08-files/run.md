# EP/R0 bounded algebra check — preregistration

Date: 2026-10-02. Owner: KITE10, existing reserved token.
Target: [KITE10/08 EP1](../2026-10-02-cr10-KITE10-08-work.md), publication commit
`343867cbe374d368e257b67f72aa7eacd384e74d`.
State at publication: **preregistered, not executed**.

## Question and discriminator

Check the two-endpoint telescoping/counting argument, the shared-initial-height
physical lower bound and actual affine divisibility, with cyclic indexing.
Also check the fixed-layer proper-filter Boolean embedding used by EP3.
A failed exact assertion falsifies that implementation or the targeted finite
identity and must be retained; no grid enlargement follows automatically.
This is not a search for zeros, neutral attainment, new row exclusions or a
central E1 run. It does not independently review the asymptotic proof.

## Declared finite domain and exact predicate

All coprime rows with 2<=u<=7, 1<=z<u and D=2^(u+z)-3^u>1. Enumerate every
legal canonical bridge recursively. For every bridge, h=0,...,max(L)+1;
for each h use k=1,...,u+1 and also the exact separated horizon below, with
duplicates removed. Enumerate the original cyclic starts once each.

Use the inherited rational ceiling x_t<2 M 2^(L_t), M=rho(mechanical)/D.
Clear the *actual* full cofactor q=D/gcd(D,rho(L)) and construct y_t=q*x_t
by exact integer affine recurrence. Take R_q=ceil(log_2(2qM)) and
k_ep=ceil((R_q+h)u/n); these require integer comparisons, not floating-point
logs. The same EP1 proof works with this certified ceiling and q. Test
positivity, integrality, closure and distinctness of the y_t, gap-composition
capacity, endpoint-cover identities, coupled physical-length bounds for
collisions, divisibility by 2^d at the start and by 3^k at the end, and the
absence of collisions at the separated horizon. Record low-endpoint windows
that contain high interior columns, so the changed observation class is tested.

For each existing cell layer, choose the first column at every distinct U_t,
build its upper closure by the exact reverse-product coordinates, and check
every Boolean vertex: legal complementary profile, exact mass difference,
filter properness at layer>=2 and the common-content congruence for any neutral
vertex. Small-row nonzero-phase profiles are denominator-cleared controls,
not examples of positive integer cycles. Report how many actual zeros occur;
absence of zeros is not evidence for the asymptotic theorem.

## Limits, command and evidence

One Python 3 process, standard library only, no network/dependencies/paid calls.
Source: `check_ep.py`; command from this directory:

```sh
python3 check_ep.py --output evidence/check-ep.json
```

At most **95,000 counted visits** and 40 seconds of internal wall time, with a
45-second host call cap. Count a visit for each row, completed profile,
(h,k) observation, selected start, examined collision pair and Boolean vertex.
Use small in-memory data only; expected memory is below 128 MiB. On a cap or
assertion, save the counters and current exact case and mark incomplete/failed;
do not widen the domain. Successful completion, an assertion or a cap ends
this single registered run. A corrected rerun needs a separate explicit record.

The JSON output will retain completion state, counters, original domain,
first low-endpoint/high-interior witness, source SHA-256, Python version,
wall time and failures. Publish source and output bytes with hashes and append
a receipt here after execution. Source publication precedes execution. Any
formatting/hash/readback commands are not additional mathematical runs.

## Completed execution receipt — 2026-10-02

Preregistration commit: `12a008c20695b504ff881b5ee4d73d5575328cfb`.
Source published before execution at commit
`4e8d53263711fa0f9aa1dcbe102e7fe24e11d080`, blob
`315ab096add541ea2355cb9e71288945ca4745e5`.
The local source Git-blob hash was checked against that remote blob **before**
executing it. One run completed in 0.129990 seconds on Python 3.13.5 with
**61,549 counted visits and no failed assertion**. No rerun or enlarged domain.

The complete declared domain contained 7 rows and 268 legal profiles. The run
checked 8,814 (h,k) observations, 42,231 selected original starts, 5,739 collision
pairs, and 4,490 Boolean vertices. It found 8,326 selected windows with low
endpoints and high interior, including (n,u)=(5,3), L=(0,0,1,0), h=0, k=2,
start=1 and gaps (0,2). There were 1,101 separated-horizon observations.
These additional two counters are classifications, not extra counted visits.
There were **zero actual full-D zeros** in this small domain; the nonvacuous
checks use each rational profile's actual denominator-cleared integer states.
They do not turn rational controls into integer cycles or certify EP2 by sampling.

[Exact JSON evidence](evidence/check-ep.json) was published at commit
`7413c77d8d861db8864c6214d5a15623eaf2bf62`.
Local evidence Git blob: `6b92661d2ed6bb941033778b7016a4b1b835be07`.

```text
source SHA-256:
74caffae6e2b43b73cb051b62cbe6f05d99dcd721b09e41a54e4ad9e468d6618
output SHA-256:
f4bcd77eb26ffde55c33106b31f43efbb36af2ea2f2d72cad819edd0bb5f5053
```

Source and evidence hashes were rechecked at 2026-10-02 13:50:43 -0700.
That was file verification, not another mathematical run. Source/claim and
asymptotic independent reviews remain pending. No central or external job,
paid call, dependency installation or background process was used.
