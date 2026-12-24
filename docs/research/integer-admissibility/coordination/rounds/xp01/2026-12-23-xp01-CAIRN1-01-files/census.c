/* CAIRN1 XP01 run 1: Matthews-type maps over F_2[x] and the integer 3x+1 map.
   T(A) = quot(g_r * A, h), r = A mod h, g_0 = 1.  Polynomials are 256-bit arrays.
   usage: census MAP PART   (PART = a | b | c)                                   */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define W 4
typedef struct { uint64_t w[W]; } P;

static int deg(const P *a) {
    for (int i = W - 1; i >= 0; i--)
        if (a->w[i]) return 64 * i + 63 - __builtin_clzll(a->w[i]);
    return -1;
}
static int bit(const P *a, int i) { return (a->w[i >> 6] >> (i & 63)) & 1; }
static void flip(P *a, int i) { a->w[i >> 6] ^= 1ULL << (i & 63); }
static int cmp(const P *a, const P *b) {
    for (int i = W - 1; i >= 0; i--)
        if (a->w[i] != b->w[i]) return a->w[i] < b->w[i] ? -1 : 1;
    return 0;
}
static int is_zero(const P *a) { return !(a->w[0] | a->w[1] | a->w[2] | a->w[3]); }
/* a ^= b << k */
static void xorshift_in(P *a, const P *b, int k) {
    int q = k >> 6, s = k & 63;
    for (int i = W - 1; i >= q; i--) {
        uint64_t v = b->w[i - q] << s;
        if (s && i - q - 1 >= 0) v |= b->w[i - q - 1] >> (64 - s);
        a->w[i] ^= v;
    }
}
static P from_u64(uint64_t v) { P p = {{v, 0, 0, 0}}; return p; }

/* map description */
static int D;              /* degree of h */
static int RANDOM = 0;     /* run 4 control: random image with the same degree law */
static uint64_t H;         /* h as bits */
static uint64_t G[64];     /* multiplier per residue */
static uint8_t RT[W * 8][256]; /* residue table: byte j value v -> (v x^{8j}) mod h */

static uint64_t mod_small(uint64_t a) { /* a mod h for a < 2^64 */
    for (int i = 63; i >= D; i--)
        if ((a >> i) & 1) a ^= H << (i - D);
    return a;
}
static void build_tables(void) {
    for (int j = 0; j < W * 8; j++)
        for (int v = 0; v < 256; v++) {
            uint64_t r = 0;
            for (int b = 0; b < 8; b++)
                if ((v >> b) & 1) {
                    /* x^{8j+b} mod h */
                    uint64_t t = 1;
                    for (int e = 0; e < 8 * j + b; e++) t = mod_small(t << 1);
                    r ^= t;
                }
            RT[j][v] = (uint8_t)r;
        }
}
static int residue(const P *a) {
    int r = 0;
    for (int i = 0; i < W; i++)
        for (int b = 0; b < 8; b++) r ^= RT[8 * i + b][(a->w[i] >> (8 * b)) & 255];
    return r;
}
/* returns 0 ok, 1 overflow */
static int stepT(P *a, int *res) {
    int r = residue(a);
    if (res) *res = r;
    if (RANDOM) {
        uint64_t g0 = r ? G[r] : 1; int e = 63 - __builtin_clzll(g0);
        int nd = deg(a) + e - D;
        if (nd > 64 * W - 1) return 1;
        uint64_t z = 0x243F6A8885A308D3ULL ^ (uint64_t)r;
        P out = {{0}};
        for (int i = 0; i < W; i++) {
            z ^= a->w[i]; z += 0x9E3779B97F4A7C15ULL; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
            z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; z ^= z >> 31;
        }
        for (int i = 0; i < W; i++) {
            z += 0x9E3779B97F4A7C15ULL; uint64_t y = z; y = (y ^ (y >> 30)) * 0xBF58476D1CE4E5B9ULL;
            y = (y ^ (y >> 27)) * 0x94D049BB133111EBULL; out.w[i] = y ^ (y >> 31);
        }
        if (nd < 0) { *a = from_u64(1); return 0; }
        for (int i = 0; i < W; i++) {
            int lo = 64 * i;
            if (nd < lo) out.w[i] = 0;
            else if (nd < lo + 63) out.w[i] &= (1ULL << (nd - lo + 1)) - 1;
        }
        out.w[nd >> 6] |= 1ULL << (nd & 63);
        *a = out; return 0;
    }
    P b = {{0}};
    uint64_t g = r ? G[r] : 1;
    int da = deg(a);
    for (int i = 0; i < 64; i++)
        if ((g >> i) & 1) {
            if (da + i >= 64 * W) return 1;
            xorshift_in(&b, a, i);
        }
    /* exact division of b by h, top-down */
    P q = {{0}};
    P hp = from_u64(H);
    for (int i = deg(&b); i >= D; i--)
        if (bit(&b, i)) { xorshift_in(&b, &hp, i - D); flip(&q, i - D); }
    /* the remainder is (g_r r) mod h = c_r and is discarded: T(A) = (g_r A + c_r)/h */
    *a = q;
    return 0;
}

static void setmap(const char *m) {
    memset(G, 0, sizeof G);
    if (!strcmp(m, "M0")) { H = 2; D = 1; G[1] = 7; }
    else if (!strcmp(m, "M5") || !strcmp(m, "M6") || !strcmp(m, "M7")) {
        H = 7; D = 2;
        if (!strcmp(m, "M5")) { G[1] = 8; G[2] = 8; G[3] = 4; }
        else if (!strcmp(m, "M7")) { G[1] = 8; G[2] = 10; G[3] = 4; }
        else { G[1] = 8; G[2] = 4; G[3] = 4; }
    } else {
        H = 11; D = 3;
        for (int r = 1; r < 8; r++) {
            if (!strcmp(m, "M1")) G[r] = 10;          /* h+1 = x^3+x */
            else if (!strcmp(m, "M1b")) G[r] = 8;     /* x^3 */
            else if (!strcmp(m, "M2")) G[r] = 23;     /* x h + 1 = x^4+x^2+x+1 */
            else if (!strcmp(m, "M3a")) G[r] = r <= 3 ? 16 : 8;
            else if (!strcmp(m, "M3b")) G[r] = r <= 3 ? 23 : 10;
            else if (!strcmp(m, "M4")) G[r] = r <= 2 ? 16 : 8;
            else { fprintf(stderr, "unknown map\n"); exit(1); }
        }
    }
    build_tables();
}

/* ---------------- integer 3x+1 ---------------- */
typedef unsigned __int128 u128;
static void census_int(void) {
    const uint32_t N = 1u << 21;
    int32_t *fate = malloc(sizeof(int32_t) * N);
    long unres = 0, ncyc = 0; double st_sum[22] = {0}; long st_max[22] = {0}, cnt[22] = {0};
    fate[0] = -2;
    for (uint32_t a = 1; a < N; a++) {
        u128 x = a; long s = 0; int f;
        for (;;) {
            x = (x & 1) ? (3 * x + 1) / 2 : x / 2; s++;
            if (x < a) { f = fate[(uint32_t)x]; break; }
            if (x == a) { f = (int)ncyc++; printf("cycle min=%u len=%ld\n", a, s); break; }
            if ((x >> 120) || s >= 1000000) { f = -1; unres++; break; }
        }
        fate[a] = f;
        int dg = 31 - __builtin_clz(a);
        cnt[dg]++; st_sum[dg] += s; if (s > st_max[dg]) st_max[dg] = s;
    }
    printf("INT cycles=%ld unresolved=%ld\n", ncyc, unres);
    for (int k = 0; k < 21; k++)
        printf("bits %2d starts %8ld mean_stop %8.2f max_stop %6ld\n", k + 1, cnt[k], st_sum[k] / cnt[k], st_max[k]);
}

/* ---------------- part a ---------------- */
static void part_a(void) {
    for (int s = 1; s <= 4; s++) {
        long bad = 0, tot = 0;
        for (uint64_t v = 0; v < (1ULL << (1 << s)); v++) {
            P a = from_u64(v), x = a;
            for (int k = 0; k < (1 << s); k++) {
                /* apply Q_g with g = G[1] regardless of residue */
                uint64_t save[64]; memcpy(save, G, sizeof G);
                for (int r = 0; r < 64; r++) G[r] = save[1];
                /* stepT uses g_0 = 1 for residue 0: handle explicitly */
                int r0 = residue(&x);
                P b = {{0}}; for (int i = 0; i < 64; i++) if ((save[1] >> i) & 1) xorshift_in(&b, &x, i);
                P q = {{0}}, hp = from_u64(H);
                for (int i = deg(&b); i >= D; i--) if (bit(&b, i)) { xorshift_in(&b, &hp, i - D); flip(&q, i - D); }
                (void)r0; x = q; memcpy(G, save, sizeof G);
            }
            tot++; if (cmp(&x, &a)) bad++;
        }
        printf("part a: s=%d checked %ld polynomials of degree < %d, failures %ld\n", s, tot, 1 << s, bad);
    }
}

/* ---------------- part b ---------------- */
/* Each start is followed until it drops below itself (fate inherited), or Brent's test finds the
   cycle it has entered (the cycle is then traversed once, its least element found and the cycle
   recorded once, deduplicated by least element), or it exceeds degree 240 or 10^6 steps. */
#define HS (1u << 22)
static P *hkeys; static int32_t *hval;
static uint64_t hh(const P *a) { uint64_t z = a->w[0] * 0x9E3779B97F4A7C15ULL ^ a->w[1] * 0xC2B2AE3D27D4EB4FULL ^ a->w[2] ^ a->w[3]; return z ^ (z >> 29); }
static int32_t hfind(const P *a, int32_t ins) {
    uint32_t i = (uint32_t)hh(a) & (HS - 1);
    while (hval[i] >= 0) { if (!cmp(&hkeys[i], a)) return hval[i]; i = (i + 1) & (HS - 1); }
    if (ins >= 0) { hkeys[i] = *a; hval[i] = ins; }
    return -1;
}
static void part_b(const char *name) {
    const int N0 = 20; const uint32_t N = 1u << (N0 + 1);
    int32_t *fate = malloc(sizeof(int32_t) * N);
    hkeys = malloc(sizeof(P) * HS); hval = malloc(sizeof(int32_t) * HS); memset(hval, 0xff, sizeof(int32_t) * HS);
    long unres[32] = {0}, cnt[32] = {0}, stmax[32] = {0}, cycmin[32] = {0}, tocyc[32] = {0}; double stsum[32] = {0};
    long ncyc = 0, ncyc_far = 0;
    fate[0] = -2;
    for (uint32_t v = 1; v < N; v++) {
        P a = from_u64(v), x = a, tort = a; long s = 0, power = 1, lam = 0; int f;
        for (;;) {
            if (stepT(&x, NULL)) { f = -1; unres[deg(&a)]++; break; }
            s++; lam++;
            if (cmp(&x, &a) < 0) { f = is_zero(&x) ? -2 : fate[x.w[0]]; break; }
            if (!cmp(&x, &tort)) {
                /* x lies on a cycle of length lam: traverse it */
                P y = x, mn = x; long rc[64] = {0}; int maxdeg = deg(&x), mindeg = deg(&x);
                for (long t = 0; t < lam; t++) {
                    int r; stepT(&y, &r); rc[r]++;
                    if (cmp(&y, &mn) < 0) mn = y;
                    int dy = deg(&y); if (dy > maxdeg) maxdeg = dy; if (dy < mindeg) mindeg = dy;
                }
                int32_t id = hfind(&mn, -1);
                if (id < 0) {
                    id = (int32_t)ncyc++; hfind(&mn, id);
                    int dm = deg(&mn); if (dm <= N0) cycmin[dm]++; else ncyc_far++;
                    printf("%s cycle %d min=", name, id);
                    for (int w = W - 1; w >= 0; w--) printf("%016llx", (unsigned long long)mn.w[w]);
                    printf(" mindeg=%d maxdeg=%d len=%ld first_start=0x%x residues:", dm, maxdeg, lam, v);
                    for (int r2 = 0; r2 < (1 << D); r2++) printf(" %ld", rc[r2]);
                    printf("\n");
                }
                f = id; tocyc[deg(&a)]++;
                break;
            }
            if (lam == power) { tort = x; power *= 2; lam = 0; }
            if (deg(&x) > 240 || s >= 1000000) { f = -1; unres[deg(&a)]++; break; }
        }
        fate[v] = f;
        int dg = deg(&a); cnt[dg]++; stsum[dg] += s; if (s > stmax[dg]) stmax[dg] = s;
    }
    printf("%s cycles found: %ld, of which least element of degree > %d: %ld\n", name, ncyc, N0, ncyc_far);
    for (int k = 0; k <= N0; k++)
        printf("%s deg %2d starts %8ld new_cycles_by_min %5ld starts_resolved_by_cycle_test %8ld unresolved %8ld mean_stop %9.2f max_stop %7ld\n",
               name, k, cnt[k], cycmin[k], tocyc[k], unres[k], stsum[k] / cnt[k], stmax[k]);
}

/* ---------------- part c ---------------- */
static uint64_t rs = 0x9E3779B97F4A7C15ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void part_c(const char *name) {
    int q = 1 << D; long freq[64] = {0}, pair[64][64]; memset(pair, 0, sizeof pair);
    long nfall = 0, nrise = 0, nstay = 0, total = 0;
    for (int t = 0; t < 2000; t++) {
        P a = {{rnd(), rnd() & ((1ULL << 36) - 1), 0, 0}}; /* degree <= 99 */
        a.w[1] |= 1ULL << 36;                              /* degree exactly 100 */
        int skip = (100 + D - 1) / D, prev = -1, k;
        for (k = 0; k < 4000; k++) {
            int r;
            if (stepT(&a, &r)) { nrise++; break; }
            if (k >= skip) { freq[r]++; total++; if (prev >= 0) pair[prev][r]++; prev = r; }
            int da = deg(&a);
            if (da < 20) { nfall++; break; }
            if (da > 240) { nrise++; break; }
        }
        if (k == 4000) nstay++;
    }
    printf("%s part c: fell below 20: %ld, rose above 240: %ld, neither in 4000 steps: %ld, residues counted %ld\n",
           name, nfall, nrise, nstay, total);
    double chi = 0, e = (double)total / q;
    printf("%s freq:", name);
    for (int r = 0; r < q; r++) { printf(" %ld", freq[r]); chi += (freq[r] - e) * (freq[r] - e) / e; }
    printf("  chi2(uniform, df %d) = %.1f\n", q - 1, chi);
    long np = 0; for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) np += pair[i][j];
    double chip = 0; long rowt[64] = {0}, colt[64] = {0};
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) { rowt[i] += pair[i][j]; colt[j] += pair[i][j]; }
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) {
        double ex = (double)rowt[i] * colt[j] / np;
        if (ex > 0) chip += (pair[i][j] - ex) * (pair[i][j] - ex) / ex;
    }
    printf("%s pairs: chi2(independence, df %d) = %.1f; zero cells:", name, (q - 1) * (q - 1), chip);
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (!pair[i][j]) printf(" (%d,%d)", i, j);
    printf("\n");
}

static void part_c_int(void) {
    long freq[2] = {0}, pair[2][2] = {{0}}, total = 0, nfall = 0, nrise = 0;
    for (int t = 0; t < 2000; t++) {
        u128 x = ((u128)(rnd() & ((1ULL << 36) - 1)) << 64) | rnd(); x |= (u128)1 << 100;
        int prev = -1;
        for (int k = 0; k < 4000; k++) {
            int r = (int)(x & 1);
            if (k >= 100) { freq[r]++; total++; if (prev >= 0) pair[prev][r]++; prev = r; }
            if (r && (x >> 125)) { nrise++; break; }
            x = r ? (3 * x + 1) / 2 : x / 2;
            if (x < ((u128)1 << 20)) { nfall++; break; }
        }
    }
    printf("INT part c: fell %ld rose %ld counted %ld freq %ld %ld pairs %ld %ld %ld %ld\n",
           nfall, nrise, total, freq[0], freq[1], pair[0][0], pair[0][1], pair[1][0], pair[1][1]);
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    if (argv[1][0] == 'R') { RANDOM = 1; argv[1]++; }
    if (!strcmp(argv[1], "INT")) { if (argv[2][0] == 'b') census_int(); else part_c_int(); return 0; }
    setmap(argv[1]);
    if (argv[2][0] == 'a') part_a();
    else if (argv[2][0] == 'b') part_b(argv[1]);
    else part_c(argv[1]);
    return 0;
}
