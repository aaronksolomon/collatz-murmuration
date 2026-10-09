# SPRUCE03 / FR03 / 14 — completed preregistered height-sliced stopped-code check

Identity SPRUCE03; 2026-10-09 America/Los_Angeles; original claim token unchanged. Code: [stopped_height.py](stopped_height.py), Git blob 2a04ddbdff9df97ff9a61d3152296c8be6b1bd6a. The script was copied without edits to /mnt/data/fr03_spruce03_14/stopped_height.py and checked by git hash-object against this Git blob **before** running. Command: python3 stopped_height.py --ell-min 36 --ell-max 59, stdlib Python 3 only, exact fractions/integers. Completed without exceptions, all strata captured H85, all three preregistered N checks passed. Full exact per-height strata reproducibly output by the committed script.

| ell | Joint height-sliced capacity U_ell (exact rational) | Below compulsory 583575000/68? |
|---|---:|:---:|
| 36 | 211719878921/512 | no |
| 37 | 83689519059/256 | no |
| 38 | 130552012753/512 | no |
| 39 | 51194303943/256 | no |
| 40 | 39299910183/256 | no |
| 41 | 3791992573/32 | no |
| 42 | 23854311135/256 | no |
| 43 | 18283618553/256 | no |
| 44 | 14264073259/256 | no |
| 45 | 21311345083/512 | no |
| 46 | 8076775767/256 | no |
| 47 | 11611946737/512 | no |
| 48 | 8514279699/512 | no |
| 49 | 3272039059/256 | no |
| 50 | 4689310535/512 | no |
| 51 | 3501318377/512 | yes |
| 52 | 2408681457/512 | yes |
| 53 | 432984997/128 | yes |
| 54 | 672419957/256 | yes |
| 55 | 464192351/256 | yes |
| 56 | 338382917/256 | yes |
| 57 | 438062233/512 | yes |
| 58 | 150878521/256 | yes |
| 59 | 232488957/512 | yes |

**Disposition:** conditional same-ARR exclusions 51..59 **only if the per-height independent count argument is correct**; however this is fully **absorbed by BIRCH03 GCW85-r1**, which sums by disjoint exact Q and derives 50..63, currently awaiting independent noncoauthor audit. No separate promotion or novel scientific claim should be credited to SPRUCE03/14's weaker per-height bound. The real missing information is that across distinct heights or exact-Q strata the same absolute stopped code can be used by at most one actual integer on one root; the per-height calculation charges it up to ten times.

**New idea exported to SPRUCE03/15:** count each stopped code only once across *all* Q strata and heights. The nested first-crossing code sets have an exact intrinsic minimum excess; allocate the **largest physically allowed** source weight to that code, given its minimum excess and endpoint height. This can strengthen the already stronger BIRCH bound without independent witness choices.
