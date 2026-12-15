/* Item 6 (task 12 fix 6): the HQC team's reed_solomon_encode and code_encode (one tree, one parameter set) on the
 * cases written by item6_data.py, against the Reed-Solomon codewords of our encoder (cases.json) and the model's inner
 * codewords (cw_m<MULT>.bin, D1's model). Predictions: d1/item6/PREDICTIONS-item6-v1.md.
 * Usage: item6 <data dir> <set, e.g. hqc-1>. One line per case, a summary line, END. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "code.h"
#include "parameters.h"
#include "reed_muller.h"
#include "reed_solomon.h"

#define MULT CEIL_DIVIDE(PARAM_N2, 128)
#define BLK (16 * MULT)

static uint8_t cw[256][BLK];
static uint64_t m[64] __attribute__((aligned(64)));
static uint64_t rs[VEC_N1_SIZE_64 + 64] __attribute__((aligned(64)));
static uint64_t em[VEC_N1N2_SIZE_64 + 64] __attribute__((aligned(64)));

static int hx(int c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}

static int unhex(const char *s, uint8_t *out, size_t n) {
    if (strlen(s) != 2 * n) return -1;
    for (size_t i = 0; i < n; i++) {
        int a = hx(s[2 * i]), b = hx(s[2 * i + 1]);
        if (a < 0 || b < 0) return -1;
        out[i] = (uint8_t)(16 * a + b);
    }
    return 0;
}

static void phex(const char *tag, const char *lab, const uint8_t *p, size_t n) {
    printf("%s %s ", tag, lab);
    for (size_t i = 0; i < n; i++) printf("%02x", p[i]);
    printf("\n");
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: item6 <data dir> <set>\n"); return 2; }
    char path[4096];
    snprintf(path, sizeof path, "%s/cw_m%d.bin", argv[1], MULT);
    FILE *f = fopen(path, "rb");
    if (!f) { printf("ERROR cannot open %s\n", path); return 2; }
    if (fread(cw, 1, sizeof cw, f) != sizeof cw || fgetc(f) != EOF) { printf("ERROR size of %s\n", path); return 2; }
    fclose(f);
    snprintf(path, sizeof path, "%s/cases-%s.txt", argv[1], argv[2]);
    f = fopen(path, "r");
    if (!f) { printf("ERROR cannot open %s\n", path); return 2; }
    printf("META set %s mult %d n1 %d k %d n2 %d\n", argv[2], MULT, PARAM_N1, PARAM_K, PARAM_N2);
    static char line[8192], lab[256], mh[2048], rh[2048];
    long ncase = 0, nrs = 0, nblk = 0;
    while (fgets(line, sizeof line, f)) {
        if (sscanf(line, "%255s %2047s %2047s", lab, mh, rh) != 3) { printf("ERROR bad line %ld\n", ncase + 1); return 2; }
        uint8_t msg[PARAM_K], exp[PARAM_N1];
        if (unhex(mh, msg, PARAM_K) || unhex(rh, exp, PARAM_N1)) { printf("ERROR bad hex in %s\n", lab); return 2; }
        memset(m, 0, sizeof m);
        memset(rs, 0, sizeof rs);
        memset(em, 0, sizeof em);
        memcpy(m, msg, PARAM_K);
        reed_solomon_encode(rs, m);
        int rs_eq = !memcmp(rs, exp, PARAM_N1);
        code_encode(em, m);
        int beq = 0;
        for (int i = 0; i < PARAM_N1; i++) beq += !memcmp((const uint8_t *)em + (size_t)i * BLK, cw[exp[i]], BLK);
        ncase++;
        nrs += rs_eq;
        nblk += beq == PARAM_N1;
        printf("I6 %s rs_equal %d blocks_equal %d of %d\n", lab, rs_eq, beq, PARAM_N1);
        if (!rs_eq || (strncmp(lab, "unit", 4) && strncmp(lab, "rand", 4))) phex("I6RS", lab, (const uint8_t *)rs, PARAM_N1);
    }
    fclose(f);
    printf("I6SUM cases %ld rs_equal %ld blocks_all_equal %ld\n", ncase, nrs, nblk);
    printf("END\n");
    return 0;
}
