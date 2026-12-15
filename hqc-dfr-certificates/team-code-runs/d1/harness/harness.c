/* D1 harness, predictions file version 1 (d1/D1-PREDICTIONS-v1.md, SHA-256 e5396cf2...ad7f8).
 * Linked with the HQC team's code.c, crypto_memset.c, reed_muller.c, reed_solomon.c and gf.c of one tree, commit and
 * parameter set. Calls reed_muller_encode, reed_muller_decode, code_encode and code_decode on the cases of the
 * predictions and compares every output with the model's expected outputs written by gen_vectors.py (M: the model;
 * V and P: the emulated find_peaks with the search width of F1 and of F2).
 * Usage: harness <data dir> <c1k | b | a | t>. One result per line; SAMPLE lines show the first differences from M. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "code.h"
#include "parameters.h"
#include "reed_muller.h"

#define MULT CEIL_DIVIDE(PARAM_N2, 128)
#define BLK (16 * MULT)
#define DD (64 * MULT)
#define NP 254
#define OFF_A(f) (256 + (size_t)(f) * NP * 256)
#define OFF_T (256 + (size_t)4 * NP * 256)
#define NT ((size_t)NP * (DD + 1) * 256)

static uint64_t cdw[VEC_N1N2_SIZE_64 + 64] __attribute__((aligned(64)));
static uint64_t outw[VEC_N1_SIZE_64 + 64] __attribute__((aligned(64)));
static uint8_t cw[256][BLK];
static uint8_t pairs[NP];
static const char *dir;
static uint8_t *eM, *eV, *eP;

static uint8_t *load(const char *name, size_t want) {
    char p[2048];
    snprintf(p, sizeof p, "%s/%s", dir, name);
    FILE *f = fopen(p, "rb");
    if (!f) { printf("ERROR cannot open %s\n", p); exit(2); }
    uint8_t *b = malloc(want + 1);
    size_t got = fread(b, 1, want + 1, f);
    fclose(f);
    if (got != want) { printf("ERROR %s has %zu bytes, expected %zu\n", name, got, want); exit(2); }
    return b;
}

static void load_exp(void) {
    char n[64];
    size_t sz = OFF_T + NT;
    snprintf(n, sizeof n, "exp_M_m%d.bin", MULT); eM = load(n, sz);
    snprintf(n, sizeof n, "exp_V_m%d.bin", MULT); eV = load(n, sz);
    snprintf(n, sizeof n, "exp_P_m%d.bin", MULT); eP = load(n, sz);
}

/* Batches of up to PARAM_N1 cases, one per block, per call of reed_muller_decode. */
typedef void (*sink_t)(uint32_t id, uint8_t out);
static sink_t sink;
static int nb;
static uint32_t ids[PARAM_N1];

static void flush(void) {
    if (!nb) return;
    uint8_t *c = (uint8_t *)cdw;
    for (int i = nb; i < PARAM_N1; i++) memcpy(c + (size_t)i * BLK, cw[0], BLK);
    reed_muller_decode(outw, cdw);
    for (int i = 0; i < nb; i++) sink(ids[i], ((uint8_t *)outw)[i]);
    nb = 0;
}

static void push(const uint8_t *y, uint32_t id) {
    memcpy((uint8_t *)cdw + (size_t)nb * BLK, y, BLK);
    ids[nb++] = id;
    if (nb == PARAM_N1) flush();
}

static long mM, mV, mP, nsamp, cat_a, cat_b, cat_c, cat_o, vrev, vfull;
static int curfam;
static const char *curname;

static void reset(void) { mM = mV = mP = nsamp = cat_a = cat_b = cat_c = cat_o = vrev = vfull = 0; }

static void cmp(size_t k, uint8_t o, uint32_t id) {
    if (o != eM[k]) {
        mM++;
        if (nsamp < 6) { printf("SAMPLE %s id %u out %02x M %02x V %02x P %02x\n", curname, id, o, eM[k], eV[k], eP[k]); nsamp++; }
    }
    if (o != eV[k]) mV++;
    if (o != eP[k]) mP++;
}

static void sink_a(uint32_t id, uint8_t o) {
    uint8_t a = (uint8_t)(id & 255), s = pairs[id >> 8], b = a ^ s;
    int t = ((s & 0x7F) == 0x40) ? 5 : 6;
    cmp(OFF_A(curfam) + id, o, id);
    if (o == a) cat_a++;
    else if (o == b) cat_b++;
    else if (curfam == 2 && o == (uint8_t)(a ^ 0x80 ^ (1 << t))) cat_c++;
    else cat_o++;
    if (curfam == 0) {
        uint8_t rev = ((a & 0x7F) > (b & 0x7F)) ? a : b, full = a < b ? a : b;
        vrev += o != rev;
        vfull += o != full;
    }
}

static void sink_t_(uint32_t id, uint8_t o) { cmp(OFF_T + id, o, id); }

/* C1 and K: the team's encoder against the model's table, and decoding of exact codewords, with distinct bytes in the
 * blocks of one call. */
static void run_c1k(void) {
    uint64_t msgw[VEC_N1_SIZE_64 + 64] __attribute__((aligned(64)));
    uint8_t *msg = (uint8_t *)msgw, *c = (uint8_t *)cdw, *out = (uint8_t *)outw;
    long checked = 0, bad = 0, kcases = 0, kwrong = 0, kor80 = 0;
    int first_bad = -1;
    for (int start = 0; start < 256; start += PARAM_N1) {
        memset(msgw, 0, sizeof msgw);
        for (int i = 0; i < PARAM_N1; i++) msg[i] = (uint8_t)(start + i);
        reed_muller_encode(cdw, msgw);
        for (int i = 0; i < PARAM_N1; i++) {
            checked++;
            if (memcmp(c + (size_t)i * BLK, cw[(uint8_t)(start + i)], BLK)) { bad++; if (first_bad < 0) first_bad = (uint8_t)(start + i); }
        }
        if (first_bad >= 0 && bad == 1) {
            uint8_t x = (uint8_t)first_bad;
            int i = (x - start + 256) % 256;
            printf("SAMPLE C1 byte %02x team", x);
            for (int j = 0; j < 16; j++) printf(" %02x", c[(size_t)i * BLK + j]);
            printf(" model");
            for (int j = 0; j < 16; j++) printf(" %02x", cw[x][j]);
            printf("\n");
        }
        for (int i = 0; i < PARAM_N1; i++) memcpy(c + (size_t)i * BLK, cw[(uint8_t)(start + i)], BLK);
        reed_muller_decode(outw, cdw);
        for (int i = 0; i < PARAM_N1 && start + i < 256; i++) {
            uint8_t x = (uint8_t)(start + i);
            kcases++;
            kwrong += out[i] != x;
            kor80 += out[i] == (x | 0x80);
        }
    }
    printf("C1 blocks_checked %ld bad %ld first_bad %d\n", checked, bad, first_bad);
    printf("K cases %ld wrong_vs_x %ld eq_x_or_80 %ld\n", kcases, kwrong, kor80);
}

static void run_a(void) {
    char n[64];
    load_exp();
    snprintf(n, sizeof n, "fam_m%d.bin", MULT);
    uint8_t *fam = load(n, (size_t)4 * NP * BLK), y[BLK];
    static const char *names[4] = {"A1", "A2", "A3", "A4"};
    for (curfam = 0; curfam < 4; curfam++) {
        reset();
        curname = names[curfam];
        sink = sink_a;
        for (int si = 0; si < NP; si++) {
            const uint8_t *F = fam + ((size_t)curfam * NP + si) * BLK;
            for (int a = 0; a < 256; a++) {
                for (int j = 0; j < BLK; j++) y[j] = cw[a][j] ^ F[j];
                push(y, (uint32_t)(si * 256 + a));
            }
        }
        flush();
        printf("A %s cases %d mismatch_M %ld mismatch_V %ld mismatch_P %ld out_a %ld out_b %ld out_c %ld out_other %ld vs_reversed %ld vs_fullbyte %ld\n",
               names[curfam], NP * 256, mM, mV, mP, cat_a, cat_b, cat_c, cat_o, vrev, vfull);
    }
}

static void run_t(void) {
    char n[64];
    load_exp();
    snprintf(n, sizeof n, "slist_m%d.bin", MULT);
    uint8_t *sl = load(n, (size_t)NP * DD * 2), F[BLK], y[BLK];
    reset();
    curname = "T";
    sink = sink_t_;
    for (int si = 0; si < NP; si++) {
        memset(F, 0, BLK);
        for (int w = 0; w <= DD; w++) {
            if (w) {
                size_t k = ((size_t)si * DD + (size_t)(w - 1)) * 2;
                unsigned q = (unsigned)sl[k] | ((unsigned)sl[k + 1] << 8);
                F[q >> 3] ^= (uint8_t)(1u << (q & 7));
            }
            for (int a = 0; a < 256; a++) {
                for (int j = 0; j < BLK; j++) y[j] = cw[a][j] ^ F[j];
                push(y, (uint32_t)(((size_t)si * (DD + 1) + (size_t)w) * 256 + (size_t)a));
            }
        }
    }
    flush();
    printf("T cases %zu mismatch_M %ld mismatch_V %ld mismatch_P %ld\n", NT, mM, mV, mP);
}

static void print_hex(const char *label, const uint8_t *p, int n) {
    printf("%s", label);
    for (int i = 0; i < n; i++) printf("%02x", p[i]);
    printf("\n");
}

static void run_b(void) {
    const char *name = PARAM_N1 == 46 ? "partb_HQC-1.bin" : PARAM_N1 == 90 ? "partb_HQC-5.bin" : NULL;
    if (!name) { printf("B not_applicable\n"); return; }
    uint8_t *p = load(name, (size_t)6 + PARAM_K + PARAM_N1 + BLK + 3 * PARAM_N1);
    int B0 = p[4], B1 = p[5];
    const uint8_t *msg = p + 6, *rs = msg + PARAM_K, *E = rs + PARAM_N1, *xnote = E + BLK, *xzero = xnote + PARAM_N1,
                  *xsingle = xzero + PARAM_N1;
    static uint64_t saved[VEC_N1N2_SIZE_64 + 64] __attribute__((aligned(64)));
    static uint64_t yb[VEC_N1N2_SIZE_64 + 64] __attribute__((aligned(64)));
    uint8_t *c = (uint8_t *)cdw, *out = (uint8_t *)outw;
    printf("B set %s B %d..%d\n", name, B0, B1);
    for (int which = 0; which < 2; which++) {
        const char *lab = which ? "zero" : "note";
        uint64_t mw[64] __attribute__((aligned(64)));
        memset(mw, 0, sizeof mw);
        if (!which) memcpy(mw, msg, PARAM_K);
        memset(cdw, 0, sizeof cdw);
        code_encode(cdw, mw);
        int eq = 0;
        for (int i = 0; i < PARAM_N1; i++) eq += !memcmp(c + (size_t)i * BLK, cw[which ? 0 : rs[i]], BLK);
        printf("B51 %s blocks_equal %d of %d\n", lab, eq, PARAM_N1);
        if (!which) memcpy(saved, cdw, sizeof cdw);
        for (int i = B0; i <= B1; i++)
            for (int j = 0; j < BLK; j++) c[(size_t)i * BLK + j] ^= E[j];
        memcpy(yb, cdw, sizeof cdw);
        reed_muller_decode(outw, cdw);
        int wrong = 0, lo = -1, hi = -1, outside = 0, mism = 0;
        for (int i = 0; i < PARAM_N1; i++) {
            uint8_t sent = which ? 0 : rs[i];
            if (out[i] != sent) { wrong++; if (lo < 0) lo = i; hi = i; if (i < B0 || i > B1) outside++; }
            mism += out[i] != (which ? xzero[i] : xnote[i]);
        }
        printf("B53 %s wrong_blocks %d first %d last %d outside_B %d\n", lab, wrong, lo, hi, outside);
        printf("B55 %s mismatch_model %d\n", lab, mism);
        print_hex(which ? "B5x zero outputs " : "B5x note outputs ", out, PARAM_N1);
        uint64_t mo[64] __attribute__((aligned(64)));
        memset(mo, 0, sizeof mo);
        memcpy(cdw, yb, sizeof cdw);
        code_decode(mo, cdw);
        int same = !memcmp(mo, which ? (const void *)mw : (const void *)msg, PARAM_K);
        printf("B56 %s code_decode_equals_message %d\n", lab, same);
        print_hex(which ? "B5x zero code_decode " : "B5x note code_decode ", (uint8_t *)mo, PARAM_K);
    }
    int sw = 0, sm = 0;
    for (int i = 0; i < PARAM_N1; i++) {
        memcpy(cdw, saved, sizeof cdw);
        for (int j = 0; j < BLK; j++) c[(size_t)i * BLK + j] ^= E[j];
        reed_muller_decode(outw, cdw);
        sw += out[i] != rs[i];
        sm += out[i] != xsingle[i];
    }
    printf("B53a single_block_wrong %d of %d mismatch_model %d\n", sw, PARAM_N1, sm);
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: harness <data dir> <c1k|b|a|t>\n"); return 2; }
    dir = argv[1];
    int n = 0;
    for (int s = 1; s < 256; s++)
        if (s & 0x7F) pairs[n++] = (uint8_t)s;
    printf("META mult %d n1 %d n2 %d k %d mode %s\n", MULT, PARAM_N1, PARAM_N2, PARAM_K, argv[2]);
    char nm[64];
    snprintf(nm, sizeof nm, "cw_m%d.bin", MULT);
    uint8_t *t = load(nm, (size_t)256 * BLK);
    memcpy(cw, t, sizeof cw);
    free(t);
    if (!strcmp(argv[2], "c1k")) run_c1k();
    else if (!strcmp(argv[2], "b")) run_b();
    else if (!strcmp(argv[2], "a")) run_a();
    else if (!strcmp(argv[2], "t")) run_t();
    else { printf("ERROR unknown mode\n"); return 2; }
    printf("END\n");
    return 0;
}
