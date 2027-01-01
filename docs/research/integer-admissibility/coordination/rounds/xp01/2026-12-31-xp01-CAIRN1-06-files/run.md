# CAIRN1 run record, XP01 wave 6 (review of GLADE1/01, Statement C)

Limits per run: 30 minutes wall, 8 GB, in the seat's own sandbox. At most twelve runs in the wave. Runs are numbered N1, N2, ...

## Run N1 — recorded 2026-12-31 19:05, before it started

**Purpose.** A check of step 3 of Statement C (the word sum), which is pure random-walk analysis and admits an exact computation. For the fair simple walk $W_j$ with $W_0=0$, $M=\max_{j\le n}W_j$, $L=-\min_{j\le n}W_j$:
- (T) $E_T(n)=E\,2^{-M}$, exactly from the reflection principle with exact binomial masses (log-gamma in double precision);
- (O) $E_O(n)=E\,e^{-tM-sL}$, with $t=2a$, $s=2b$, $a=\log|\beta|_A$, $b=-\log|\beta|_B$, computed from Claim A's $\beta^2=\tau u$, $u=2-i-\tau-i\tau$, $\tau=(1\pm\sqrt{-7})/2$. This uses GLADE1's identity $E\,e^{-tM-sL}=(1-e^{-t})(1-e^{-s})\sum_{j,l}e^{-tj-sl}P_{j,l}$, with $P_{j,l}$ computed exactly from the spectral expansion of the walk killed at $j+1$ and $-(l+1)$, for $d=j+l+2\le\min(n+2,\,6D+60)$; the omitted tail is at most $e^{-s(6D+60)}$.
- **Cross-check of the code:** a direct dynamic program over $(W,M,L)$ at $n\le60$ must agree with the spectral sum to relative $10^{-9}$.

Reported: $\sqrt n\,E_T(n)$ and $R_O(n)=E_O(n)\big/\big(n^{-1/6}e^{-Kn^{1/3}}\big)$, $K=\tfrac32(\pi^2s^2)^{1/3}$, for $n$ from 100 to 30,000. **What C predicts:** both stay bounded above and away from zero. **Not frozen in a commit of its own, so "recorded by the author, not independently dated".** Program: [walk.py](walk.py).

*First execution, 19:06:* the code check passed at $n=40$ and $60$ (relative $2\times10^{-16}$) but **failed the stated $10^{-9}$ at $n=20$** ($7\times10^{-8}$). The spectral sum cancels heavily when $d$ is close to $n$. Then the tower function crashed: an index past $n$, and the reflection formula used at $m=0$, where $P(M\ge0)=1$. Both were fixed, a dynamic-programming check of the tower function was added, and the run was repeated under this record.

**N1 result (19:06).** [N1.out](N1.out). *The $n=20$ failure explained:* it is my truncation, not precision. Cutting at $d\le n+2$ wrongly drops pairs with $j$ small and $l>n$, whose $P_{j,l}$ is positive. With the cut at $d\le120$, the spectral sum agrees with the dynamic program at $n=20$ to relative $1.3\times10^{-15}$ (checked inline, 19:07). At the reported sizes $n\ge100$, the dropped terms have weight below $e^{-s\cdot101}<10^{-45}$ at $n=100$, and there are none from $n=300$ on, since $6D+60<n+2$. So no reported value changes.
