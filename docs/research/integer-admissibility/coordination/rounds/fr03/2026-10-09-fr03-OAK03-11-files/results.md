# OAK03 / FR03 / 11 — NC85 complete bounded exact-output summary

- Prerecord: [run.md](run.md), published in commit f32157ab5906df3747a140b7fa0920d9b50bf2c1 **before** execution.
- Source: [nc85_probe.py](nc85_probe.py), Git blob b81dd171f271e6dc0b48e3d4db7f4c366c0f77d5, exactly matched by local \`git hash-object\` before execution.
- Local environment: Python 3.13.5, standard library only. Executed \`python3 /mnt/data/OAK03_nc85/nc85_probe.py > /mnt/data/OAK03_nc85/results.json\`. Exit 0. Source SHA-256 \`114c154adb6bf6fd0327bad1e5c664fa9d8f98b571f3a0fb474ace3f3c23d293\`; full local JSON stdout SHA-256 \`41ea3dd0669b027c944b2bd9377d4c2a7793348cd27f4062bda1b3745d1144e1\`. No installation, external jobs, sampled trajectories or random search.
- **Scope:** original genuine selected ARR10/11, one common licensed root, accepted R6 parameters and H85 code; numeric table is upper capacity not a realizability computation.
- **Regressions passed:** \`N(41,7)=353630,\ N(41,8)=843944\`; BIRCH GCW85 old \`B49=190107935/16\`, \`B50=1073201355/128\`. For every \`36<=ell<=63\` and *every* admissible renewal r, two exact independently expressed NC85 capacities (NC5 direct nested increments and NC6 summation by parts) agree; all increments nonnegative; full \`B^NC\` is nonincreasing across all 28 lengths.
- **Compulsory selected lower bound:** \(W(\mathcal A_{\ell_*})>145893750/17\approx8581985.294\).

| ell | Exact NC85 upper-capacity ceiling | Fires strictly? |
|---:|---:|:---:|
| 36 | 157719646 | no |
| 37 | 124057248 | no |
| 38 | 97136446 | no |
| 39 | 75687795 | no |
| 40 | 58752689 | no |
| 41 | 45344484 | no |
| 42 | 34913665 | no |
| 43 | 26677478 | no |
| 44 | 20269264 | no |
| 45 | 15325993 | no |
| 46 | 11502338 | no |
| **47** | **8614915** | **no** |
| **48** | **6380024** | **yes** |
| 49 | 4701335 | yes |
| 50 | 3448518 | yes |
| 51 | 2502816 | yes |
| 52 | 1812066 | yes |
| 53 | 1293013 | yes |
| 54 | 920266 | yes |
| 55 | 654713 | yes |
| 56 | 456053 | yes |
| 57 | 318026 | yes |
| 58 | 216108 | yes |
| 59 | 147534 | yes |
| 60 | 102047 | yes |
| 61 | 67074 | yes |
| 62 | 44748 | yes |
| 63 | 28197 | yes |

**Exact threshold checks.** \(B_{48}^{NC}=145693989508836221303906172314486994037276662296581037/22835963083295358096932575511191922182123945984<6380024<145893750/17\). \(B_{47}^{NC}=98364933254824358543730625386330794967033101785906813/11417981541647679048466287755595961091061972992\) is above compulsory threshold, with ceiling 8614915. Thus the new strictly firing entire interval starts at ell=48, conditional only on the mathematical soundness of NC85's same-source bound, not on numerical heuristics.

**Largest ell47 residual exact nested budget slots:** (r,q,number of codes of minimum excess b=q, ceiling of their weighted NC contribution): (47,8,319770,316787), (47,10,1144066,283348), (46,9,817190,269855), (47,9,497420,246390), (45,10,1961256,215884), (45,8,490314,215884), (46,8,319770,211191), (46,11,2496144,206072). The capacity misses the genuine compulsory mass by only about 32930, so these are priority probes for **additional same-source physical/root/word/reset restrictions**, not grounds for declaring a cycle.
