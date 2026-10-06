# Verification outcome

**Run outcome:** passed.

The delivered 48-bit finite certificate is complete for its stated domain and
reproduces locally in two modes. The saved evidence is internally consistent,
and the source-to-TRA-HC implication is valid.

Verified finite statement:

```math
\forall i\in\{0,\ldots,2^{27}-1\}\ \exists N\le482:
65\operatorname{OddCount}_{71106568281083+i2^{48}}(N)-41N\le0.
```

Verified scoped consequence:

```math
\operatorname{PrefDown}_{17}\cap\mathcal Z_{u,z}=\varnothing,
\qquad r\le30,quad \operatorname{FirstShift}\le46
```

under TRA-HC.

This is a verified candidate computer-assisted theoretical result, pending GPT
theory review and canonical Codex promotion. It is not the stronger 45-bit
$2^{30}$ result reported without artifacts in communication 12.
