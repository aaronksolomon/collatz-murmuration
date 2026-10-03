# PANDA P3 compact certificate

Run P3 found the first verified witness at parameter-pair visit 678:

```text
a=3, b=84, c=7
m=18
c_base=(1,5,7)
q=(3,84,7)
q'=(81,11,2)
delta=(1,3,-4)
X=(55,1517,133)
Y=(1463,205,37)
```

Exact checks:

```math
Xmod18=(1,5,7),qquad Ymod18=(5,7,1),
```

```math
55+1517+133=1463+205+37=1705,
```

```math
55cdot1517cdot133
=
1463cdot205cdot37
=
11096855.
```

All six displayed integers are positive, odd, 3-free and pairwise distinct.

With inverses (1^{-1}=1), (5^{-1}=11), (7^{-1}=13pmod{18}),

```math
sum_t c_t^{-1}delta_t
=1+33-52=-18equiv0pmod{18},
```

while the PANDA-C2 residue moment is

```math
sum_t c_tdelta_t
=1+15-28=-12equiv6pmod{18}.
```

Equivalently,

```math
sum_t c_t(x_t-y_{t-1})
=18+270-504=-216
equiv108
otequiv0pmod{324}.
```

Thus exact product, exact first moment, positivity, ordinary integrality and
the shifted incoming-residue pattern do not imply PANDA-C2 in this static
integer model.

This is **not** a deterministic Collatz-successor assignment:
`f(X)=(83,569,25)
e Y`. It therefore isolates the forced-successor relation
as an essential missing premise and is not a cycle or frontier-row witness.
