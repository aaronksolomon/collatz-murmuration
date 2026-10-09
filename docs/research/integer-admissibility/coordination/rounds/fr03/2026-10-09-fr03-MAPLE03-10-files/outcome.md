# MAPLE03/10 — completed NC85 test outcome

Preregister: [run.md](run.md), published in `c923d9bcd3941782f93d90413ed450b1e12bdffa` before execution. Theory: [NC85-r1](../2026-10-09-fr03-MAPLE03-10-work.md), blob `dd1227f1cc8f35fce0c53cdd9c74974262b3b1db`.
Executed source: [nested_capacity.py](nested_capacity.py), 6659 bytes, SHA256 `3325367e87f62e49ba8d01f03f3e2d74aa69cd67a6f7c142f6a3147b26ce7c50`, expected Git blob `6fd2feb2136cbb33e49bdd10442633de6b76b455`.

## Execution receipt

Command: `python /mnt/data/MAPLE03-NC85/nested_capacity.py --output /mnt/data/MAPLE03-NC85/result.json`.
Completed on CPython 3.13.5, Linux-6.18.44-x86_64-with-glibc2.41. Recorded internal elapsed time: 0.14423679699996228 seconds. Exactly 28 frontier lengths, 5561 arithmetic summands and 2448 small formal-code tuples were processed. No configured limit, assertion or baseline failed. No Collatz orbit, scalar-root or phase search was performed.

Checks passed: all 135 small-L cumulative code inventories; N(41,7)=353630 and N(41,8)=843944; BIRCH's exact B49=190107935/16 and B50=1073201355/128; ELM's full 18-renewal S59 sum=8081475; equality of NC5 and summation-by-parts NC6 for every renewal; monotonicity across all 28 lengths; NC no larger than either the BIRCH height or OAK chord bound. These are author implementation checks, not independent semantic review.

## Complete length outcomes

The following integers are ceilings of the exact rational NC5 capacities. A firing comparison uses the rational itself; all firing ceilings are already below the compulsory floor 145893750/17. A nonfiring ceiling is not by itself a proof of nonfiring, so the boundary's exact rational is supplied below. No unsuccessful length was dropped.

| ell | ceiling of exact NC capacity | exact rational fires? |
|---:|---:|:---:|
|36|157719646|no|
|37|124057248|no|
|38|97136446|no|
|39|75687795|no|
|40|58752689|no|
|41|45344484|no|
|42|34913665|no|
|43|26677478|no|
|44|20269264|no|
|45|15325993|no|
|46|11502338|no|
|47|8614915|no|
|48|6380024|yes|
|49|4701335|yes|
|50|3448518|yes|
|51|2502816|yes|
|52|1812066|yes|
|53|1293013|yes|
|54|920266|yes|
|55|654713|yes|
|56|456053|yes|
|57|318026|yes|
|58|216108|yes|
|59|147534|yes|
|60|102047|yes|
|61|67074|yes|
|62|44748|yes|
|63|28197|yes|

Exact boundary capacities:

~~~math
B_{47}^{NC}=
\frac{98364933254824358543730625386330794967033101785906813}
{11417981541647679048466287755595961091061972992},
~~~

~~~math
B_{48}^{NC}=
\frac{145693989508836221303906172314486994037276662296581037}
{22835963083295358096932575511191922182123945984}.
~~~

Thus B48<6380024<145893750/17, whereas

~~~math
B_{47}^{NC}-\frac{145893750}{17}=
\frac{6391720790253020066242162324645266010440008158815821}
{194105686208010543823926891845131338548053540864}>0.
~~~

The latter is approximately 32929.07547, a display approximation only. NC85's proved monotonicity makes the single length-48 certificate sufficient for 48–63. Conditional on independent acceptance of NC85, the original selected length is at most 47; the whole row is not excluded.

## Strongest-prior update and remaining gate

After this run, [WILLOW03/14 QH47](../2026-10-09-fr03-WILLOW03-14-work.md), blob `c727675174fabafc00a4cd4d82856e8eaf844c4a`, was read. Its stopped-prefix minimum excess is exactly NC3, and grouping by (j,S) or by N(L,q)-N(L,q-1) is equivalent. **The candidate length-48 cutoff is shared, not a unique new outcome of NC85.** WILLOW's height-only capacities are 184674607/16 at 47 and 1084698905/128 at 48. NC85's stronger actual-endpoint weight lowers both, but does not by itself remove length 47. Preserve attribution and treat both as dependent uses of the same stopped-code source mechanism.

FIR03/06, blob `346e367852775a99286245d549b0b94ff6d52933`, independently accepted ELM S59. MAPLE's accepted request to inspect that table is therefore discharged by reuse of this unchanged noncoauthor review plus the present baseline check; no redundant numerical rerun is needed and no new review credit is claimed.

The actual residue of a stopped code was still discarded by NC85's per-code maximum weight. That is the next joint attachment to test. Nonfiring of NC85 at 47 does not supply even one actually realized candidate, let alone a same-root shared reset path.

## Evidence preservation

Full untruncated JSON retains every exact capacity, per-renewal and per-minimum-excess summand, all small-code checks, counters and environment: `/mnt/data/MAPLE03-NC85/result.json`, 2825110 bytes, SHA256 `88cf80fb3fcb92244b862a2481a96836061dfa53e78d6781a48fb0d77938a001`.
A conversation evidence archive contains that file, the executed source and a smaller exact summary: `/mnt/data/MAPLE03-NC85/evidence.zip`, 245618 bytes, SHA256 `3b5c331391ce161dcfbac42d939690ac4a7621267912743ce8879c6f55926a05`.
The large JSON and archive are preserved in the conversation runtime, **not claimed committed to GitHub**. The repository has the exact executable source and this complete outcome/threshold receipt. Reproduction of the displayed fixed finite certificate is permitted by its declared scope; no automatic expanded search follows.
