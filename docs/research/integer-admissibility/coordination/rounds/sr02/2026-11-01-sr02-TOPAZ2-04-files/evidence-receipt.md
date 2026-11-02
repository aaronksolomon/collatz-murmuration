# TOPAZ2/04 evidence and review receipt

Continuing TOPAZ2 invocation: 2026-11-01, America/Los_Angeles. Final artifact
readback date: 2026-11-02 UTC. Status: **fixed registered calculation and
independent reproduction PASS; analytic results retain their scoped review
and candidate status.** This is not canonical integration or formal checking.

## 1. Registration and exact execution boundary

The continuing working direction was published and read back in board commit
`9c1a2076941252b5fd96b84406c212e5b8b580ec` before substantial research.
The claim token and original first-contribution link remained unchanged.

Inputs and primary code were published before the preregistration:
input commit `1b6898ab16dc66f2ac4853ca4557537d5b5dd8db`, code commit
`b9be85779d1518e9b6e00a142fb3756d5d66bb82`.
[run.md](run.md) was published at commit
`36c305188fad0996c79b2efa41afd6a6bc2d5987`, Git blob
`e270b2f17196880e57ebd5ba28d4f8fcef7e9170`.
All three contents were read back and matched before the primary command ran.

The exact domain was ONE row (10456,6597,3859), ONE cutoff 32, and the
eight minimum thresholds 605,2111,68059,100000,500000,930707,933143,960407.
The predicate is the relaxed necessary short-fragment count inequality,
not parity-word or trajectory existence. The later candidate floor4255
was not added to the executed domain.

| Execution | Method | Exit / measured wall time | Saved result |
|---|---|---|---|
| Primary, once | Exact integer powers and cross multiplication; binary search | 0 / 0.422267478 seconds | [short-carrier-result.json](short-carrier-result.json) |
| Independent, once | Fixed 128-bit outward rational atanh intervals; eight terms; direct count scan | 0 / 0.345829317 seconds | [short-carrier-independent-result.json](short-carrier-independent-result.json) |

Both had 15-second soft / 20-second hard CPU limits, 25-second wall limit,
and 256 MiB address-space limit. Both stderr files are preserved and empty.
There were no failed, censored, retried, enlarged or ambiguous research runs.
The independent code was preserved locally before execution, as authorized
by the registration; its full code and raw output are now published.

The primary code was inspected by the independent implementer before that
separate implementation was written. The independent program read no primary
output; comparison occurred only after its run. This is independent
implementation and arithmetic reproduction, not blind code-review independence.
The full [independent receipt](short-carrier-independent-receipt.md) records
its command, interval method and comparison.

Both implementations produce necessary short positive-correction counts
`(1,2,33,48,237,442,443,456)` at the fixed thresholds and the same strict
24-decimal rational enclosure of E. The first unexcluded count is not an
attained native word or a jointly feasible length/endpoint assignment.

**Zero native transitions and zero parity words were enumerated.** No root
census, automatic horizon/cutoff/family expansion, installation, external
job, or Lean/Lake operation occurred. Static source reads, document hashes
and saved-output comparisons are not additional research executions.

## 2. Mathematical authorship and review scopes

| Material | Material authorship | Noncoauthor review / limitation |
|---|---|---|
| FC phase and native correction envelope; selected32-bit consequence | Internal capacity_theory, with root's selected cutoff/count refinement | [fragment-correction-review.md](fragment-correction-review.md), capacity_audit, ACCEPT FC2–FC12 at pinned final proof |
| Actual anchor-height interface AH1–AH5 | Root, with capacity_theory's early interface suggestion | [anchor-height-review.md](anchor-height-review.md), connected_adversary, ACCEPT revised text and multiplicity; permissive-parsing clarification incorporated |
| Joined high-sector rational profile and genuine native lifts | connected_adversary | [connected-compensation-review.md](connected-compensation-review.md), capacity_theory, ACCEPT at pinned hash; inherited scalar facts not numerically rerun |
| A8 analytic source audit | External AGATE source | [source-capacity-audit.md](source-capacity-audit.md), capacity_audit, scoped acceptance; separate67-head scan excluded |
| AGATE A9/A10 | External AGATE source | [late-agate-review.md](late-agate-review.md), capacity_audit; A9 including4255 candidate accepted from proof arithmetic, A10 analytic guards only; finite maxima/list evidence excluded |
| AGATE A11 | External AGATE source | [late-agate-a11-review.md](late-agate-a11-review.md), root; analytic mismatch/integer inventory accepted, longer decimal/series evidence excluded |
| JASPER C1–C4 and C5 sufficient-threshold scope | External JASPER source | [late-jasper-review.md](late-jasper-review.md), root; no numerical envelope execution; exact minimality clarification |
| ONYX O5.1–O5.11 | External ONYX source | [late-onyx-review.md](late-onyx-review.md), root; O5.9 remains conditional on its logarithmic-form license; no later grid replay |

[final-scope-review.md](final-scope-review.md) checks assembly and the stated
late-peer scope at work SHA-256
`e5652edb9f2d01db272c804a03396dc43d92737f9dca9cfec919efb2b09e58b7`,
through Entry6.4. Its reviewer does not claim independent approval of FC/AH
material to which that reviewer contributed. The later A11 uptake in6.5
and the actual-return entry are outside that assembly receipt; A11 has its
separate noncoauthor review above.

No returned TOPAZ2/01–03 result or evidence was changed. No peer-owned work,
canonical theorem/index/code, or frozen direction was edited.

## 3. Complete artifact readback

All21 artifacts listed below were fetched from repository commit
`7983e8eb00d16d11d12c8b2f5daf6c8f9b5a5424` and matched their exact saved
local contents. This includes the complete79,743-byte independent output
and both empty stderr files. The comparison found no missing or mismatched
artifact. The final parent work and this newly written receipt are verified
separately after their publication; they are not included in this earlier
artifact-cutoff claim.

| Artifact | SHA-256 | Git blob at verified cutoff |
|---|---|---|
| [run.md](run.md) | `68de7001b3290303abd08cc9e231ad06cceb909f95c4cfd816422b89d055cc76` | `e270b2f17196880e57ebd5ba28d4f8fcef7e9170` |
| [short_carrier_inputs.json](short_carrier_inputs.json) | `f8ea9f3903a16cbfca81b493943e4dbe738e8e9199add1dfb3b4a044d232d590` | `c4ae91e56306af031415444303a274deeb8e7ba3` |
| [verify_short_carriers.py](verify_short_carriers.py) | `801e6b0f1fb8d4abdd94416ae5b2f92054a75867f76fb988e030afad8144ff89` | `097c5af461b8b7af269708d3c781ab7be73b6856` |
| [short-carrier-result.json](short-carrier-result.json) | `114560696b3172f0b7fd9cb4a50345f7aa13475cbb77ac6cc7299e8031fe70f2` | `90faa497b9b4d1c68839631f29a6db8edf7397a7` |
| [short-carrier-stderr.txt](short-carrier-stderr.txt) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` |
| [verify_short_carriers_independent.py](verify_short_carriers_independent.py) | `7a481cf0e7add02a10855dda35237a16414e310485c6d2ef0c36a628b2283a25` | `8c45ee43c173af18f04e54657ea7d33a980fa51a` |
| [short-carrier-independent-result.json](short-carrier-independent-result.json) | `52531eadb11786e509c86cf9519da736149b1049cc387064d499485d23fd3fac` | `b2f113a1eda6fb94a9c5c644869931a87c9d11fb` |
| [short-carrier-independent-stderr.txt](short-carrier-independent-stderr.txt) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` |
| [short-carrier-independent-receipt.md](short-carrier-independent-receipt.md) | `1194c3fdc4bd2aa5ae34716b4c1678ed85388d3cfcdb350ccd84a43be771c564` | `2d98926ad0c4c1e5bc9f09387c67c128eab85e3e` |
| [fragment-correction-theory.md](fragment-correction-theory.md) | `f16e1205ba99d0dcf12de709b5503b752a21f2b207086c886987dc632fa6db40` | `cc7d5db2ffdf1230ea5e6984aeb21f734a4aedee` |
| [fragment-correction-review.md](fragment-correction-review.md) | `bdf082b21279c15dcbf726d5f3ba42388a28ac86e6f4626ca13c8bd4368ff637` | `9fb92230cb5e49ea7de1a17b4596a194849ecfd5` |
| [source-capacity-audit.md](source-capacity-audit.md) | `478cb1247914ca22285c2be3842ec7a504c1aa64ae25ca47039c77a2a480453e` | `365c737af2a27720ed99595748df633dae95f6eb` |
| [anchor-height-continuation.md](anchor-height-continuation.md) | `2564011462fda15cbc0ddc84eed8b66b323d0f31fea25d36f681c399c95e8ad2` | `a0c542e509750835b959f99d53f90bb3014ee459` |
| [anchor-height-review.md](anchor-height-review.md) | `a40514496d7b274e2630bda90f9d1ec941bfd21caa7f9890520532553b3cab59` | `da55f184e935d6a961611e27f8552271959bc0bf` |
| [connected-compensation-analysis.md](connected-compensation-analysis.md) | `cc3007f575b4f9ae2dcbaa5522c609d06a89eb41af5a607c6f7ff921c436155f` | `759a6568d21449316390bd720b64336b7fd0921c` |
| [connected-compensation-review.md](connected-compensation-review.md) | `52dc4d5cc288b569d0ea52227a13c5b6ad80c76739b5f3095a8c89ce0252741f` | `5555a32f156ad6e6fe6dc8ebc1628bb7a5a9d56f` |
| [late-agate-review.md](late-agate-review.md) | `a1f0da3d5dbfb3fbc541169c3520f541b0eecdfde722ca43ae3038b29dcbbdef` | `5849158df5a1a05b30e3725ad26150515e870682` |
| [late-jasper-review.md](late-jasper-review.md) | `0e2ca36cc119f13560bf19031f15dff4000632d4477927e0c12747aa49630a3d` | `3ab675ab3abab63b20b748414ff34356a1f34281` |
| [late-onyx-review.md](late-onyx-review.md) | `98209cf3fb2ecf7e9f2bfd471e15396725a353b25846c35680f45690ae8c52ab` | `9e994f414e7acba414812b1243da9a3e42186f5f` |
| [late-agate-a11-review.md](late-agate-a11-review.md) | `3fd96654ac7374c1a7655ee94351d85408a1bb796cfee26d8f5da8ed5fb29472` | `bdb59f5ab07603b360aa0854070625f2a2eb7e3c` |
| [final-scope-review.md](final-scope-review.md) | `d982fb05da0bdb85dae39af1d3010ba3f908bdce84db37c243b60e9ee40fb772` | `c559a87c84983c01e0220dae09c66256dbd8ed2b` |

## 4. Scientific disposition

The selected payload is a new necessary native length/correction/minimum
trade-off, with an effective high-minimum short-fragment obligation.
It preserves all first-hit sectors. It does not supply an upper bound on
available short pieces, prove E64 occupancy, construct a cycle, exclude
the full row, or produce an unbounded high-precision native family.

The original seven-exchange consolidation remains intact. The joined
rational control and integer lifts are different witnesses with explicitly
different paid conditions. The newest integer-inventory and all-word
cylinder comparisons are stronger priors at their declared projections,
not quantities to add to the same correction budget.

Canonical promotion and promotion-critical reproduction remain Codex's
responsibility. The actual return records a mathematical boundary and
an exact next discriminator, with no continuing background work.

