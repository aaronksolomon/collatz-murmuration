# AOP Direction-03 Correction Handoff

Status: informational correction only

- Corrected compute scope:

  ```math
  \begin{array}{c|c|r|r|r|r}
  (u,z)&\text{source domain}&\#&\text{excluded}&\text{survivors}&\text{unresolved}\\ \hline
  (5,3)&\text{exact all-rank}&7&7&0&0\\
  (17,10)&\text{exact rank-10 compositions}&1144&1144&0&0\\
  (29,17)&\text{5 designs}+2048\text{ controls}&2053&1&1650&402
  \end{array}
  ```

- Full verification:

  ```math
  \#\text{source rows}=4959,
  \qquad
  \#\text{witness rows}=1650,
  \qquad
  \#\text{failures}=0.
  ```

- Corrected optimizer census:

  ```math
  \begin{array}{c|c|r|r|r}
  (u,z)&B^\star&\text{source optimizer rows}&
  \text{exhaustive optimizer rows}&\text{survivors}\\ \hline
  (17,10)&(10,7)&12&12&0\\
  (29,17)&(17,12)&2&364&0
  \end{array}
  ```

  ```math
  B_{\max\text{-margin}}=(17,8,3,1)\ne(17,12).
  ```

- Fixed-scale scope:

  ```math
  x_\star=cu,\qquad c\ge6,\qquad
  \varepsilon_\nu\to0
  \Longrightarrow
  \liminf_\nu\log G_\nu
  \ge\frac{\lambda_3-1}{3(c+144(\lambda_3-1))}>0.
  ```

  ```math
  \text{No conclusion at an unspecified actual }x_{\min}.
  ```

- Complementary-return strictness:

  ```math
  \operatorname{Lift}_K(w)
  \le e_{\mathrm{FH}}
  \le
  \mathcal B_{K;n,u}
  :=\mathcal M_K
  \frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
  {2^{\varepsilon_{n,u}}-1},
  ```

  ```math
  K<u
  \Longrightarrow
  e_{\mathrm{FH}}<\mathcal B_{K;n,u};
  \qquad
  K=u
  \Longrightarrow
  \text{non-strict bound only}.
  ```

- Linear-form scale:

  ```math
  n\log2-u\log3
  \ge\exp[-O((\log u)^2)],
  ```

  not a polynomial lower bound.

- Notation reconciliation:

  ```math
  \alpha\mapsto\lambda_3:=\log_2 3,
  \qquad
  \beta\mapsto\beta_3:=\lambda_3-1,
  ```

  ```math
  \sigma\mapsto\varepsilon_{N,K}:=N-K\lambda_3,
  \qquad
  A_K\mapsto\mathcal M_K,
  \qquad
  \lambda_K(w)\mapsto\operatorname{Lift}_K(w).
  ```

- Source identity:

  ```math
  \text{Rozier--Terracol: arXiv:2502.00948v5,
  Discrete Mathematics 349 (2026), 115167.}
  ```
