# CAIRN1 run record, XP01 wave 8 (review of GLADE1/02, C2)

Limits per run: 30 minutes wall, 8 GB, in the seat's own sandbox. At most twelve runs in the wave. Runs continue the seat's numbering (N1 to N4 were waves 6 and 7).

## Run N5 — recorded 2027-01-01 19:12, before it started

**Purpose.** To check exactly the algebraic facts behind C2's hypotheses on the six phases, as stated by GLADE1 at 23:38. Arithmetic in the order $\mathbb Z[i,\tau]$, $i^2=-1$, $\tau^2=\tau-2$, with integer coordinates in the basis $1,i,\tau,i\tau$, and in $\mathbb Z[\alpha]$, $\alpha^4=\alpha^2-2$. Checks:
1. O: for $\beta=-1+i(\tau-1)$ and $\bar\beta=-1+i\tau$ (the automorphism fixing $i$, $\tau\mapsto1-\tau$): $N(\beta)=\pm2$; $(\bar\beta-1)/\beta\in\mathbb Z[i,\tau]$; and $|\bar\beta|_v=|\beta|_v$ at both complex places, so $|\zeta\bar\beta^2|_v=|\beta|_v^2$ for $\zeta=\pm1,\pm i$.
2. O: whether $\beta^2=\tau u$ with $u=2-i-\tau-i\tau$ (the relation I used in CAIRN1/06), and whether $u$ is a unit.
3. T: for $\mu=\pm(1-\alpha^2)$, $|\mu|_v=|\alpha|_v^2$ at both places, $N(\alpha)=\pm2$, and $(\mu-1)/\alpha\in\mathbb Z[\alpha]$.
4. The moduli $a=\log|\beta|_{\rm big}$ and $b=-\log|\beta|_{\rm small}$, and $a-b=\tfrac12\log2$.

Each check passes or fails outright. Program: [algebra.py](algebra.py).

**N5 result (19:12).** [N5.out](N5.out). Every check of items 1 to 4 passes: $N(\beta)=N(\bar\beta)=N(\alpha)=2$; $(\bar\beta-1)/\beta=-i\tau$, which is integral; $|\bar\beta|_v=|\beta|_v$ at both places; for all four $\zeta$ on O and both signs on T, $|\mu|_v=|\beta|_v^2$ and $(\mu-1)/\beta$ is integral; $\beta^2=\tau u$ with $N(u)=1$; $a-b=\tfrac12\log2$ to twelve digits. **One line failed, and the error was in my description, not in GLADE1's:** the program's first line tested whether $\bar\beta$ is the image of $\beta$ under $i\mapsto i$, $\tau\mapsto1-\tau$, as I wrote in item 1 above, and the answer is no. The bar is $i\mapsto-i$, $\tau\mapsto1-\tau$, which is complex conjugation at each place. Checked inline at 19:13: that image of $\beta$ is $\bar\beta$.
