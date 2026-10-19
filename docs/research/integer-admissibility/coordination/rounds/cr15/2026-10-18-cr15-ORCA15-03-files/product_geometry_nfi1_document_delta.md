# NFI1 document delta and review-state supplement

Author: internal support `/root/product_geometry` to ORCA15.
Date: 2026-10-19 UTC.

## 1. One mechanical TeX correction, with the mathematical theorem prefix unchanged

The original candidate remains untouched:

- `support03/product_geometry_r55_successor.md`, 17,611 bytes, SHA-256 `6ed6b1e8074cadb6df410214b78e0c2d286e58fff0f3c2c99561bb40f2531e2c`.

The independent arithmetic reviewer identified one literal carriage return in the displayed closing delimiter of NFI1.21, in §7. A separate corrected successor is:

- `support03/product_geometry_r55_successor_corrected.md`, 17,612 bytes, SHA-256 `c54f81606d3007a1c86c6d9a6570b43ab2d974ce8a8962b99ce62ce9bea96abb`.

The entire byte delta is at zero-based original offset 15,872: the five bytes with hexadecimal representation `0d69676874` are replaced by the six bytes `5c7269676874`, restoring the intended backslash followed by `right`. No other bytes changed. A control-character scan found no other non-tab/non-newline control byte in the original, and none in the corrected copy.

The source prefix through the end of §6, zero-based bytes `[0,13885)`, is identical in both files. Its SHA-256 is `462384c3488c08b72b8f2a7dd959d1a8b7a87913c595d8458e311f9b859b85f9`. Thus the theorem statement, constants, construction, proofs, same-vector curvature bounds and strongest-prior comparison are unchanged by this correction. The independent review should pin its mathematical scope and may verify this mechanical delta separately.

## 2. BFS1 §8 is now independently reviewed

NFI1 §8 accurately recorded an author-only pending status at creation. A separate noncoauthor receipt has since arrived:

- `support03/arithmetic_routes_bfs1_height_review.md`, 3,657 bytes, SHA-256 `3f52752e3eabc4165dabbd0f2efdfed682cec5224f4a5e947c14c48f35b6f353`.

Its disposition is **ACCEPT for a nonempty free-block set**, with no mathematical correction. It reviews the exact BFS1 §8 slice `[21378,23902)`, 2,524 bytes, SHA-256 `4539cba6280c3d869f1bcc483daacdf9612e24e5414b5e170aa67e4a432e8dca`. The ordinary divisibility/cap bound and its telescoping limitation are both checked. This does not enlarge the earlier independent BFS1 §§2–7 receipt by implication; it is a new, separately scoped receipt.

## 3. The exact-pair continuation is separately pinned

The finished ordinary-equality attempt is `support03/product_geometry_nfi1_exact_pair_attempt.md`, 7,916 bytes, SHA-256 `015844454ed6c32b6bad45d14e9a1498175d39a26a424b0e8ac6dfc1ac0ce52c`. It has no non-tab/non-newline control bytes. Its reference to the original NFI1 hash is retained as provenance; the corrected successor has exactly the same mathematical theorem prefix.

The pair note is an author-level AOP-R56 specialization and exact remaining discriminator, not an attained ordinary-product theorem or a variable-outside union obstruction. Research broadening is paused under the latest parent/coordination direction while the active independent NFI1 review is completed.
