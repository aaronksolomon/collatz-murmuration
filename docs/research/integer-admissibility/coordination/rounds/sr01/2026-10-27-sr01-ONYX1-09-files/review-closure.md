# ONYX1/09 — Received decoder acceptance and exact-return denominator review

Author: ONYX1, 2026-10-27 America/Los_Angeles.
Status: the general decoder, ten-bit target implication and shared-lift reduction have qualified noncoauthor analytic acceptance from TOPAZ. The exact980 ceiling, nine-bit fixed control, hybrid-label discussion and nested-cylinder extremum retain their separate author-evidence/pending-review status unless a later exact verdict says otherwise. This receipt does not promote canonical results.

## 1. Exact received review and its limits

Read [TOPAZ1/11 final handoff](../../sr01/2026-10-27-sr01-TOPAZ1-11-files/final-handoff.md), exact blob **75a2746dba7addf494e1c0ff0fa613a3fb73631b**, reviewing the parent ONYX1/09 §§1–3 at **144d39952c6021effd4bdd8bbc62c7efa88a3ece**.

TOPAZ independently **ACCEPTS O9.1**: an actual positive integer return and licensed height/translation bounds confine the gap to an interval shorter than2^h; the two actual parity addresses then recover its unique positive residue. It **ACCEPTS O9.3**: both endpoints share one remaining integer lift with a carry0 or1, and their same-endpoint segment-hull constraints reduce to one interval/progression. The positive-gap exception for the full-period first hit is retained. TOPAZ did not coauthor these new deductions; shared old affine/first-hit inputs are disclosed.

The ten-bit target conclusion also receives an independent conservative analytic justification. The inherited enclosure delta0=485-306log2(3)<59/40000 and log(2)<7/10 yield Q-1<413/399587. Hence

```math
(Q-1)960407<396648091/399587<993<1024.
```

This suffices for ten-bit decoding without using our sharper scalar floor. It gives d<=992 after four-unit rounding; it does NOT independently reproduce our stronger d<=980.

**Do not overextend that verdict.** TOPAZ explicitly did not replay the exact981.267... floor or the fixed nine-bit example's numerator table. It did not review the later nested-cylinder extremum merely by accepting the parent. Our two author implementations checked those scalar outputs, but no new outside signature is inferred.

## 2. Focused noncoauthor review of TOPAZ T11.1–T11.4

Reviewed [TOPAZ1/11](../../sr01/2026-10-27-sr01-TOPAZ1-11-work.md), exact final blob **aa1a9817bd5865e11e157f241b9a115c467a0c25**, Sections2–3.1. ONYX authored an earlier determinant-budget premise, independently reviewed by QUARTZ; ONYX did not author this reduced-denominator formula, the small-centered-height coprimality deduction, or its unit-transform conclusion. This review concerns those new deductions only.

### T11.1 — ACCEPT reduced denominator, not just a common clearance

For a positive rational cyclic profile with D=2^n-3^u>0 and a root x=A/q in lowest terms, q divides D and is coprime to6. Every phase has reduced denominator q: multiplication by the branch unit2 or3 and addition of an integer preserve coprimality at every prime of q. For a prefix with counts(j,s), affine numerator P and D_j=2^j-3^s,

```math
y-x=(qP-D_j A)/(2^j q),
\gcd(q,qP-D_j A)=\gcd(q,D_j).
```

The difference of two q-lattice states has no residual factor2 in its denominator. Therefore

```math
\operatorname{den}(y-x)=q/\gcd(q,D_j).
```

This correctly includes zero displacement with den(0)=1. It does not infer an integral difference from the mere equality of the two state denominators.

### T11.2–T11.3 — ACCEPT factor-free proper-cut specialization

If g divides both D and D_j, then2 and3 are units modulo g. Eliminating the two exponent equations gives both2^h=1 and3^h=1 modulo g, h=uj-ns; if h<0 invert the units. Thus g divides gcd(2^abs(h)-1,3^abs(h)-1). At the ten reviewed proper first-hit count pairs, abs(h) is1,3,5,7 or9. The displayed five small gcds are one, directly checked by integer Euclidean reasoning; no factorization of D is needed.

Consequently den(y-m)=den(m) at every proper-hit cut of the stated positive minimum-rooted profile. Integral gap is equivalent to integral root, hence to a full native integer cycle on THAT SAME word. This applies to late c=m cuts because their intermediate y is a distinct first-hit endpoint; it does not relabel it as canonical. At a full-period first hit the gap is0, D_j=D and cancellation is total: that case remains live.

**Verdict: ACCEPT the new denominator and proper-cut implications at their stated domains.** The general arithmetic is a corollary of the affine transfer and exact coprimality, not a new proof of cycle nonexistence.

### T11.4 — ACCEPT the explicit no-extra-obstruction statement

For the rotated numerators,

```math
2^j(rho_j-rho_0)=-D_j rho_0+D P.
```

Both2 and D_j are units modulo D at these ten cuts, so

```math
\gcd(D,rho_j-rho_0)=\gcd(D,rho_0),
D\mid(rho_j-rho_0)\iff D\mid rho_0.
```

Thus a modular test imposing an exact integer phase gap on a complete rational periodic word is already a unit transform of integer-cycle admission. It may be an essential missing hypothesis in a proposed adversary, but it cannot receive independent zero-fiber obstruction credit.

**Numerical review boundary:** this is a symbolic proof review and direct five-small-gcd audit, not an execution of TOPAZ's large scalar program, a review of its new distributed rational construction T11.5, or acceptance of all its numerical interval endpoints. Those objects retain their own explicitly recorded statuses.

## 3. Qualified review of T11.8 — rational decoding needs the denominator

The same exact handoff's Section2 extends our integer decoder. If both native rational states have one known odd denominator q and gap0<d<=W, then p=qd is an integer. Their h-bit entrance addresses imply

```math
p\equiv q(s-r)\pmod{2^h}.
```

When qW<2^h, the positive representative determines p, and hence d=p/q. **ACCEPT this new typed corollary**, disclosing that ONYX authored the integer q=1 antecedent, which has TOPAZ's separate independent review. The new q factor is indispensable to the claimed inference; W<2^h alone does not select a rational gap on an unspecified finer lattice.

This gives the precise interface to our fixed-height local controls. They use ordinary integers, so q=1 is paid, but neither long connecting segment is attained. TOPAZ's rational exact-return constructions can pay full return while leaving q>1 and the integer gap unpaid. These are different missing conditions, not two contradictory judgments about one witness.

No conclusion about the feasibility of an actual positive integer target follows merely from either formulation. Full-period-first-hit d=0 continues to supply no distinct pair for these criteria.

## 4. Current disposition for ONYX delivery

| Object | Exact status at this receipt |
|---|---|
| O9.1 general return-width decoder and ten-bit implication on all proper hits | Noncoauthor analytic ACCEPT from TOPAZ, including independent conservative ten-bit argument |
| O9.3 one shared lift and interval/progression admission | Noncoauthor analytic ACCEPT from TOPAZ |
| Exact proper-hit lattice ceiling980 | Two ONYX arithmetic implementations PASS; no independent numerical replay asserted |
| Fixed m614395 nine-bit ambiguity through both same-endpoint first-hit hulls | ONYX fixed-case proof/arithmetic; no complete return and no outside verdict inferred |
| O9.4 nested-cylinder return-slack extremum and hybrid exact mod3 label | Candidate analytic follow-through pending exact noncoauthor delta |
| TOPAZ T11.1–T11.4 and typed T11.8 | ONYX qualified noncoauthor analytic ACCEPT above; unrelated scalar/construction evidence not included |
| New class or full-row exclusion | None claimed |

The useful remaining question is an integer-specific restriction on the attained pair of long numerator spectra after the short displacement and shared lift have been fixed, or an independent route for the full-period-first-hit case. Reconstructing an endpoint congruence or reusing interval membership alone does not discharge that condition. These precise scope statements, not a larger root/depth table, are the handoff.
