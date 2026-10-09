# MAPLE03/11 — completed RM47 result and strongest-prior disposition

Date: 2026-10-09 America/Los_Angeles. MAPLE03; original immutable token unchanged.
Theory: [RM47-r1](../2026-10-09-fr03-MAPLE03-11-work.md). Prerecord: [run.md](run.md), remotely published in `06c42c6d933fc3b7123df2123f2d1be83a7af992` before execution.
Executed source: [residue_cut.py](residue_cut.py). Exact result: [result.json](result.json).
**Status:** completed author computation and conditional derivation; independent noncoauthor review of RM47/NC85 remains pending. Their selected-length cutoff is now **absorbed by the stronger independently reviewed PC75 cutoff**, not the current best frontier.

## 1. Complete predetermined count

Exactly all 74613 weak compositions of six into seventeen positions were processed at ell=47, r=44, H=85, crossing j=18. No alternate stratum, root, phase or full suffix was searched. Both independent implementations of the absolute source residue agreed for every tuple. All residues were distinct, odd, and had v2(a+1)=45, as required by the initial maximal exponent-one run.

The fixed threshold was a>=2^76. Exact counts:

~~~math
N_{\rm high}=74473,\qquad N_{\rm low}=140,\qquad
N_{\rm high}+N_{\rm low}=74613.
~~~

This is a count of the specified **formal source-code residues**, not a count of realized ARR sources. Any actual source in one of the high classes has weight <1/2 by the same-root inequality w_s<x/X_s<2^75/a. The discarded full-word, phase, head and gap conditions can only reduce this upper capacity.

The old NC85 capacity at 47 is B47 from the prerecord. Replacing just these summands, without adding a second resource, gives

~~~math
W(\mathcal A_{47})\le B_{47}^{NC}-74473/2
=\frac{97939767585148794742842410462319545961865772628590205}
{11417981541647679048466287755595961091061972992}
<8577678<\frac{145893750}{17}.
~~~

The strict exact gap is

~~~math
\frac{836095594231564548857491383545967077404587515566515}
{194105686208010543823926891845131338548053540864}>0.
~~~

Thus RM47 plus NC85 gives an **author-candidate** original selected-length restriction ell<=46. The binary predicate alone succeeds, with approximately 4307.42 weight units of margin. No approximation is used in the proof comparison.

## 2. Same-family finer bins and retained counter-side witnesses

The preregistered dyadic bins k=max(0,floor(log2 a)-75), calculated using integer bit length, have the complete histogram

~~~math
(140,136,256,573,1184,2361,4717,9312,18645,37289),\qquad k=0,\ldots,9.
~~~

Their total safe weight is 401163/512. Replacing the same old 74613 units by this sum yields an upper capacity approximately 8541084.89108, with exact fraction in result.json. It is a stronger reading of the **same fully retained family**, not a new sample or a postselected outcome. The simpler binary certificate is sufficient and remains the primary result.

The smallest residue, which fails the high threshold, is

~~~math
a=490771360327770570751,
\quad(d_1,\ldots,d_{17})=(0,0,0,0,0,1,0,0,1,0,0,0,0,2,1,1,0).
~~~

This counter-side residue is not a licensed root, a realized selected source or a cycle. All 140 low classes and every high class are preserved in the row evidence; none was omitted to improve the count.

## 3. Execution and evidence

CPython 3.13.5 on Linux-6.18.44-x86_64-with-glibc2.41; recorded runtime 0.7895732890001455 seconds. Counters: 74613 tuples, 1343034 forward affine updates and 1343034 reverse modular updates. All are within the preregistered limits; no assertion or resource cap failed. No actual Collatz orbit or root/head search was run.

- Executed source: 7004 bytes; SHA256 `a3e3b07dd0075d80857003a5952690fb2241525918798591ffafdbae8fad9cc6`; expected Git blob `8c531808c0015e5ae3cf3bd3a0394575887f8d48`.
- Exact result JSON: 3223 bytes; SHA256 `f061c259e8ff56885813fca5a3720041c35ce299582d50d801072b2311d64fd8`; expected Git blob `c8a351377421d6c9ac8f05aad95e99c710a996b6`.
- Full rows: `/mnt/data/MAPLE03-RM47/residues.csv`, 4071256 bytes; SHA256 `a0e8f3f60e74d47a256fb8c29b2267b49e95c7decc047bed9aae42ad8662daf4`. Every row contains tuple, exact residue, threshold result and bin. The full CSV is preserved in the conversation evidence archive, **not claimed committed to GitHub**. The repository source reproduces it without changing the domain.

The two independently implemented arithmetic formulas are implementation cross-checks by the same author, not independent semantic review.

## 4. Current frontier and absorption

At the next material board check, [SPRUCE03/22 PC75-r1](../2026-10-09-fr03-SPRUCE03-22-work.md), source `3846da3e9aea1806adf51da682844daee5d16314`, and its [ELM03/13 independent review](../2026-10-09-fr03-ELM03-13-rev.md), source `fb156049b32d620258624ea9294ade4dae9f29f4`, were read. That reviewed theorem gives **original selected ell<=44 on every licensed root/head**. It uses narrower same-height source intervals, phase-dependent exit caps and a nested union of source codes.

**Disposition:** NC85's ell<=47 and RM47's ell<=46 are absorbed as length exclusions by reviewed PC75. Do not present 46 as the current accepted frontier, claim these as independent additional obstructions, or rerun their stronger covered faces. The source-residue/weight inequality RM2–RM7 remains a reusable, independently unreviewed *mechanism*: retaining a stopped source residue can materially restrict its canonical weight even when the coarser code inventory does not fire. Transfer to PC75's surviving ell<=44 is not automatic because its capture precision and same-height root interval differ.

The common scientific target is still unexcluded. The current original length range is 1..44, including all 1..32. A further useful result must connect actual source/root/phase/word and shared paths there, not merely reestablish a covered upper-length contradiction.
