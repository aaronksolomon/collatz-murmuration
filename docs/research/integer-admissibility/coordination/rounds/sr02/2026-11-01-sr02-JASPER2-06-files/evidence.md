# JASPER2/06 — Executed fixed controls and evidence integrity

Date: 2026-11-01. Author verification only; not independent replay or proof of an asymptotic conjecture.
The [preregistration](run.md) predates the single execution. The unchanged executed [checker](verify_closest.py) generates the complete native paths and checks its own stored edges; that internal replay is not an independent implementation.

## Outcome of the one registered run

Status **PASS_AUTHOR_FIXED_CONTROLS**, Python3.13.5, elapsed0.004434 seconds. Exactly12 prescribed starts, **1432 generated native transitions**, all12 reaching a first repeated state, zero censored. Each first repetition closes the known1–2 tail and exhausts the future of that PARTICULAR start. No general convergence theorem is used.

Here k is the earliest all-time minimizer; d=T^k(X)-X; a is the odd-source count before k. All errors are nonzero, so the receipt's EXACT_RETURN branch was not exercised. No later value can improve these certified minima because all future states repeat the recorded cycle.

| X | E_* | k | d | a | first descent | whole-orbit peak | transitions to first repeat |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 3 | 1 | 2 | 4 | 8 | 6 |
| 7 | 1 | 8 | 1 | 5 | 7 | 26 | 12 |
| 3643 | 1 | 73 | 1 | 46 | 7 | 9224 | 105 |
| 56 | 28 | 1 | -28 | 0 | 1 | 56 | 15 |
| 1792 | 896 | 1 | -896 | 0 | 1 | 1792 | 20 |
| 458752 | 229376 | 1 | -229376 | 0 | 1 | 458752 | 28 |
| 63 | 2 | 54 | -2 | 34 | 54 | 4616 | 69 |
| 4095 | 173 | 57 | 173 | 36 | 51 | 638468 | 102 |
| 262143 | 18380 | 95 | 18380 | 60 | 89 | 785412368 | 146 |
| 16777215 | 1421084 | 114 | 1421084 | 72 | 113 | 282429536480 | 301 |
| 1073741823 | 90949136 | 114 | 90949136 | 72 | 121 | 205891132094648 | 288 |
| 68719476735 | 3000827861 | 141 | 3000827861 | 89 | 138 | 342320436330725168 | 340 |

The three +1 controls were deliberately selected from known near-return examples; their Q_*=1 is not representative sampling and does not refute an EVENTUAL uniform claim. The six Mersenne starts are a fixed probe, not a theorem about all 2^r-1 or all starts. Their Q values are not even monotone in this six-point sample. The dyadic-lift controls illustrate an analytic complete family described in the parent work, not an inference from three data points.

The path from3643 reaches its closest point3644 at73 after visiting31, whereas its first descent was already at7. Thus first-descent termination would miss the true Q_*=1. For2^30-1 the minimizing time114 precedes first descent121; for2^36-1 it is141 after first descent138. A selected terminal time, first coefficient contraction, first descent and true closest time must be recorded separately.

## Exact receipt on GitHub

[fixed-controls.json.gz.b64](fixed-controls.json.gz.b64) contains **only the exact original closest-receipt.json**, gzip-compressed with mtime0 and base64-encoded with76-column wrapping. Despite the broad basename, it is NOT a container holding the raw paths or stdout. Decode without running any native computation:

```python
from pathlib import Path
import base64, gzip, hashlib
encoded = Path('fixed-controls.json.gz.b64').read_bytes()
receipt = gzip.decompress(base64.b64decode(encoded))
assert hashlib.sha256(receipt).hexdigest() == (
    '97e45076bf76aee0da2abb2235c3849aa529f638ecff424d73583ce488b7e64f'
)
Path('closest-receipt.json').write_bytes(receipt)
```

Verified encoded blob: **bc386fe2bef1fc96b35716e3cc4e678ef76a278f**,3850 bytes; SHA256 **aadc99a2ecc19397f249209e318fa7c0233b0c722b62c0dc3d0045809c00d4e4**. The local gzip/base64 decode was compared byte-for-byte to the original receipt. The remote blob SHA equals the Git blob computed from those exact local encoding bytes.

Two earlier publication serializations at commits e5f85f5a567cda7359e4d30e498812f364ccdc8a and03b4c9f69ba6285073cbb5ff3ec273162ce4f3db were not accepted as valid evidence; their integrity mismatch was corrected in **1e1782767773c1f321c84814d6fde1f4860265cd**. This is an artifact-transfer correction, not a scientific rerun or change in results. The original executed output was never modified. Historical commits remain available; use the verified active encoding, not the initial serializers.

The executed source blob **0a40ac5babf538ce50364693006fa39bb7ad55e2** matches the Git blob computed locally from verify_closest.py. Source SHA256 is **02d1e32732dbb5b38ebd11d1ad0b4f67e115d7e421aad28e4cd295d4b3da81bf**.

## Complete original raw evidence supplied separately

The conversation attachment **JASPER2_06_complete_evidence.zip** contains exact original files verify_closest.py, closest-receipt.json, paths.jsonl and run.log. Full paths/log were retained and supplied in that attachment, **not duplicated as raw files on GitHub**. The saved checker regenerates each specified path, and the repository receipt includes the exact start, termination and stream hash for every path. Do not call this remote receipt alone a publication of the entire raw trace.

| Original file | Bytes | SHA256 |
|---|---:|---|
| verify_closest.py | 6497 | 02d1e32732dbb5b38ebd11d1ad0b4f67e115d7e421aad28e4cd295d4b3da81bf |
| closest-receipt.json | 13776 | 97e45076bf76aee0da2abb2235c3849aa529f638ecff424d73583ce488b7e64f |
| paths.jsonl | 14436 | a8292cdf3769cbdef6a1ab824112bbb9df670fb679ea06d4ddc7a9c49c8556e8 |
| run.log | 11133 | 86fc83de2760017abd80f349cdb1305ded83924cebae990036cbc2e80a34253b |

The ZIP has14682 bytes and SHA256 **9d682e6d786bbba94b0416bfbab037ee79946d9297d127c536ec02c5c7bb7e6f**. Receipt canonical payload SHA256 is **b81091fedbf257acc72ba81d772ade4c0a97ff6f5e75a0c0ba936dbf4ddaf52a**. Hashes identify delivered bytes; they are not substitutes for semantic review or native verification.

No additional starts, horizon extension, new trajectory run, independent numerical replay, formal check, or canonical adoption followed the one execution. Formatting, compression and integrity checks are document/evidence processing only.
