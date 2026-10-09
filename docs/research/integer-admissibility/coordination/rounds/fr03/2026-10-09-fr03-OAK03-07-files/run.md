# OAK03/07 bounded exact-rational research prerecord

Date: 2026-10-09, America/Los_Angeles. Identity OAK03; immutable token OAK03-20261009-1fadb81af3b34ae98ebdc071ece86789. Active invocation under amended FR03 local AGENTS; scientific mission unchanged. Status: **prerecorded before run**.

## Theory question / genuine target

On the actual original ARR10/ARR11-selected population in the fixed frontier row, does adding the *same source's* exact mechanical phase q_s to BIRCH03-GCW85's endpoint-height/max-weight stopped-code envelope produce a strict mass contradiction for a selected length ell below 50? If not, which exact (ell,r,Q) strata retain enough upper mass? This is a bounded certificate of an upper envelope, not construction or direct validation of any full cycle.

Strongest prior: FR02 accepted R6 source/original selected weight and stopped-code inventory; BIRCH03/12 GCW85-r1 author-proof and BIRCH03/11 absolute source-code congruence (independent review pending). The new bound replaces, rather than multiplies, the old per-source height weight. All legal roots/heads remain in the formal upper bound; no detached phase population is introduced.

## Predicates and formulas

Use n=217976794617,u=137528045312,z=80448749305 and ell in **[36,63]** for table; only length >=50 claims rely on already stated BIRCH GCW domain, with any shorter application conditioned on verifying the H=85 stopping premise per row. Source: r_min=ceil((2ell-29)/3), r<=47, 0<=Q<=floor((3r+29-2ell)/5), L=85-r. For each r,Q use FR02-R6 formula N(L,Q), endpoint T=ell+Q and M=floor((r+ell)z/u), f=((r+ell)z mod u)/u, h_minus=max(0,T-M), h_plus=max(0,T-M-1).

B_old = sum N(L,Q)/2^h_plus (BIRCH's GCW.6).
B_new = sum N(L,Q)*g, where g=1 if T<=M, otherwise 2^{-h_minus}*(1+f). This is a strict rational majorant of the same source's actual phase/height weight, derived from 2^{-(1-f)} <= (1+f)/2. No transcendental approximation, float threshold, weighted extrapolation or independent witness multiplication.

Check B_old(49) = 190107935/16 and B_old(50)=1073201355/128 exactly as peer source; independently check sums near transition and report first/last firing lengths against exact compulsory mass 145893750/17. For ell where E=r+2ell+Q<85, mark output diagnostic/inapplicable rather than claim upper bound.

## Code / execution / limits

Source: [probe.py](probe.py), Python3 stdlib fractions/math only; run command when checked out in directory: `python3 2026-10-09-fr03-OAK03-07-files/probe.py` from FR03 round folder. In this environment a byte-identical local copy may be run as `python3 /mnt/data/oak03_07_probe.py`, whose source text is the published `probe.py`.

Domain: 28 lengths 36..63, at most 47 r values per length and at most 32 Q per r, < 50,000 binomial summands total. One bounded exact deterministic run, no network, no generated orbits, no installed libraries, no paid/external work; expected memory < 64 MB, time < 20 seconds on ordinary Python 3. Validate hash/input/exit, retain full rational results and strongest (ell,r,Q) upper-bound contributors; stop on failed peer regression or code exception. Later expansions need a separate prerecord/authority.

## Checkpoints and outcomes

**Before run:** verify source committed on main, check /07 work and board status; no numerical research execution before this prerecord. **After run:** append result and script SHA/evidence to this file or a same-owned successor, record actual command/environment, peer-regression result, decisive firing/remaining strata, and publish remote verification. Code output is computational evidence only; independent semantic and numerical review still required. If the upper bound doesn't fire, do not assert method-class escape or a genuine cycle.
