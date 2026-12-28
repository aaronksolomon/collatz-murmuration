/* CAIRN1 XP01 wave 2, run W2: whole rows by primitive necklace (Lyndon words, FKM).
   Systems: F2[x] maps M0..M7 (alphabet = residues mod h), integers 5x+1 (B=2, M=5, s=1),
   T_2 on Z[a], a^2 = -2 (B=a, M=1+a+a^2=-1+a, s=1).
   For each Lyndon word: c <- M_e c + e-term B^i ; D = B^n - prod M ; closes iff D | c, c != 0.
   Each hit is replayed forward (first return at n).  Per weight class: Lyndon count, number passing
   the size filter at the Lyndon rotation, number closing; baseline E = P/|D| (|D| = 2^deg D or N(D)).
   usage: rows SYSTEM NMAX                                                                          */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef __int128 i128;

static int SYS; /* 0 = F2 map, 1 = 5x+1, 2 = T_2 */
static int NMAX, Q;
/* ---------- F2 ---------- */
static uint64_t H; static int D_; static uint64_t G[16], CR[16]; static int E_[16];
static int pdeg(u128 a) { if (!a) return -1; uint64_t hi = (uint64_t)(a >> 64); return hi ? 127 - __builtin_clzll(hi) : 63 - __builtin_clzll((uint64_t)a); }
static u128 pmul(u128 a, u128 b) { u128 r = 0; while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; } return r; }
static u128 pmod(u128 a, u128 m) { int dm = pdeg(m); while (a && pdeg(a) >= dm) a ^= m << (pdeg(a) - dm); return a; }
static u128 pdiv(u128 a, u128 m) { u128 q = 0; int dm = pdeg(m); while (a && pdeg(a) >= dm) { int s = pdeg(a) - dm; q ^= (u128)1 << s; a ^= m << s; } return q; }
static u128 HP[40];
static void setmap(const char *m) {
    memset(G, 0, sizeof G);
    if (!strcmp(m, "M0")) { H = 2; G[1] = 7; }
    else if (!strcmp(m, "M5")) { H = 7; G[1] = 8; G[2] = 8; G[3] = 4; }
    else if (!strcmp(m, "M6")) { H = 7; G[1] = 8; G[2] = 4; G[3] = 4; }
    else if (!strcmp(m, "M7")) { H = 7; G[1] = 8; G[2] = 10; G[3] = 4; }
    else {
        H = 11;
        for (int r = 1; r < 8; r++) {
            if (!strcmp(m, "M1")) G[r] = 10;
            else if (!strcmp(m, "M1b")) G[r] = 8;
            else if (!strcmp(m, "M2")) G[r] = 23;
            else if (!strcmp(m, "M3a")) G[r] = r <= 3 ? 16 : 8;
            else if (!strcmp(m, "M3b")) G[r] = r <= 3 ? 23 : 10;
            else if (!strcmp(m, "M4")) G[r] = r <= 2 ? 16 : 8;
            else { fprintf(stderr, "unknown\n"); exit(1); }
        }
    }
    G[0] = 1; D_ = pdeg(H); Q = 1 << D_;
    for (int r = 0; r < Q; r++) { CR[r] = (uint64_t)pmod(pmul(G[r], r), H); E_[r] = pdeg(G[r]); }
    HP[0] = 1; for (int i = 1; i < 40; i++) HP[i] = pmul(HP[i - 1], H);
}
static u128 Tf(u128 A) { int r = (int)pmod(A, H); return pdiv(pmul(G[r], A), H); }
/* ---------- Z[a], a^2 = -2 ---------- */
typedef struct { i128 x, y; } Z2;
static Z2 zmul(Z2 p, Z2 q) { Z2 r = { p.x * q.x - 2 * p.y * q.y, p.x * q.y + p.y * q.x }; return r; }
static i128 znorm(Z2 p) { return p.x * p.x + 2 * p.y * p.y; }
static Z2 ZB[40], ZM = { -1, 1 };
static Z2 Tz(Z2 z) { /* even iff x even; z/a = (x + y a)/a = y - (x/2) a */
    if (z.x % 2 != 0) { z = zmul(ZM, z); z.x += 1; }
    Z2 r = { z.y, -z.x / 2 }; return r;
}
static i128 I5[40], P2[40];
static i128 Ti(i128 n) { return (n % 2 != 0) ? (5 * n + 1) / 2 : n / 2; }

/* ---------- weight classes ---------- */
typedef struct { uint64_t key; long lyn, pass, close, close_dom; double absD_log2; int balanced; int n; } Cls;
#define HC (1 << 20)
static Cls *cls; static char *cused;
static Cls *getcls(uint64_t key) {
    uint32_t i = (uint32_t)((key * 0x9E3779B97F4A7C15ULL) >> 44) & (HC - 1);
    while (cused[i] && cls[i].key != key) i = (i + 1) & (HC - 1);
    if (!cused[i]) { cused[i] = 1; memset(&cls[i], 0, sizeof(Cls)); cls[i].key = key; cls[i].absD_log2 = -1; }
    return &cls[i];
}
/* ---------- enumeration state ---------- */
static int a_[64], cnt[16];
static int NCUR;
static u128 fG[64], fC[64];   /* F2 */
static i128 iC[64]; static int iu[64]; /* integers */
static Z2 zC[64], zG[64];     /* T_2 */
static long hits = 0;
static void visit(void) {
    int n = NCUR; uint64_t key = 0;
    for (int r = 0; r < Q; r++) key = key * 64 + cnt[r];
    key = key * 64 + n;
    Cls *k = getcls(key); k->n = n; k->lyn++;
    int closes = 0, dom = 0, pass = 0;
    if (SYS == 0) {
        u128 Gw = fG[n], Cw = fC[n], Dw = HP[n] ^ Gw;
        if (k->absD_log2 < 0) { k->absD_log2 = pdeg(Dw); k->balanced = (pdeg(Gw) == n * D_) ? 0 : (pdeg(Gw) < n * D_ ? -1 : 1); }
        pass = Cw && pdeg(Cw) >= pdeg(Dw);
        if (Cw && pmod(Cw, Dw) == 0) {
            u128 A = pdiv(Cw, Dw), x = A, mn = A; int ret = 0, ok = 1;
            for (int t = 0; t < n; t++) {
                int r = (int)pmod(x, H); if (r != a_[t + 1]) ok = 0;
                x = Tf(x); if (x < mn) mn = x; if (x == A && t < n - 1) ret = 1;
            }
            if (!ok || x != A || ret) { fprintf(stderr, "replay failure\n"); exit(3); }
            closes = 1; dom = 1;
            printf("hit n=%d counts", n); for (int r = 0; r < Q; r++) printf(" %d", cnt[r]);
            printf(" least=0x%llx%016llx leastdeg=%d\n", (unsigned long long)(mn >> 64), (unsigned long long)mn, pdeg(mn));
        }
    } else if (SYS == 1) {
        int u = iu[n]; i128 Dw = P2[n] - I5[u], c = iC[n];
        if (k->absD_log2 < 0) { k->absD_log2 = log2((double)(Dw < 0 ? -Dw : Dw)); k->balanced = Dw > 0 ? 1 : -1; }
        i128 ac = c < 0 ? -c : c, ad = Dw < 0 ? -Dw : Dw;
        pass = ac >= ad;
        if (c && c % Dw == 0) {
            i128 z = c / Dw, x = z, mnabs = z < 0 ? -z : z; int ret = 0, ok = 1;
            for (int t = 0; t < n; t++) {
                int par = (int)(x % 2 != 0); if (par != a_[t + 1]) ok = 0;
                x = Ti(x); i128 ax = x < 0 ? -x : x; if (ax < mnabs) mnabs = ax; if (x == z && t < n - 1) ret = 1;
            }
            if (!ok || x != z || ret) { fprintf(stderr, "replay failure int\n"); exit(3); }
            closes = 1; dom = z > 0;
            printf("hit n=%d u=%d root=%lld least_abs=%lld sign=%s\n", n, u, (long long)z, (long long)mnabs, z > 0 ? "+" : "-");
        }
    } else {
        Z2 Gw = zG[n], c = zC[n]; Z2 Dw = { ZB[n].x - Gw.x, ZB[n].y - Gw.y };
        i128 nd = znorm(Dw);
        if (k->absD_log2 < 0) { k->absD_log2 = log2((double)nd); k->balanced = 0; }
        pass = znorm(c) >= nd;
        Z2 cb = { Dw.x, -Dw.y }; Z2 pr = zmul(c, cb);
        if ((c.x || c.y) && pr.x % nd == 0 && pr.y % nd == 0) {
            Z2 z = { pr.x / nd, pr.y / nd }, x = z; i128 mn = znorm(z); int ret = 0, ok = 1;
            for (int t = 0; t < n; t++) {
                int par = (int)(x.x % 2 != 0); if (par != a_[t + 1]) ok = 0;
                x = Tz(x); if (znorm(x) < mn) mn = znorm(x); if (x.x == z.x && x.y == z.y && t < n - 1) ret = 1;
            }
            if (!ok || x.x != z.x || x.y != z.y || ret) { fprintf(stderr, "replay failure T2\n"); exit(3); }
            closes = 1; dom = 1;
            printf("hit n=%d u=%d root=%lld%+llda leastnorm=%lld\n", n, cnt[1], (long long)z.x, (long long)z.y, (long long)mn);
        }
    }
    k->pass += pass; k->close += closes; k->close_dom += dom; hits += closes;
}
static void gen(int t, int p) {
    if (t > NCUR) { if (p == NCUR) visit(); return; }
    int lo = a_[t - p];
    for (int j = lo; j < Q; j++) {
        a_[t] = j; cnt[j]++;
        int i = t - 1;
        if (SYS == 0) { fG[t] = pmul(G[j], fG[t - 1]); fC[t] = pmul(G[j], fC[t - 1]) ^ pmul(CR[j], HP[i]); }
        else if (SYS == 1) { iu[t] = iu[t - 1] + j; iC[t] = (j ? 5 * iC[t - 1] + P2[i] : iC[t - 1]); }
        else {
            if (j) { zG[t] = zmul(ZM, zG[t - 1]); Z2 m = zmul(ZM, zC[t - 1]); m.x += ZB[i].x; m.y += ZB[i].y; zC[t] = m; }
            else { zG[t] = zG[t - 1]; zC[t] = zC[t - 1]; }
        }
        gen(t + 1, j == lo ? p : t);
        cnt[j]--;
    }
}
static long long binom(int n, int k) { if (k < 0 || k > n) return 0; long long r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
static int mobius(int n) { int m = 1; for (int p = 2; p * p <= n; p++) if (n % p == 0) { n /= p; if (n % p == 0) return 0; m = -m; } if (n > 1) m = -m; return m; }
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
int main(int argc, char **argv) {
    const char *sys = argv[1]; NMAX = atoi(argv[2]);
    cls = malloc(sizeof(Cls) * HC); cused = calloc(HC, 1);
    if (!strcmp(sys, "INT5")) { SYS = 1; Q = 2; I5[0] = 1; P2[0] = 1; for (int i = 1; i < 40; i++) { I5[i] = 5 * I5[i - 1]; P2[i] = 2 * P2[i - 1]; } }
    else if (!strcmp(sys, "T2")) { SYS = 2; Q = 2; ZB[0] = (Z2){ 1, 0 }; Z2 al = { 0, 1 }; for (int i = 1; i < 40; i++) ZB[i] = zmul(ZB[i - 1], al); }
    else { SYS = 0; setmap(sys); }
    for (int n = 1; n <= NMAX; n++) {
        NCUR = n; a_[0] = 0;
        if (SYS == 0) { fG[0] = 1; fC[0] = 0; } else if (SYS == 1) { iu[0] = 0; iC[0] = 0; } else { zG[0] = (Z2){ 1, 0 }; zC[0] = (Z2){ 0, 0 }; }
        memset(cnt, 0, sizeof cnt);
        gen(1, 1);
        /* per-n summary by stratum; Moebius check for binary systems */
        double E[3] = {0}, EL[3] = {0}; long L[3] = {0}, C[3] = {0}, CD[3] = {0}; int bad = 0;
        for (uint32_t i = 0; i < HC; i++) if (cused[i] && cls[i].n == n) {
            Cls *k = &cls[i]; int s = k->balanced + 1;
            double w = pow(2.0, -k->absD_log2);
            E[s] += k->lyn * w; EL[s] += k->pass * w; L[s] += k->lyn; C[s] += k->close; CD[s] += k->close_dom;
            if (Q == 2) {
                int u = (int)((k->key >> 6) & 63); long long P = 0; int g = gcd(n, u);
                for (int d = 1; d <= g; d++) if (g % d == 0) P += mobius(d) * binom(n / d, u / d);
                if (P / n != k->lyn || P % n) bad++;
            }
        }
        const char *nm[3] = { SYS == 1 ? "D<0" : "low", SYS == 1 ? "---" : "balanced", SYS == 1 ? "D>0" : "high" };
        for (int s = 0; s < 3; s++) if (L[s])
            printf("row %s n=%d stratum=%s lyndon=%ld closes=%ld in_domain=%ld E=%.6f EL=%.6f\n", sys, n, SYS == 2 ? "all" : nm[s], L[s], C[s], CD[s], E[s], EL[s]);
        if (Q == 2) printf("moebius_check n=%d mismatched_classes=%d\n", n, bad);
        if (getenv("CLASSES"))
            for (uint32_t i = 0; i < HC; i++) if (cused[i] && cls[i].n == n)
                printf("class n=%d log2D=%.3f lyndon=%ld pass=%ld closes=%ld stratum=%d\n", n, cls[i].absD_log2, cls[i].lyn, cls[i].pass, cls[i].close, cls[i].balanced);
        fflush(stdout);
    }
    return 0;
}
