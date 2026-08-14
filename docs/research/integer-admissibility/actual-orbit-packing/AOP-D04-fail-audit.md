# AOP Direction-04 Fail-First Return Audit

Date: 2026-08-14

Status: claim-level audit and promotion record for `AOP-R36`--`AOP-R40`

## 1. Disposition

| Claim | Audit status | Disposition |
|---|---|---|
| Restoration bootstrap and critical-window incompatibility | proved at the stated independent-matching scope | `AOP-R36` |
| Independent-matching maximization transfers the actual orbit profile | false implication | recorded explicitly in `AOP-R36`; no arithmetic transfer |
| Balanced coefficient-ballot prefix persists by interval length | proved, subject to the displayed content quotas | `AOP-R37` |
| Six-row radius discrepancy is a counting error | false alarm | the probe enumerated proper coefficient-ballot prefixes; the unrestricted word $\mathsf B\mathsf A^{R-1}$ is pruned at radius $2$ |
| Deep-tail gap and profile-to-defect bridge | proved | `AOP-R38`; equality family restricted to $0\le S\le\lfloor b/2\rfloor$ |
| Relative matching stability on the sharp depth face | proved after typing the claim skeleton-by-skeleton | `AOP-R39`; implies a max-over-profile comparison, not a minimum over optimizer skeletons |
| First-hit delay-magnitude cone | proved | `AOP-R40` |
| Terminal-even numerical floor | valid but already implied by `AOP-R12` and `AOP-R27` | no duplicate result |

## 2. Counting and radius audit

The root-window probe's radius is the literal number of optimizer-prefix
symbols in `AOP-R35`. Its enumerated language is $\mathcal P_R(a,b)$, so it
retains only proper coefficient-ballot prefixes. The unrestricted
minimum-modulus word

```math
\mathsf B\mathsf A^{R-1}
```

fails the ballot inequality already at its radius-two prefix. Therefore its
unrestricted modulus $12\cdot4^R$ does not constrain the final two reported
ballot-pruned exclusions.

An independent exact replay gives:

| $u$ | balanced persistence | unrestricted first possible miss | reported ballot exclusion |
|---:|---:|---:|---:|
| $72{,}057{,}431{,}991$ | $25$ | $34$ | $34$ |
| $137{,}528{,}045{,}312$ | $27$ | $36$ | $36$ |
| $890{,}638{,}885{,}193$ | $28$ | $38$ | $38$ |
| $1{,}643{,}749{,}725{,}074$ | $29$ | $38$ | $38$ |
| $2{,}396{,}860{,}564{,}955$ | $29$ | $39$ | $38$ |
| $3{,}149{,}971{,}404{,}836$ | $29$ | $39$ | $38$ |

Thus there is no off-by-one convention and no contradiction in the stored
counts. The final two rows miss before the unrestricted threshold only
because the relevant least-modulus unrestricted prefix is inadmissible in
the tested language.

## 3. Scope repairs

For a tail profile, monotonicity requires
$B_2^{(S)}=b-S\ge B_3^{(S)}=S$. Hence the returned equality family

```math
B^{(S)}=(z,b-S,S,0,\ldots)
```

exists exactly in the declared band $0\le S\le\lfloor b/2\rfloor$.
The inequality $E_X(B^\star)-E_X(B)\ge S(B)\delta_X$ itself is global.

For relative matching, changing a declared depth-$S$ skeleton constructs one
optimizer skeleton and transports all unchanged assignments. The proved
statement is therefore

```math
\forall\mathcal S\text{ with }B(\mathcal S)=B^{(S)},\quad
\exists\mathcal S^\star\text{ with }B(\mathcal S^\star)=B^\star
```

with the stated capacity separation. Taking maxima yields the profile-level
comparison. It does not yield a lower bound for every optimizer skeleton and
does not transport an actual root or recurrence.

## 4. Exact verification

The durable verifier recomputes directed $u\varepsilon$ enclosures, integral
return ceilings, both persistence conventions, the six reported radii, and
all tail profiles for $(u,z,X)=(8,5,174)$ and $(11,7,174)$. It checked $18$
and $49$ profiles respectively. Artifacts are recorded in
`working_data/actual-orbit-packing/d04-fail-verify-01/` and summarized in
[`prompts/AOP-D04-fail-audit-return.md`](./prompts/AOP-D04-fail-audit-return.md).

No full repository test suite was run.
