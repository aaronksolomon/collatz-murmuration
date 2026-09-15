# Dense-Collision Compute Return

Date: 2026-08-06

Status: factual compute summary; no interpretation or strategic recommendation

## Compact notation

Fix a coprime positive row

```math
n=u+z,qquad 0<z<u,qquad D=2^n-3^u>1,
```

with lower-mechanical word $a$ and cyclic bridge transfer

```math
(mathsf A_a^{\mathrm{br}}x)_t
=2^{a_t+1}x_{t+1}-3x_t,
\qquad
\operatorname{Char}_{a,t}(\mathsf A_a^{\mathrm{br}}x)=Dx_t.
```

For a nonzero legal parent bridge $L$ of height $H$, use the top-clipping
bijection

```math
J=\{t:L_t=H\},
\qquad
K_t=\min\{L_t,H-1\},
```

and define

```math
\mathbf c^{\mathrm{col}}
:=\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K),
\qquad
r_t^{\mathrm{near}}
:=\operatorname{cent}_D
\operatorname{Char}_{a,t}(\mathbf c^{\mathrm{col}}),
```

```math
d_0(K,J):=|r_0^{\mathrm{near}}|,
\qquad
\mu(K,J):=\max_t\frac{|r_t^{\mathrm{near}}|}{D}.
```

- **Exact snap--lift collision census, $3\le u\le12$.** Computed every
  nonzero legal $L$, its unique $(K,J)$, the actual canonical
  $\mathbf q^{\mathrm{snap}}(K)$, and the exact test
  
  ```math
  \mathbf c^{\mathrm{col}}
  \in\mathsf A_a^{\mathrm{br}}\mathbb Z^u
  \Longleftrightarrow
  D\mid\operatorname{Char}_{a,0}(\mathbf c^{\mathrm{col}}).
  ```
  
  - Outcome statistics: `18` rows; `98,673` legal bridges; `98,655` legal
    inverse-top lifts; `0` exact collisions; `0` nonzero-residual exact
    collisions. Three lifts had $d_0=1$ and ten had $d_0\le4$.
  - Interesting cases: the three $d_0=1$ lifts occurred only on
    $(u,z)=(5,3)$ and $(6,5)$.

- **Full near-collision geometry, $3\le u\le12$.** For all `98,655` lifts,
  computed every $r_t^{\mathrm{near}}$, the nearest response
  $\widehat s_t=\operatorname{nint}(\operatorname{Char}_{a,t}
  (\mathbf c^{\mathrm{col}})/D)$, and
  
  ```math
  \widehat{\mathbf q}
  :=\mathsf A_a^{\mathrm{br}}\widehat{\mathbf s}
  -\mathbf c^{\mathrm{col}}.
  ```
  
  Every proper cyclic interval was also tested for rational and nearest-state
  returns, nonzero zero-source holonomy, and contraction; cyclic factor
  complexity was computed through width six.
  
  - Outcome statistics:
    
    ```math
    \min\mu=\frac{150688}{871429},
    \qquad
    \operatorname{median}\mu=\frac{908378}{1920005},
    \qquad
    \max\mu=\frac{3928581}{7857167}.
    ```
    
    Exact proper rational-state returns: `0`; proper nearest-state returns:
    `98,655`; proper nonzero zero-source-holonomy intervals: `29,180`
    (`28,869` first occurred at length two). A width at most six separated
    every phase in `98,599` base words and `98,632` state-augmented words.
    Every source had a contracting one-phase interval. The coefficient bound
    $\lVert\widehat{\mathbf q}\rVert_\infty\le3$ held in every case.
  - Interesting cases:
    
    - $(u,z)=(6,5)$, lift `12`:
      $d_0=1$, $D=1319$, and
      $\max_t|r_t^{\mathrm{near}}|=658$; moreover
      $\widehat{\mathbf s}=(1,2,0,1,-1,0)$.
    - $(u,z)=(10,7)$, lift `614`:
      $d_0=3$, $D=72023$, and
      $\max_t|r_t^{\mathrm{near}}|=36007$; there was no proper zero-source
      holonomy or rational-state return.
    - $(u,z)=(11,9)$, lift `3681`:
      $\mu=150688/871429$; $\widehat{\mathbf s}$ contains $-1$ and
      $|\operatorname{supp}\widehat{\mathbf q}|=4$.

- **Exact global phase minimax census, $u\in\{13,14\}$.** Exhausted every
  legal inverse-top lift and computed $\mu(K,J)$ by exact phase-character
  transport
  
  ```math
  2^{a_t+1}C_{t+1}=3C_t+Dc_t^{\mathrm{col}},
  \qquad
  C_t=\operatorname{Char}_{a,t}(\mathbf c^{\mathrm{col}}).
  ```
  
  - Outcome statistics: `8` rows; `1,350,786` legal bridges; `1,350,778`
    legal inverse-top lifts; `0` exact collisions; `0` candidates with
    $\mu<150688/871429$. Together with the first census, `1,449,433` legal
    lifts through $u=14$ contained no exact collision.
  - Interesting cases: the shell minimum occurred at $(u,z)=(13,10)$:
    
    ```math
    \mu_{13,14}^{\min}
    =\frac{1181204}{6794285}
    =\frac{150688}{871429}
     +\frac{5518202436}{5920736983265},
    ```
    
    with
    $|\operatorname{supp}\mathbf q^{\mathrm{snap}}|=11$ and
    $|\operatorname{supp}\mathbf c^{\mathrm{col}}|=11$.

- **Targeted sampled larger-row minimax optimizer,
  $u\in\{20,30,40,60\}$.** Drew exactly uniform legal bridges using
  dynamic-programming completion counts, then searched all unseen legal
  one-cell neighbors of a beam with uniform legal immigrants. Every accepted
  candidate was scored by the exact objective $\mu(K,J)$; seed `20260805`.
  
  - Outcome statistics: `19` rows screened; `3,800` uniform-screen
    evaluations; `8` rows optimized; `21,239` distinct search evaluations;
    `25,039` total evaluations; `0` exact collisions; `0` candidates with
    $\mu<150688/871429$. The screened rows collectively contained
    `411813076988604825374838083025590` legal bridges.
  - Per-$u$ sampled minima:
    
    ```math
    \begin{array}{c|c|c}
    u&(u,z)&\min_{\mathrm{sampled}}\mu\\
    \hline
    20&(20,19)&0.3123241184\\
    30&(30,23)&0.3339579621\\
    40&(40,31)&0.3834989985\\
    60&(60,47)&0.4292816045
    \end{array}
    ```
  - Interesting case: at $(u,z)=(20,19)$,
    
    ```math
    \mu(K,J)=\frac{170612993036}{546269029487},
    \qquad
    |\operatorname{supp}\mathbf q^{\mathrm{snap}}|
    =|\operatorname{supp}\mathbf c^{\mathrm{col}}|=14.
    ```

Finite domains above are exhaustive only where explicitly stated. The
larger-row optimizer reports sampled candidates rather than certified row
minima.
