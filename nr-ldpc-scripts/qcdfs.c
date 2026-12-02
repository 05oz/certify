/*
 * qcdfs.c -- exhaustive depth-first search for all low-weight codewords of a binary
 * quasi-cyclic code given by a sparse block ("protograph + shifts") parity-check description.
 *
 * Matrix file (text):
 *     NR NB
 *     r b v            one line per monomial; several lines with the same (r,b) are allowed
 * Meaning, for circulant size Z and direction d (+1 default, -1 with "-d -1"):
 *     check (r,k) contains bit (b, (k + d*v) mod Z)   for every k = 0..Z-1.
 * For d = +1 the (r,b) block is the Z x Z identity circularly shifted RIGHT by v
 * (a one in row k, column (k+v) mod Z), which is the 3GPP TS 38.212 convention.
 * Two identical monomials in one (r,b) entry cancel (GF(2)).
 *
 * Search.  For each anchor block j (taken in increasing order among the allowed blocks):
 *   all bits of allowed blocks before j and of non-allowed blocks are permanently blocked,
 *   bit (j,0) is put in the support, and the program enumerates, exactly once each,
 *   every codeword of weight <= wmax that contains (j,0) and avoids the blocked bits.
 * Node rule: if some check is unsatisfied, pick the unsatisfied check with the fewest free bits
 *   (ties: smallest check index); every codeword extending the current support must contain a
 *   free bit of that check.  Branch i puts the i-th free bit of the check in the support and
 *   forbids free bits 1..i-1 of that check for the whole branch, so the branches are disjoint.
 * If no check is unsatisfied the support is a codeword: it is recorded, and (to stay exhaustive
 *   for codewords that properly contain a smaller codeword) the search continues by branching
 *   on the smallest additional free bit.
 * Pruning (r = wmax - |support| bits remain, u = number of unsatisfied checks):
 *   mode 0: prune if u > cap*r, cap = largest column weight of the whole matrix;
 *   mode 1: mode 0 with cap = largest column weight among non-blocked blocks, plus: prune if
 *           some block row has more than r*(max monomials per entry of that row) unsatisfied checks;
 *   mode 2: mode 1 plus: prune if the r largest values of cnt[x] over free bits x sum to less
 *           than u, where cnt[x] = number of unsatisfied checks containing x.
 * All three are necessary conditions for the existence of an extension by at most r free bits,
 * because every unsatisfied check must contain at least one added bit.
 *
 * Counting.  tally[w][m] = number of recorded codewords of weight w with m support bits in the
 * anchor block.  The number of codewords of weight w whose lowest support block is j equals
 *   Z * sum_m tally_j[w][m] / m.
 * Proof: count the pairs (c, x), c a codeword of weight w with lowest block j and x one of its
 * bits in block j.  A codeword with m bits in block j is in m pairs, so the number of codewords
 * is the sum of 1/m over the pairs.  Shifting c so that x moves to offset 0 gives a recorded word,
 * and (recorded word, offset of x) determines the pair, so every recorded word comes from exactly
 * Z pairs.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXW 48
#define ST_FREE 0
#define ST_SUP 1
#define ST_FORB 2
#define ST_BLOCK 3

static int Z, NR, NB, NBITS, NCHK, DIR = 1;
static int maxdeg, maxcw, gcap;
static int *chk_deg, *chk_bits;
static int *bit_deg, *bit_chks;
static unsigned char *st, *syn;
static int *ncand, *cnt, *upos, *ulist;
static int u;
static int *urow, *rowmono;
static long long *hist;
static int sup[MAXW + 2];
static int wmax, pmode = 2, cap;
static int *fstack;
static long fsp = 0;
static unsigned long long nodes, pr_cap, pr_row, pr_cov, dead;
static int anchor_block = -1;
static unsigned long long tally[MAXW + 2][MAXW + 2];
static FILE *fout = NULL;
static long nsaved = 0, maxsave = 2000000;
static int splitK = 1, splitk = 0, splitD = 3;
static unsigned long long splitctr = 0;

/* raw monomial list */
static int nmono = 0;
static int *mr, *mb, *mv;

static void die(const char *s) { fprintf(stderr, "fatal: %s\n", s); exit(2); }

static inline void toggle(int c)
{
    const int *bl = chk_bits + (size_t)c * maxdeg;
    int d = chk_deg[c];
    if (syn[c]) {
        syn[c] = 0;
        int p = upos[c];
        int last = ulist[--u];
        ulist[p] = last;
        upos[last] = p;
        upos[c] = -1;
        urow[c / Z]--;
        for (int i = 0; i < d; i++) {
            int x = bl[i];
            int g = cnt[x]--;
            if (st[x] == ST_FREE) { hist[g]--; hist[g - 1]++; }
        }
    } else {
        syn[c] = 1;
        upos[c] = u;
        ulist[u++] = c;
        urow[c / Z]++;
        for (int i = 0; i < d; i++) {
            int x = bl[i];
            int g = cnt[x]++;
            if (st[x] == ST_FREE) { hist[g]--; hist[g + 1]++; }
        }
    }
}

static inline void unfree(int x, int newst)
{
    hist[cnt[x]]--;
    st[x] = (unsigned char)newst;
    const int *cl = bit_chks + (size_t)x * maxcw;
    int d = bit_deg[x];
    for (int i = 0; i < d; i++) ncand[cl[i]]--;
}

static inline void refree(int x)
{
    st[x] = ST_FREE;
    hist[cnt[x]]++;
    const int *cl = bit_chks + (size_t)x * maxcw;
    int d = bit_deg[x];
    for (int i = 0; i < d; i++) ncand[cl[i]]++;
}

static inline void addbit(int x, int s)
{
    unfree(x, ST_SUP);
    sup[s] = x;
    const int *cl = bit_chks + (size_t)x * maxcw;
    int d = bit_deg[x];
    for (int i = 0; i < d; i++) toggle(cl[i]);
}

/* remove x from the support and leave it forbidden (still non-free) */
static inline void rembit_forbid(int x)
{
    const int *cl = bit_chks + (size_t)x * maxcw;
    int d = bit_deg[x];
    for (int i = 0; i < d; i++) toggle(cl[i]);
    st[x] = ST_FORB;
}

static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

static void record(int s)
{
    /* independent re-check of the syndrome from the support alone */
    static unsigned char *par = NULL;
    if (!par) par = calloc(NCHK, 1);
    for (int i = 0; i < s; i++) {
        int x = sup[i];
        for (int k = 0; k < bit_deg[x]; k++) par[bit_chks[(size_t)x * maxcw + k]] ^= 1;
    }
    int bad = 0;
    for (int i = 0; i < s; i++) {
        int x = sup[i];
        for (int k = 0; k < bit_deg[x]; k++) {
            int c = bit_chks[(size_t)x * maxcw + k];
            if (par[c]) bad = 1;
            par[c] = 0;
        }
    }
    if (bad) die("internal error: recorded support is not a codeword");
    int m = 0;
    if (anchor_block >= 0)
        for (int i = 0; i < s; i++) if (sup[i] / Z == anchor_block) m++;
    tally[s][m]++;
    if (fout && nsaved < maxsave) {
        int tmp[MAXW + 2];
        memcpy(tmp, sup, s * sizeof(int));
        qsort(tmp, s, sizeof(int), cmpint);
        fprintf(fout, "CW %d %d %d", anchor_block, s, m);
        for (int i = 0; i < s; i++) fprintf(fout, " %d:%d", tmp[i] / Z, tmp[i] % Z);
        fprintf(fout, "\n");
        nsaved++;
    }
}

static void search(int s)
{
    if (splitK > 1 && s == splitD) {
        if ((int)(splitctr++ % (unsigned long long)splitK) != splitk) return;
    }
    nodes++;
    if (u == 0) {
        if (s > 0 && (splitK == 1 || s >= splitD || splitk == 0)) record(s);
        if (s < wmax) {
            long base = fsp;
            for (int x = 0; x < NBITS; x++) {
                if (st[x] != ST_FREE) continue;
                addbit(x, s);
                search(s + 1);
                rembit_forbid(x);
                fstack[fsp++] = x;
            }
            while (fsp > base) refree(fstack[--fsp]);
        }
        return;
    }
    int r = wmax - s;
    if (r <= 0) return;
    if (u > cap * r) { pr_cap++; return; }
    if (pmode >= 1) {
        for (int q = 0; q < NR; q++)
            if (urow[q] > r * rowmono[q]) { pr_row++; return; }
    }
    if (pmode >= 2) {
        int need = u, k = r;
        for (int g = maxcw; g >= 1 && need > 0 && k > 0; g--) {
            long long h = hist[g];
            int take = h < k ? (int)h : k;
            need -= take * g;
            k -= take;
        }
        if (need > 0) { pr_cov++; return; }
    }
    int best = -1, bn = 1 << 30;
    for (int i = 0; i < u; i++) {
        int c = ulist[i];
        int n = ncand[c];
        if (n < bn || (n == bn && c < best)) { bn = n; best = c; }
    }
    if (bn == 0) { dead++; return; }
    long base = fsp;
    const int *bl = chk_bits + (size_t)best * maxdeg;
    int d = chk_deg[best];
    for (int i = 0; i < d; i++) {
        int x = bl[i];
        if (st[x] != ST_FREE) continue;
        addbit(x, s);
        search(s + 1);
        rembit_forbid(x);
        fstack[fsp++] = x;
    }
    while (fsp > base) refree(fstack[--fsp]);
}

static int mod(int a, int m) { int r = a % m; return r < 0 ? r + m : r; }

int main(int argc, char **argv)
{
    if (argc < 4) {
        fprintf(stderr, "usage: %s matfile Z wmax [-d dir] [-B b,b,...] [-a t0:t1] [-p mode] [-n] [-o file] [-s k/K:D] [-m maxsave]\n", argv[0]);
        return 2;
    }
    const char *matfile = argv[1];
    Z = atoi(argv[2]);
    wmax = atoi(argv[3]);
    if (wmax > MAXW) die("wmax too large");
    int noanchor = 0, t0 = 0, t1 = -1;
    char *blist = NULL;
    const char *outfile = NULL;
    for (int i = 4; i < argc; i++) {
        if (!strcmp(argv[i], "-d")) DIR = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-B")) blist = argv[++i];
        else if (!strcmp(argv[i], "-a")) { if (sscanf(argv[++i], "%d:%d", &t0, &t1) != 2) die("bad -a"); }
        else if (!strcmp(argv[i], "-p")) pmode = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-n")) noanchor = 1;
        else if (!strcmp(argv[i], "-o")) outfile = argv[++i];
        else if (!strcmp(argv[i], "-m")) maxsave = atol(argv[++i]);
        else if (!strcmp(argv[i], "-s")) { if (sscanf(argv[++i], "%d/%d:%d", &splitk, &splitK, &splitD) != 3) die("bad -s"); }
        else die("unknown option");
    }
    if (DIR != 1 && DIR != -1) die("dir must be +1 or -1");
    FILE *f = fopen(matfile, "r");
    if (!f) die("cannot open matrix file");
    if (fscanf(f, "%d %d", &NR, &NB) != 2) die("bad header");
    int capm = 4096;
    mr = malloc(capm * sizeof(int)); mb = malloc(capm * sizeof(int)); mv = malloc(capm * sizeof(int));
    {
        int a, b, c;
        while (fscanf(f, "%d %d %d", &a, &b, &c) == 3) {
            if (a < 0 || a >= NR || b < 0 || b >= NB) die("monomial out of range");
            if (nmono == capm) die("too many monomials");
            mr[nmono] = a; mb[nmono] = b; mv[nmono] = mod(c, Z); nmono++;
        }
    }
    fclose(f);
    /* cancel identical monomials pairwise */
    {
        int *keep = malloc(nmono * sizeof(int));
        for (int i = 0; i < nmono; i++) keep[i] = 1;
        for (int i = 0; i < nmono; i++) {
            if (!keep[i]) continue;
            for (int j = i + 1; j < nmono; j++) {
                if (keep[j] && mr[i] == mr[j] && mb[i] == mb[j] && mv[i] == mv[j]) { keep[i] = keep[j] = 0; break; }
            }
        }
        int k = 0;
        for (int i = 0; i < nmono; i++) if (keep[i]) { mr[k] = mr[i]; mb[k] = mb[i]; mv[k] = mv[i]; k++; }
        if (k != nmono) printf("# cancelled %d monomials (pairs equal mod Z)\n", nmono - k);
        nmono = k;
        free(keep);
    }
    NBITS = NB * Z; NCHK = NR * Z;
    /* allowed blocks */
    int *allowed = calloc(NB, sizeof(int));
    int *order = malloc(NB * sizeof(int));
    int nallowed = 0;
    if (blist) {
        char *tmp = strdup(blist);
        for (char *tok = strtok(tmp, ","); tok; tok = strtok(NULL, ",")) {
            int b = atoi(tok);
            if (b < 0 || b >= NB) die("bad block in -B");
            allowed[b] = 1;
        }
        free(tmp);
    } else for (int b = 0; b < NB; b++) allowed[b] = 1;
    for (int b = 0; b < NB; b++) if (allowed[b]) order[nallowed++] = b;
    /* degrees */
    int *rdeg = calloc(NR, sizeof(int)), *cdeg = calloc(NB, sizeof(int));
    int *entcnt = calloc(NR * NB, sizeof(int));
    for (int i = 0; i < nmono; i++) { rdeg[mr[i]]++; cdeg[mb[i]]++; entcnt[mr[i] * NB + mb[i]]++; }
    maxdeg = 0; maxcw = 0;
    for (int r = 0; r < NR; r++) if (rdeg[r] > maxdeg) maxdeg = rdeg[r];
    for (int b = 0; b < NB; b++) if (cdeg[b] > maxcw) maxcw = cdeg[b];
    gcap = maxcw;
    if (maxcw >= MAXW) die("column weight too large");
    chk_deg = calloc(NCHK, sizeof(int)); chk_bits = malloc((size_t)NCHK * maxdeg * sizeof(int));
    bit_deg = calloc(NBITS, sizeof(int)); bit_chks = malloc((size_t)NBITS * maxcw * sizeof(int));
    for (int i = 0; i < nmono; i++) {
        for (int k = 0; k < Z; k++) {
            int c = mr[i] * Z + k;
            int x = mb[i] * Z + mod(k + DIR * mv[i], Z);
            chk_bits[(size_t)c * maxdeg + chk_deg[c]++] = x;
            bit_chks[(size_t)x * maxcw + bit_deg[x]++] = c;
        }
    }
    st = malloc(NBITS); syn = malloc(NCHK);
    ncand = malloc(NCHK * sizeof(int)); cnt = malloc(NBITS * sizeof(int));
    upos = malloc(NCHK * sizeof(int)); ulist = malloc(NCHK * sizeof(int));
    urow = malloc(NR * sizeof(int)); rowmono = malloc(NR * sizeof(int));
    hist = malloc((maxcw + 2) * sizeof(long long));
    fstack = malloc(((size_t)NBITS * (wmax + 2) + 16) * sizeof(int));
    if (outfile) { fout = fopen(outfile, "w"); if (!fout) die("cannot open output"); }

    printf("# qcdfs matfile=%s Z=%d wmax=%d dir=%d pmode=%d NR=%d NB=%d monomials=%d maxrowdeg=%d maxcolw=%d\n",
           matfile, Z, wmax, DIR, pmode, NR, NB, nmono, maxdeg, maxcw);
    printf("# block column weights:");
    for (int b = 0; b < NB; b++) printf(" %d", cdeg[b]);
    printf("\n# allowed blocks:");
    for (int i = 0; i < nallowed; i++) printf(" %d", order[i]);
    printf("\n");
    if (splitK > 1) printf("# split: job %d of %d at depth %d\n", splitk, splitK, splitD);

    if (t1 < 0 || t1 >= nallowed) t1 = nallowed - 1;
    if (noanchor) { t0 = 0; t1 = 0; }
    unsigned long long tot_nodes = 0;
    static unsigned long long total[MAXW + 2][MAXW + 2];
    double cpu0 = (double)clock() / CLOCKS_PER_SEC;
    for (int t = t0; t <= t1; t++) {
        memset(syn, 0, NCHK);
        memset(cnt, 0, NBITS * sizeof(int));
        for (int c = 0; c < NCHK; c++) upos[c] = -1;
        u = 0; fsp = 0;
        for (int r = 0; r < NR; r++) { urow[r] = 0; rowmono[r] = 0; }
        for (int g = 0; g <= maxcw + 1; g++) hist[g] = 0;
        cap = 0;
        for (int b = 0; b < NB; b++) {
            int blocked = !allowed[b];
            if (!noanchor && allowed[b] && b < order[t]) blocked = 1;
            for (int i = 0; i < Z; i++) st[b * Z + i] = blocked ? ST_BLOCK : ST_FREE;
            if (!blocked) {
                if (cdeg[b] > cap) cap = cdeg[b];
                for (int r = 0; r < NR; r++) if (entcnt[r * NB + b] > rowmono[r]) rowmono[r] = entcnt[r * NB + b];
                hist[0] += Z;
            }
        }
        if (pmode == 0) cap = gcap;
        for (int c = 0; c < NCHK; c++) {
            int n = 0;
            for (int i = 0; i < chk_deg[c]; i++) if (st[chk_bits[(size_t)c * maxdeg + i]] == ST_FREE) n++;
            ncand[c] = n;
        }
        memset(tally, 0, sizeof(tally));
        nodes = pr_cap = pr_row = pr_cov = dead = 0;
        splitctr = 0;
        double c0 = (double)clock() / CLOCKS_PER_SEC;
        if (noanchor) {
            anchor_block = -1;
            search(0);
        } else {
            anchor_block = order[t];
            addbit(anchor_block * Z + 0, 0);
            search(1);
        }
        double c1 = (double)clock() / CLOCKS_PER_SEC;
        printf("ANCHOR %d nodes %llu pruned_cap %llu pruned_row %llu pruned_cov %llu dead %llu cpu %.2f\n",
               anchor_block, nodes, pr_cap, pr_row, pr_cov, dead, c1 - c0);
        for (int w = 1; w <= wmax; w++)
            for (int m = 0; m <= wmax; m++)
                if (tally[w][m]) {
                    printf("TALLY %d %d %d %llu\n", anchor_block, w, m, tally[w][m]);
                    total[w][m] += tally[w][m];
                }
        fflush(stdout);
        if (fout) fflush(fout);
        tot_nodes += nodes;
    }
    double cpu1 = (double)clock() / CLOCKS_PER_SEC;
    printf("TOTAL nodes %llu cpu %.2f\n", tot_nodes, cpu1 - cpu0);
    /* exact counts: N_w = Z * sum_m total[w][m]/m  (anchored), or total[w][0] (unanchored) */
    for (int w = 1; w <= wmax; w++) {
        if (noanchor) {
            printf("COUNT %d %llu\n", w, total[w][0]);
        } else {
            /* use lcm(1..wmax) as common denominator */
            unsigned __int128 L = 1;
            for (int m = 2; m <= wmax; m++) {
                unsigned __int128 a = L, b = m;
                while (b) { unsigned __int128 tt = a % b; a = b; b = tt; }
                L = L / a * m;
            }
            unsigned __int128 num = 0;
            unsigned long long reps = 0;
            for (int m = 1; m <= wmax; m++) { num += (unsigned __int128)total[w][m] * (L / m); reps += total[w][m]; }
            num *= (unsigned __int128)Z;
            if (splitK > 1 || t0 != 0 || t1 != nallowed - 1)
                printf("PARTIAL %d representatives %llu (partial run: combine TALLY lines of all jobs)\n", w, reps);
            else if (num % L == 0)
                printf("COUNT %d %llu   (anchored representatives found: %llu)\n", w, (unsigned long long)(num / L), reps);
            else
                printf("COUNT %d NONINTEGER (error) representatives %llu\n", w, reps);
        }
    }
    if (fout) fclose(fout);
    return 0;
}
