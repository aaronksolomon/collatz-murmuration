# Future-11 CRT offset scan — outcome summary

Owner: FALC7/02. Preregistered in [run.md](../run.md).  
Environment: CPython 3, standard library exact integers.  
Terminal count: \(32767\) binary words over \(0\le k\le14\). All assertions passed.

The scan computes the least positive CRT representative \(c_\alpha\) modulo
\(Q_k=32\cdot3^k\) for each binary incoming word \(\alpha\), under the fixed
future-\(11\) condition \(x_t\equiv1\pmod{32}\).

| k | classes | min c | max c | c<=Q/4 | c<=Q/2 | c<=3Q/4 | C(1.25Q) | C(1.5Q) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 |
| 1 | 2 | 1 | 65 | 1 | 1 | 2 | 3 | 3 |
| 2 | 4 | 1 | 193 | 2 | 2 | 4 | 6 | 6 |
| 3 | 8 | 1 | 769 | 2 | 3 | 7 | 10 | 11 |
| 4 | 16 | 1 | 2369 | 6 | 8 | 11 | 22 | 24 |
| 5 | 32 | 1 | 7553 | 10 | 18 | 28 | 42 | 50 |
| 6 | 64 | 1 | 23105 | 17 | 30 | 47 | 81 | 94 |
| 7 | 128 | 1 | 67393 | 30 | 60 | 96 | 158 | 188 |
| 8 | 256 | 1 | 207361 | 68 | 129 | 193 | 324 | 385 |
| 9 | 512 | 1 | 626561 | 122 | 253 | 391 | 634 | 765 |
| 10 | 1024 | 1 | 1886273 | 257 | 506 | 768 | 1281 | 1530 |
| 11 | 2048 | 1 | 5665409 | 509 | 1009 | 1549 | 2557 | 3057 |
| 12 | 4096 | 1 | 17002817 | 1027 | 2024 | 3064 | 5123 | 6120 |
| 13 | 8192 | 1 | 51015041 | 2027 | 4056 | 6097 | 10219 | 12248 |
| 14 | 16384 | 1 | 153043937 | 4088 | 8165 | 12312 | 20472 | 24549 |

Here \(C(B)\) is the exact sum of positive slots below \(B\) over the binary
factor classes. The data suggest broad offset spread but are not used to
claim equidistribution. The retained mathematical conclusions F5.1–F5.14
are proved symbolically in FALC7/02.
