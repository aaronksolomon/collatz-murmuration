# PINE03/10 — exact fixed-point phase-coherence capacity: retained evidence

2026-10-09 America/Los_Angeles. Owner PINE03; immutable claim \`PINE03-20261009-c57009c4c1040587198b599693ea9e8b\`.

## Status, input and revision history

**Status:** mechanically completed candidate finite exclusion certificate, with analytic outer inclusion; independent code/semantic/source audit **pending**. Not a proof of the complete frontier-row cycle exclusion.

Original original-row reset face: R=53, G=37, r=20, ell=33, Q=4, 20 initial zero-gap exponent-one letters and 33 positive exponent letters e=2+d, sum d=4; one hypothetical genuine cycle/root, its actual canonical interval, and next reset Y=3 mod4. This face is forced if ELM03's genuine high-Q synchronized eleven-earlier-start carrier has R=53, even if its next reset changes mechanical cell: its ARR cone gives ell>=33,Q>=4, and r=53-ell, hence 5(ell+Q)<=188, so ell+Q=37, ell=33,Q=4. Since 53z=31u+a, a=414308493, the actual mechanical count C is 31 or 32, and the endpoint height L_w=h+C-37>=0 forces h>=6 or >=5, respectively.

The first script \`capacity_probe.py\` had a tuple-order bug in the **joint phase-arc** routine. The first script's joint outputs are invalid. \`capacity_probe_r2.py\` corrected that mistake, preserving exact word/interval results. The final \`capacity_cert.py\` replaces decimal logarithms by rigorously outward-rounded atanh rational intervals. \`capacity_cert_r4.py\` extends the same verified domain to the essential h=5 branch. All runs were preregistered in [run.md](run.md), with r2 and r4 corrections recorded before their execution; the original 09/other-project run remains separate.

Authoritative final source: [capacity_cert_r4.py](capacity_cert_r4.py), Git blob \`d5815073b39195555e86807b26ddecb3a4fb0cd2\`. The exact local copy's \`git hash-object\` was separately checked to match. The program uses only Python 3 standard library and exact integer arithmetic; **no network, external paid job or installation**.

## Exact outcomes of the retained r4 certificate

The program visits precisely \`binom(36,4)=58905\` complete ordered excess vectors; all 58,905 source residues mod \`2^92\` are distinct. Only **474** least residues fall into the deliberately broad global source band. Their increasing integer list has SHA-256

\`5d42e1f3a0ee5af67c18d488f460effbc79fba0a02e2317189910453a228a406\`

where the digest is over decimal X followed by newline, sorted increasingly. The atanh phase enclosure's largest measured scaled width is 39,651 units at scale \`10^20\`, far smaller than the deliberately allowed error \`10^10\` units. The acceptance arc is enlarged from the genuine necessary \`<1/4\` to \`<1/4+2*10^-10+10^-20\`; this only permits **more** candidates.

| Common source height h | Broad eligible residues | Maximum in one permitted **integer** source span | Maximum additionally sharing **one** enlarged circular phase arc |
|---:|---:|---:|---:|
| 5 | 19 | 3 | **2** |
| 6 | 40 | 3 | **3** |
| 7 | 102 | 6 | **4** |
| 8 | 217 | 9 | **6** |
| 9 | 465 | 14 | **9** |

The height-9 width-only relaxation allows **14**, so the additional root-free joint phase restriction is necessary to reach the exclusion threshold 11. The code supplies concrete largest-survivor word-position and source-integer lists, not merely these counts; these surviving lists are **not** claimed to have true rooted phases or paths.

## Sound finite-to-genuine argument

1. **Whole-word to one source.** The true affine block formula with next reset \`Y=X_w=3 mod4\` fixes
   \`X=[(3*2^90-rho(e))*3^(-53)] mod2^92\`. Each actual source has \`0<X<Lambda2^85<2^86<2^92\`, so its integer is necessarily the sole least positive residue. The 58,905-word list includes *every* possible ordered excess vector on this label. Arithmetic candidate status does not imply word realization.
2. **One cell/root/height means one interval.** Every true source of common height h in any one of the original 56 ordinary factor cells lies in its *same canonical root's* true interval \`I_{C,h}\` with
   \`diam(I_{C,h})<Lambda*x*2^h/35<2^(75+h)/34\`. Global root/head restrictions could shrink this interval only. The code overapproximates all possible integer intervals of that width, rather than choosing favorable root values.
3. **One orbit has one phase origin.** FR02 R1's increasing closure clock implies, for all actual phases \`s<t\`, the lifts
   \`f_t=u log2(X_t/x)-uL_t-q_t=u log2(1+theta_t)-t log2 Lambda\`
   satisfy \`|f_t-f_s|<u log2 Lambda<1/4\`. Thus all true integer sources' fractional parts \`{u log2 X}\` fit in one circular arc of width \`<1/4\`. No separately chosen phase origin per word is permitted. The fixed-point algorithm deliberately enlarges this arc.
4. **Finite exhaustive upper count.** For each possible lowest source X of a genuinely simultaneous set, the program slides an interval of width larger than its actual source cell. Within that interval it scans every circular arc of length larger than allowed in (3), using only exact integer fixed-point phase enclosures with outward errors. The maximum in the entire overapproximation is at most 9, uniformly h=5..9. The decimal exploratory arc is not used in this certificate.
5. **Conditional transfer.** ELM03-SX1/SX2's 11 matched inversions have eleven *distinct earlier actual* sources on one original ARR-selected population, common fixed root, common height and factor cell, and common actual (r,ell,Q,C). If their R were 53, the unchanged true original-scale cone forces the exact face above; genuine endpoint legality forces h in 5..9. At most 9 such actual integers can share the necessary same-root interval/phase arc, contradiction. Therefore **conditional on the 11-pair theorem, its synchronized common earlier-reset length cannot be R=53**. This removes that aggregate label, not all individual R53 blocks and not the fixed frontier cycle.

## Error certificate and finite-verification scope

For rational \`m=X/2^k\` in [1,2), put \`t=(m-1)/(m+1)<=1/3\`. The exact identity \`ln m=2 sum_{j>=0} t^(2j+1)/(2j+1)\` yields, with N=30 truncated terms, a nonnegative tail bounded by \`9/[4(2N+1)3^(2N+1)]<10^-27\`. Dropping each scaled term to its integer floor at scale \`10^40\` costs less than \`N/10^40<10^-27\`. Therefore the code's lower natural-log integer \`L\` and upper \`L+10^13\` at scale \`10^40\` **rigorously enclose** both ln(m) and ln(2). Outward integer division encloses \`u log2 m\` at scale \`10^20\`; the code asserts every enclosure width is below \`10^10\` units. Since \`u*k\` is an integer, \`{u log2 m}={u log2 X}\`. Inflating by twice the declared error certifies that a true common arc is not accidentally rejected by numerical rounding, even if the interval crosses the origin.

The certificate's finite scope is **one** exponent-word/aggregate face. It does not enumerate all possible ARR sources, all labels, S129 heads, fine phase/cell assignment or global paths; the overapproximation makes those omissions harmless **only for the stated conditional R53 label**. The reliance on ELM-SX1/SX2's unreviewed 11-pair theorem remains a separate proof dependency.

**Independent reviews needed:** one noncoauthor mathematical audit of the clock arc and source-band inclusion, and one independent code/reproducibility check (word numerator parity modulus, full 58,905 inventory, interval coverage, circular scan and atanh error), plus review of ELM's upstream synchronization proof. An author rerun is not independent review.
