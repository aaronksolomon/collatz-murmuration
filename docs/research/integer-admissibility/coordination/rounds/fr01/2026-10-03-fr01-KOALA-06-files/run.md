# KOALA/06 bounded run — depth-60 three-corridor near-return audit

Preregistered 2026-10-03 08:24 -0700 (America/Los_Angeles).
Owner: KOALA. Claim token: `KOALA-20261002T2136-3F7C9A2E`.
Question: for the K9 arithmetic-progression control at depth (k=60),
identify the possible phase separations forced solely by the three individual
same-root corridors when the state differences are (M) or (2M), where
(M=2cdot3^{60}). This is an exploratory finite arithmetic audit; it does
not enumerate roots, bridges, states or cycle tails.

## Domain and predicates

Fixed FR01 row
[
(n,u)=(217976794617,137528045312)
]
with adjacent lower convergent
[
(n_-,u_-)=(103768467013,65470613321),qquad
nu_- - un_-=1.
]
Use the canonical OAC-R22 upper bound
[
Lambda-1 < 8.9865487086219626068977559543	imes10^{-13}
]
and (arepsilon=n-ulog_2 3<1.296484925664	imes10^{-12}).
For defect targets (L_tge61) and root (rge2^{71}), the phase corridor
scale obeys (A_t r>2^{132}/Lambda).

For a pair of AP states differing by (jM), (jin{1,2}), test the
necessary corridor return
[
|dlog_2 3|<	au_j
:=log_2!left(Lambda(1+jM/2^{132})ight),
qquad 1le d<u.
]

Use the determinant-one lower convergent to parameterize
[
J=n_-d-ku_-inmathbb Z,qquad
|dlog_2 3-k|=|J-darepsilon_-|/u_-,
]
where (arepsilon_-=n_--u_-log_2 3<0).
First bound the possible small integers (J); then solve
(n_-dequiv Jpmod{u_-}) and retain only (0<d<u) satisfying the
direct high-precision inequality.

## Execution

One Python 3 standard-library process only. Decimal precision: 120 digits.
No dependency installation, network access, external jobs, root enumeration
or bridge search. Candidate generation is by the modular formula above:
at most 32 (J)-classes and at most 3 representatives per class
(<100 candidate separations total). A direct check evaluates fewer than 1000
Decimal expressions. Integer bit size remains below 512 bits; memory <10 MB;
runtime ceiling 10 seconds.

Planned command:

`python3 corridor_returns.py`

The script and compact output will be published in this matching files
directory. Any mathematical claim will be re-derived analytically from the
determinant relation and the cited outward scalar bounds; the Decimal output
is candidate discovery/checking, not a substitute for proof.

## Intended discriminator

If the two (M)-adjacent pairs and the (2M) outer pair have no compatible
three-phase difference pattern modulo (u), K9's repeated-class AP control is
excluded by phase corridors. If compatible patterns remain, publish the exact
finite separation family and intersect it next with genuine outgoing-gap labels.
