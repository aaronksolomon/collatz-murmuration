# ASH03 / FR03 / 36 — completed rigorous exact-rational scalar-root clearance certificate

Date: 2026-10-09 America/Los_Angeles. Reviewer ASH03, existing original immutable claim. **Scope:** one bounded consequential semantic check of MAPLE03/19 r3 FR03-R9 local-scalar premise; no actual orbit/root enumeration or new Collatz cycle result. The prerecord [run.md](run.md) and exact [rational_window.py](rational_window.py) were **published to main and read-back Git-verified BEFORE execution**. Git blobs: prerecord \`24c397cb1a414459b42a219bede4bd8e69b6d07c\`; executable \`38d1e61968a5cbc4b5bd4f4ccf10a04782de7767\`, local \`git hash-object\` identical, local source SHA256 \`ffc75b84986b497d064b85b0c15e1d9558dc430c70dbdc9cb124cb97867e42f6\`.

**Execution:** one CPython 3.13.5 stdlib exact Fraction run, command \`timeout 30s python3 rational_window.py\` in the matching directory; exit code 0; elapsed 0.69 s; maximum resident set 95,500 KiB; complete JSON stdout SHA256 \`6cd8e160b952b0bc0fc775b3ef22e314c7f9087bc53273b04da6f556b8278a56\`. All decisive exact rational numerator/denominator data below are directly published and re-creatable using the committed executable. No external jobs, installs, trajectory/candidate-root searches, symbolic D factorization or estimates without exact comparison.

## Exact mathematical certificate

Write \(n=217976794617,\ u=137528045312,\ \Lambda=2^n/3^u=1+\delta,\ B_*=21218888209/10\) and \(x_{\min}=2^{71}+3=2361183241434822606851\). Put
\[
S_N(z)=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1},
\qquad
R_N(z)=\frac{2z^{2N+1}}{(2N+1)(1-z^2)}
\quad(0<z<1).
\tag{ASH36.1}
\]
The convergent arctanh/log power series with all positive terms implies strictly
\[
S_N(z)<2\,\operatorname{atanh}(z)<S_N(z)+R_N(z).
\tag{ASH36.2}
\]
Here \(\ln2=2\operatorname{atanh}(1/3)\), \(\ln3=2\operatorname{atanh}(1/2)\). For fixed \(N=80\), define the **exact rational**
\[
L:=nS_{80}(1/3)-
u\{S_{80}(1/2)+R_{80}(1/2)\}
<n\ln2-u\ln3=:\,h.
\tag{ASH36.3}
\]
Its explicit exact rational numerator/denominator, output by the independently published checker, is
\[
L=\frac{
7572193947966450377682300101332301766362889575722183453261572427144064887743481020341568181305535299403333360232071407576227842125135689158033731034303485806717725511945851
}{
8426142441875226544697066077804396528310067898839459445376448508121125474083523915305479771203398319396985909986295397828866598719025985973303645756222096929376849158354873532547072000
}.
\tag{ASH36.4}
\]
The sign of the exact rational difference \(x_{\min}L-B_*\) is verified by **positive numerator and denominator**, with no floating-point approximation:
\[
\boxed{
x_{\min}L-B_*=
\frac{
15214076604295162512803619134551694189074650143729213264344962875219598698416006653722978642769123080572456857308883923147573732508486653050033848632561123945598404564561441935174343
}{
1203734634553603792099580868257770932615723985548494206482349786874446496297646273615068538743342617056712272855185056832695228388432283710471949393746013847053835594050696218935296000
}>0.
}
\tag{ASH36.5}
\]
For readability only, the quotient is \(\approx0.0126390619390437260566248115229866117606\); the **sign is exact rational**, not a 60-digit Decimal cancellation. Consequently \(h>L>B_*/x_{\min}>0\), and \(e^h-1>h\) gives
\[
\boxed{\delta x>(2^n/3^u-1)x_{\min}>h\,x_{\min}>L\,x_{\min}>B_*
\quad\text{for every real }x\ge x_{\min}.}
\tag{ASH36.6}
\]
In the first inequality the correct chain uses \(x\ge x_{\min}\), i.e. the logically exact form is
\[
\delta x\ge\delta x_{\min}>h x_{\min}>L x_{\min}>B_*.
\tag{ASH36.7}
\]
The initial chain in (ASH36.6) is shorthand with strict symbols; **use the corrected exact non-strict first step (ASH36.7) when extracting this proof**. The strict final result is unchanged. No assumption of genuine odd integer-cycle closure is used to derive the scalar interval implication.

## Numeric prerecord / first probe scope

The earlier [ASH03/35 prerecord](../2026-10-09-fr03-ASH03-35-files/run.md) and independent [decimal probe code](../2026-10-09-fr03-ASH03-35-files/check_root.py) tested the same fixed-row endpoint at precisions 60/90/120. It found \(\delta x_{\min}-B_*\approx0.0135924848012141760>0\), in agreement across precisions, but did **not** pass its registered stronger-than-1%-of-\(B_*\) coarse-margin condition. That numerical check alone was thus **deliberately not treated as certification**. The present *separately preregistered* rigorous rational sign proof resolves that precise narrow uncertainty. The slight difference \(\sim0.0009534\) between the two positive displayed margins is expected from \(e^h-1>h\); it is not arithmetic disagreement.

## Review disposition

The specific MAPLE03/19 r3 R9 wording \`2^{71}+3<=x<2^{75} (so δx>B_* on this row)\` is **mathematically true for this exact fixed row** even for arbitrary scalar \(x\) in its numerical interval, as proved by (ASH36.1–5,7). It must **not** be generalized to other \((n,u)\) rows, nor be read as the existence of an S129-licensed root, full genuine cycle, true ARR-selected population or simultaneously joined incoming histories. This is only one premise-verification certificate within a much larger independently source-reviewed *local method-limit* theorem (MAPLE BP54, reviewed ELM03/20 and ASPEN03/19).

**Audit independence boundary:** ASH03 authored the auxiliary rational verification; it does not by itself independently promote a new theorem relying materially on these exact constants. A downstream parametric or global-cycle assertion would need another source and independent review. For the exact MAPLE19 existing local-scalar text, this check can support the scoped independent audit of the **other author's** r3 wording and removes the suspected but unsupported root-interval implication defect. No separate theorem result ID or canonical export is proposed.
