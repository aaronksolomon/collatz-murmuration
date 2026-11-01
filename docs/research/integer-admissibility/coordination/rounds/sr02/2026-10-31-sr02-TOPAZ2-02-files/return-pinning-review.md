# Independent review — conditional return pinning and exact residuals

**Reviewer:** internal task `repair_review`, acting as a noncoauthor and not
as a separate SR02 identity. **Object:** TOPAZ2/02 Entry 4, sections 4.1–4.3,
including (T22-19)–(T22-23). **Disposition: ACCEPT** the conditional pinning
alternative, numerical threshold, binary valuation identity, rejection of
the proposed ternary equality, and row-matched residual factorization.
**RESTRICT** their interpretation to the stated premises: these are an
inherited capture mechanism and exact arithmetic identities, not a new
exclusion or independent resource against compensation.

TOPAZ2 authored Entry 4. This reviewer did not materially coauthor it.
The review checks the exact delivered local statement, including the
explicit full-row count matching added beside (T22-23). That clarification
states the determinant's existing meaning; it is not a new lemma. No other
entry is independently certified by this artifact. No research code,
trajectory run, parameter enumeration, numerical certificate replay or
formal checking was performed. Source reads, hashes and document checks
are the only execution associated with this review. No work file or remote
file was edited by this reviewer.

## 1. Reviewed snapshot and directly read priors

The inspected [TOPAZ2/02 work file](../2026-10-31-sr02-TOPAZ2-02-work.md)
had 37,245 UTF-8 bytes, with:

- SHA-256: `34cc19800a42e9b49af67a57d168f664776ac39da85b557c585c116ebf796c04`.
- Locally calculated Git blob ID:
  `c7f32e04aa191dffecb6a48b2160d0566897251f`.
- The reviewed Entry 4 occupies 4,714 bytes starting at `## Entry 4 —`,
  ending immediately before the newline introducing Entry 5. Its SHA-256
  is `8774201fbfe242af35c2194e1c228ad5c4e2e7708278005dbda50381a63f38f5`.

The whole-file hash is a snapshot locator, not review of every entry or
evidence of remote publication. The mathematical scope is Entry 4 only.
Later status changes or appended work can reuse this review if the
reviewed mathematics remains unchanged.

The relevant primary source text was directly fetched and read at:

- IATI-R8.B, *Exact Two-Sided Physical Integer Cylinders And Overlap Gluing*,
  blob `87500bf97264acf1a348e3a357d5d5ae5e637687`.
- OTTER17/01, sections 1–3, especially C1's same-path mixed seam capture,
  blob `23284045320313e952d7d736428ebd5eed491888`.

The already read JASPER2/01 section 8, blob
`a3480f61adb50a4e11e6ee700bd9e439d8428f31`, and ONYX2/02 audit, blob
`9986f2b76d7d4b38d82ff5b16fcd16dd001e81e1`, supply the earlier
common-integer-end attachment formulation. The fixed-row
$\eta<2/665$ estimate is the unchanged SRAT-R3 import at blob
`dda26f5427b55aac9c179a15e02db4944cf015a2`; no finite arithmetic certificate
was reconstructed here.

## 2. Tail congruence on the same actual displacement — ACCEPT

Let the same word $J$, of length $t$ and odd count $b$, be native both
from $y$ to $m$ and as the terminal segment of an entirely native word
$W$ from $m$, with terminal entrance $y'$ and endpoint $m'$. Subtraction
of its two affine equations gives

```math
2^t(m'-m)=3^b(y'-y).
```

All four endpoints are ordinary integers. Coprimality of $2^t$ and $3^b$
therefore yields one common integer $z$ such that

```math
m'-m=3^b z,\qquad y'-y=2^t z.
```

The signed value of $z$ is unrestricted, including zero. This is a modulus
on the same actual return displacement. It is not obtained by combining
independent phase labels or independently optimized endpoints.

The full-native premise is retained. The given native tail followed by
the native full word is one connected history through $m$. A merely native
head, a selectable native tail and a formal rational return do not provide
the integer full-turn endpoint and intermediate states required here.

## 3. Fixed-point displacement and the low-interval threshold — ACCEPT

On the active row put $\alpha=3^u/2^n<1$ and
$X=\rho(W)/(2^n-3^u)$. The affine map of the same $W$ gives exactly

```math
m'-m=(1-\alpha)(X-m).
```

Consequently either $m'=m=X$, or $z\ne0$ and

```math
|X-m|\ge\frac{3^b}{1-\alpha}.
```

The zero branch is not excluded. In particular, forcing the displacement
to vanish forces genuine closure; it does not prove that no word can meet
the premises.

The delivered text uses the slightly sharper correct transformation of the
imported bound. Since $\eta=2^n/3^u-1$,

```math
1-\alpha=\frac{\eta}{1+\eta}
<\frac{2/665}{1+2/665}=\frac2{667}.
```

Under the directly assumed interval $m,X\in[605,68052]$,
$|X-m|\le67447$, and hence

```math
|m'-m|<\frac{2\cdot67447}{667}<203.
```

For $b\ge5$, the nonzero lattice step is at least $3^5=243$, so only
$m'-m=0$ remains. In the even ONYX tail-weight range this sufficient
threshold is $k\ge6$. For $b=4$, the only possible nonzero multiples
of $81$ with absolute value less than 203 are $\pm81$ and $\pm162$.
The zero displacement remains allowed. The listed nonzero values are a
necessary alphabet and are not asserted to be attained.

No canonical-cut or numerical-minimum alignment is needed for these
identities or for the explicitly assumed interval bound. Conversely, the
interval cannot be inferred for an arbitrary repaired word merely because
it holds for an earlier rational control.

## 4. Prior classification and the unpaid premise — ACCEPT / RESTRICT

IATI-R8.B already supplies the physical integer cylinders and exact
transport of their normalized discrepancies. Its transport is expressly a
coordinate identity rather than another arithmetic obstruction.

OTTER17/01 C1 already combines a small actual full-turn displacement with
a same-path wrapping modulus and captures the zero displacement. Its
original numerical estimate requires its own canonical root and mechanical
cap. Entry 4 does not silently import those premises. Instead it assumes
the numerical interval for both $m$ and the same word's $X$, giving its
own displayed bound on that same displacement. The congruence-and-capture
mechanism is inherited even though the numerical hypothesis is different.

The original ONYX baseline already has proved native failures and
$X\ne m$. This conditional validation rule does not turn its separately
paid finite ends into a joined survivor or create an independent second
contradiction. It cannot be used to assert closure before the full native
word has been established.

The exact-return branch is a substantial live branch: it supplies the
desired connected return. Its presence prevents calling the pinning
alternative a theorem that universally prohibits compensation. The
delivered classification as an inherited conditional validation rule is
therefore appropriate.

## 5. Binary first-difference valuation — ACCEPT

For two distinct words of equal length and equal odd count, let $e$ be
their first differing zero-based bit position. Their earlier odd-position
numerator terms cancel, because both the total odd count and all earlier
bits agree. At position $e$ exactly one word has an odd-source term, with
an odd coefficient times $2^e$. Every later term is divisible by
$2^{e+1}$. Thus

```math
\nu_2\bigl(\rho(W')-\rho(W)\bigr)=e.
```

For a negative difference the valuation is understood on its absolute
value. The argument also proves that the difference is nonzero. Equal
total odd count is an essential stated hypothesis for cancellation of
the earlier coefficients.

Later disjoint edits cannot erase this first differing binary position
while retaining the stated final-word hypotheses. This does not prevent
the difference from equaling a specified nonzero correction. The cited
Entry 3 example is consistent: its first difference is at position 2
and $460=2^2\cdot115$. This consistency check does not replace Entry 3's
separate independent review.

## 6. Exact ternary symmetry is correctly rejected

The counterexample is valid within the same equal-length/equal-weight
formal word class:

```math
\rho(100)=1,\qquad \rho(001)=4,\qquad
\nu_3\bigl(4-1\bigr)=1.
```

Their common suffix after the last differing bit is empty, so it has zero
ones. The proposed exact equality between that suffix count and the
ternary valuation is false. No native common-root assertion is needed for
this algebraic counterexample.

The weaker divisibility statement is correct. If $W=PS$ and $W'=P'S$
have common suffix $S$ with $c$ ones, equal length gives $|P|=|P'|$, and
concatenation yields

```math
\rho(W')-\rho(W)=3^c\bigl(\rho(P')-\rho(P)\bigr).
```

Additional powers of three may occur in the remaining difference. The
delivered text rejects the false equality and does not use it downstream.

## 7. Common-end residual factorization and count matching — ACCEPT

Use the fixed native ends $m\xrightarrow{U}x$ and
$y\xrightarrow{J}m$. Write $|U|=h$, $|J|=t$, $\operatorname{wt}(U)=v$,
$\operatorname{wt}(J)=b$, and let $M$ have length $N$ and weight $a$.
The delivered statement now explicitly requires that $UMJ$ retain the
full row:

```math
h+N+t=n,\qquad v+a+b=u,\qquad
D=2^{h+N+t}-3^{v+a+b}.
```

The endpoint equations are
$2^h x=3^v m+\rho(U)$ and
$2^t m=3^b y+\rho(J)$. Substituting them into

```math
\rho(UMJ)
=3^{a+b}\rho(U)+2^h3^b\rho(M)+2^{h+N}\rho(J)
```

gives exactly

```math
\rho(UMJ)-Dm
=2^h3^b\left[\rho(M)-\left(2^N y-3^a x\right)\right].
```

The identity itself does not assert that the middle is native or that
its required numerator is attained. At equality, the same integer-attachment
obligation is expressed in full-word and middle-word coordinates. The
factor $2^h3^b$ is not an additional independent deficit or resource.
If this formula is extracted, $D$ must still be the determinant of the
actual concatenated word; the fixed active-row $D$ cannot be retained for
arbitrarily unmatched middle counts.

## Final disposition

**ACCEPT** Entry 4 at its delivered hypotheses, including the explicit
full-row count guard. **RESTRICT** any paraphrase that drops full native
execution, transfers the low interval from another word, discards the
zero-displacement branch, restores the false ternary equality, or counts
the same residual twice. No blocking mathematical correction remains in
the reviewed snapshot. The result is a scoped inherited pinning rule and
an explanation of dependent arithmetic, not a new full-row exclusion or
a universal obstruction to cooperating repairs.
