## §2. The cyclic operator and obstruction class

> Status: Proved. RE-R1. The cokernel isomorphism is a consequence of
> ML-R4 (cyclic Smith theorem). The carry class identity is an algebraic
> identity.

This section sets up the integer-linear-algebra framework that we will use for cyclic Collatz operators. The organizing idea is that an integer matrix maps the ambient integer lattice to an image lattice of finite index, and that the obstruction to solving a linear system over the integers lives in the quotient group (the cokernel) of these lattices. We begin with the rational versus integral contrast, then isolate the basic objects: image lattices, unimodular row and column operations, Smith normal form, invariant factors, index, and cokernels. A two-dimensional model exhibits each construction concretely, including an explicit reduction to Smith normal form and a single congruence coordinate labeling the cosets of the image lattice. With those tools in place, we introduce the physical cyclic operator for a rooted branch word, state the cyclic Smith theorem ML-R4, identify the obstruction class (RE-R1) and its scalar character, and record the carry formulation and the worked (5,3) example.

Rational solvability versus integral solvability. Over the rationals, an invertible integer matrix has a unique solution for every rational right-hand side. Over the integers, the same matrix generally maps the ambient lattice Z^n to a proper sublattice, so an integer right-hand side need not have an integer preimage. The gap between rational and integral solvability is exactly the membership problem for the image lattice. The quotient group Z^n/A Z^n records this gap by collecting right-hand sides into cosets: the class of b vanishes if and only if b lies in the image lattice and the system A x = b has an integral solution.

Image lattices and cokernels. Given an n×n integer matrix A of full rank, the image A Z^n is a sublattice of finite index in Z^n. The index [Z^n : A Z^n] is the absolute value of the determinant |det A|. The quotient group Z^n/A Z^n is the cokernel of A, an abelian group whose order equals |det A|. A homomorphism from Z^n to a finite cyclic group that annihilates A Z^n induces a character on the cokernel and can label cosets by a single scalar when the cokernel is cyclic. Deciding solvability A x = b over Z is equivalent to testing whether the class [b] in the cokernel is zero.

Unimodular operations and invariance. Integer row or column operations that preserve the lattice structure are exactly those induced by multiplication by a unimodular matrix, i.e., an integer matrix with determinant ±1 and an integer inverse. The legal elementary integer row or column operations are:

- interchange two rows or two columns;
- multiply a row or column by −1;
- add an integer multiple of one row to another row, or of one column to another column.

Each such operation replaces A by U A V with U and V unimodular, and hence induces an isomorphism of cokernels Z^n/A Z^n ≅ Z^n/(U A V) Z^n. Unimodular manipulations therefore change coordinates but not the image lattice up to isomorphism of the quotient.

Smith normal form and invariant factors. For a full-rank square integer matrix A, Smith normal form (SNF) is a diagonal integer matrix obtained from A by a sequence of legal unimodular row and column operations. Its diagonal entries are positive and satisfy a divisibility chain:

d_1, …, d_n > 0,
d_1 ∣ d_2 ∣ ··· ∣ d_n,

and the cokernel decomposes as a direct sum of cyclic components:

Z^n/A Z^n
≅
⊕_{i=1}^n Z/d_i Z.

Factors with d_i = 1 are trivial; they contribute no torsion. The product of the invariant factors equals |det A|, which is also the index of the image lattice A Z^n in Z^n. The Smith form is unique and provides a canonical classification of the lattice quotient.

Determinant and cokernel type. Although |det A| gives the size of the cokernel, determinant alone does not normally determine its isomorphism type. For example,

diag(1,4)
and
diag(2,2)

both have determinant 4, but their cokernels are, respectively, Z/4 Z and (Z/2 Z) ⊕ (Z/2 Z). This distinction matters because a single scalar congruence can label the cosets of a cyclic cokernel, while noncyclic cokernels require multiple coordinates.

A two-dimensional model: image lattice, Smith form, and a single congruence coordinate. Consider the toy matrix

A =
[[-3, 2],
 [ 2,-3]],
det A = 5.

This matrix is only a low-dimensional integer-linear-algebra model. It is not the physical Collatz matrix A_w introduced later. We reduce A to Smith form using only the legal operations listed above:

[[-3, 2],
 [ 2,-3]]
→_{R_1 ← R_1 + R_2}
[[-1,-1],
 [ 2,-3]]
→_{R_1 ← −R_1}
[[ 1, 1],
 [ 2,-3]]

→_{R_2 ← R_2 − 2 R_1}
[[ 1, 1],
 [ 0,-5]]
→_{C_2 ← C_2 − C_1}
[[ 1, 0],
 [ 0,-5]]
→_{R_2 ← −R_2}
[[ 1, 0],
 [ 0, 5]].

Thus SNF(A) = diag(1,5). The cokernel is cyclic of order 5, and the image lattice A Z^2 has index 5 in Z^2. The invariant factor d_1 = 1 contributes nothing; all torsion lies in the final factor d_2 = 5.

A single congruence labels the cosets. Define the scalar map

λ(x,y) = x − y mod 5.

The two image generators, the columns (−3, 2)^{T} and (2, −3)^{T}, both have λ-value 0, since −3 − 2 = −5 ≡ 0 and 2 − (−3) = 5 ≡ 0. The map λ is surjective, so it labels the five cosets of A Z^2 in Z^2 and induces the isomorphism

Z^2/A Z^2 ≅ Z/5 Z.

In particular, λ is a complete congruence invariant for membership in the image lattice: the class [b] vanishes if and only if λ(b) ≡ 0.

Rational versus integral solvability made explicit. For b = (1, 0)^{T}, the rational solution is A^{−1} b = (−3/5, −2/5)^{T} and λ(b) = 1, so there is no integer solution. For b = (1, 1)^{T}, λ(b) = 0 and A (−1, −1)^{T} = b, so the class vanishes and an integer solution exists. This exhibits the general phenomenon: over Q, every right-hand side has a unique solution; over Z, solvability is controlled by a congruence class in the cokernel.

Figure callout. The geometric picture behind these calculations can be summarized without changing the algebra:

- see figures/fig_snf_steps.png —
  Caption: The toy image lattice A Z^2 ⊂ Z^2 has index 5, shown by a fundamental parallelogram of area 5 and by five cosets labeled by x − y mod 5. The Smith reduction of the toy matrix to diag(1,5) uses only unimodular row and column operations. The final panel contrasts this toy reduction with, and then bridges to, the Smith form diag(1,1,1,1,5) of the physical cyclic operator A_w on the (5,3) row. The toy matrix is not A_w, and the figure does not suggest that determinant alone determines Smith form.

The physical cyclic operator. We now pass from the two-dimensional model to the operator that encodes one full circuit of a rooted binary branch word. A rooted binary branch word is

w = (w_0, …, w_{n−1}) ∈ {0,1}^n.

Its length is n, it has u one-bits, and

1 ≤ u < n, z = n − u, D = 2^n − 3^u > 0.

The shortcut branch maps are

T_0(x) = x/2,
T_1(x) = (3x + 1)/2.

The rooted translation numerator is

ρ(w)
=
∑_{j=0}^{n−1}
w_j 2^j 3^{∑_{m=j+1}^{n−1} w_m},

and the composed branch map satisfies

2^n T_w(x) = 3^u x + ρ(w).

The candidate fixed coordinate is therefore ρ(w)/D. The divisibility D ∣ ρ(w) is the familiar scalar integrality condition from V1.

Define the physical cyclic branch operator A_w: Z^n → Z^n by

(A_w v)_j = 2 v_{j+1} − 3^{w_j} v_j,
j mod n.

In the corresponding matrix, row j has diagonal entry −3^{w_j}, entry 2 in the cyclic next-position column, and zeros elsewhere. This operator packages the one-step branch recurrences around the cycle into a single linear system.

ML-R4 — cyclic Smith normal form. The reason to compute the Smith form of A_w is the same as in the model: to expose the structure of the cokernel Z^n/A_w Z^n and reduce integral solvability to a single congruence when the cokernel is cyclic.

For every nonempty binary word,

SNF(A_w)
=
diag(1, …, 1, |D|).

Consequently,

Z^n/A_w Z^n
≅
Z/|D| Z.

In the present positive-D scope this is Z/D Z. ML-R4 is proved by determinant divisors: all Smith factors except the last are 1, and the product of the factors is |D|.

ML-R5 — complete lattice-membership obstruction. The reason to connect A_w with the scalar ρ(w) is that one round of the branch recurrences yields a single congruence controlling membership of the physical forcing vector in the image lattice.

Let

w̲ = (w_0, …, w_{n−1})^{T}.

Then

A_w x = w̲

has an integral solution if and only if

D ∣ ρ(w).

Solving the branch equations once around the cycle gives D x_0 = ρ(w). Conversely, an integral x_0 = ρ(w)/D propagates through the adjacent branch recurrences to an integral cyclic solution.

RE-R1 — obstruction and carry classes. The cokernel class of the forcing vector is the obstruction to integral solvability. A scalar character induced by ML-R4 evaluates that class as a single congruence. A bounded carry representative provides a second, geometric coordinate of the same class.

Define

𝔬(w)
:=
[w̲]
∈
coker A_w.

Then

𝔬(w) = 0
⇔
D ∣ ρ(w).

For any b ∈ Z^n, define

λ_w(b)
=
∑_{j=0}^{n−1}
2^j 3^{∑_{m=j+1}^{n−1} w_m} b_j.

Reduction modulo D induces an isomorphism

λ̄_w:
coker A_w
~→
Z/D Z.

It sends the obstruction class to the familiar numerator:

λ̄_w(𝔬(w))
=
ρ(w) mod D.

Let R = (R_0, …, R_{n−1})^{T} be the vector of canonical least parity-cylinder residues, and define the canonical carry representative κ = (κ_j)_j by

R_{j+1}
=
T_{w_j}(R_j) + κ_j 2^{n−1}.

Then

A_w R = w̲ + 2^n κ.

Therefore the lift-independent carry class

𝔠(w)
:=
[κ]
∈
coker A_w

satisfies

𝔬(w) = −2^n 𝔠(w).

Since D is odd, multiplication by 2^n is a unit on
Z/D Z, so the obstruction and carry classes vanish
simultaneously. The bounded geometry of the distinguished carry vector
κ is additional representative-level information, not information
contained in the abstract class alone.

Interpreting λ̄_w and the cyclic cokernel. ML-R4 shows that coker A_w is a cyclic group of order D in the present scope. Thus there is a unique surjective homomorphism to Z/D Z up to automorphism of Z/D Z, and λ̄_w is an explicit such homomorphism derived from the branch weights that appear in ρ(w). In particular, for any right-hand side b, the class [b] vanishes if and only if λ_w(b) ≡ 0 mod D. Specializing to b = w̲ recovers the V1 integrality test D ∣ ρ(w) as the vanishing of the obstruction class.

Worked example: the (5,3) row and a concrete word. To illustrate the full chain from matrix to class, we compute A_w, its determinant and Smith form, and the obstruction class for a single word on the (5,3) row. Use row (n,u) = (5,3), so z = 2 and

D = 2^5 − 3^3 = 5.

For the mechanical word

w = (1,1,0,1,0),

the cyclic operator is

A_w =
[[-3, 2, 0, 0, 0],
 [ 0,-3, 2, 0, 0],
 [ 0, 0,-1, 2, 0],
 [ 0, 0, 0,-3, 2],
 [ 2, 0, 0, 0,-1]
].

For this orientation,

det A_w = +5,
SNF(A_w)
=
diag(1,1,1,1,5).

Thus coker A_w ≅ Z/5 Z, consistent with ML-R4 and D = 5. The translation numerator is

ρ(w) = 23,
23 mod 5 = 3.

Therefore the obstruction class maps under λ̄_w to a nonzero residue:

𝔬(w)
↦
[3]
∈
Z/5 Z,

so the mechanical word on this row is not integer admissible and does not give an integer Collatz cycle. This conclusion matches the scalar test D ∣ ρ(w) from V1 and the general statement of RE-R1: the class [w̲] vanishes if and only if ρ(w) ≡ 0 mod D. The contribution of ML-R4 is structural: for every word on this row, the entire cokernel is known in advance to be cyclic of order 5, so one scalar congruence suffices to diagnose integrality.

How the model anticipated the physical operator. The toy matrix illustrated three features that recur for A_w in the present scope. First, the image lattice has finite index equal to |det|, and the cokernel is a finite abelian group with order |det|. Second, when the Smith form has a single nontrivial invariant factor, the cokernel is cyclic and one congruence class labels all cosets. Third, rational solutions exist uniquely, while integral solvability is equivalent to vanishing of a single scalar character on the right-hand side. The concrete coordinate λ(x,y) = x − y mod 5 in the model becomes the weighted sum λ_w(b) in the cyclic setting, reducing the lattice-membership question in Z^n to an arithmetic test in Z/D Z.

Visibility of the obstruction in coordinates. The entries of λ_w(b) are built from the same positional weights that define ρ(w): powers of 2 index the step along the cycle, and powers of 3 record the accumulation of odd branches remaining in the cycle. The map λ_w both annihilates each column of A_w (hence factors through the cokernel) and is surjective (hence a complete coordinate when the cokernel is cyclic by ML-R4). Concretely, the check that λ_w(A_w v) = 0 is a telescoping identity that reproduces the derivation 2^n T_w(x) = 3^u x + ρ(w). In this way the “one congruence” is not an external add-on but is encoded by the operator itself.

Carry class and bounded representatives. While λ̄_w furnishes a scalar class in Z/D Z, the carry representative κ complements this view by living in Z^n with bounded coordinates. The identity A_w R = w̲ + 2^n κ shows that, after choosing canonical residues R_j for the parity cylinders, the failure of R to solve A_w x = w̲ is captured by a bounded error 2^n κ. The class [κ] in the cokernel is independent of the choice of lifts of the residues, and the relation 𝔬(w) = −2^n 𝔠(w) ties the two coordinates together. Since D is odd in our scope, multiplication by 2^n is invertible in Z/D Z, and therefore the obstruction and carry classes vanish together. The bounded geometry of κ organizes representative-level information that can be useful later, but the abstract class contains only its residue modulo D via λ̄_w.

What determinant tells us and what it does not. For A_w we know det A_w = ±D from the product formula for 2×2 cyclic blocks or by an explicit cofactor expansion. This controls the index and the size of the cokernel but, by itself, not the Smith type. ML-R4 supplies the crucial additional information that all but the last invariant factor are 1. The determinant-4 comparison

diag(1,4)
versus
diag(2,2)

already shows that determinant does not normally determine the cokernel. In particular, no argument in this section infers a Smith form from |det| alone. The theorem ML-R4 is invoked to identify the cokernel for A_w.

Summary of the construction. Starting from the basic dichotomy between rational and integral solvability, we assembled the integer-linear-algebra infrastructure needed to analyze cyclic Collatz operators. Unimodular row and column operations, Smith normal form, and invariant factors organize the image lattice and the cokernel. A model computation reduced a 2×2 matrix to SNF, exhibited a cyclic cokernel of order 5, and identified a single congruence λ(x,y) = x − y mod 5 labeling its cosets. Transferred to the physical operator A_w, ML-R4 shows that the cokernel is cyclic of order D for every rooted word in the present scope, making one scalar congruence sufficient. RE-R1 identifies the obstruction class 𝔬(w) = [w̲], its scalar character λ̄_w(𝔬(w)) = ρ(w) mod D, and its carry representative 𝔠(w), with 𝔬(w) = −2^n 𝔠(w). The (5,3) example realizes the full pipeline: det A_w = +5, SNF diag(1,1,1,1,5), ρ(w) ≡ 3 mod 5, hence a nonzero obstruction class and no integral cycle for that word.

Scope and limitations. The results used here apply to positive-D rooted words with 1 ≤ u < n. In this scope:

- ML-R4 and RE-R1 organize the complete integral lattice obstruction into one cyclic class or one congruence;
- they do not produce an obstruction stronger than D ∣ ρ(w);
- the construction is algebraic infrastructure, not a new exclusion of a cycle family.

These statements are the precise outcome of this section. They supply the machinery we need for later arguments but do not, by themselves, rule out additional words on a fixed row or produce new nonexistence results beyond the established congruence.