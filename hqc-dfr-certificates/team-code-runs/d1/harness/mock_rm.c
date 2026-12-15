/* Local plumbing test only, never used in D1: a stand-in for the team's reed_muller_encode and reed_muller_decode,
 * written from the specification (sum of copies, fast Hadamard transform, first strict maximum, sign for the top
 * bit), in the model's byte layout. With -DMOCK_W=<W> its search stops at L = min(max|t| - 1, W), as the emulation
 * of the F1 AVX2 find_peaks does. code_encode and code_decode are empty stubs (part (b) is not tested here). */
#include <stdint.h>
#include <string.h>
#include "code.h"
#include "parameters.h"
#include "reed_muller.h"

#define MULT CEIL_DIVIDE(PARAM_N2, 128)
#define BLK (16 * MULT)

static int bitq(const uint8_t *b, int q) { return (b[q >> 3] >> (7 - (q & 7))) & 1; }

void reed_muller_encode(uint64_t *cdw, const uint64_t *msg) {
    const uint8_t *m = (const uint8_t *)msg;
    uint8_t *c = (uint8_t *)cdw;
    for (int i = 0; i < PARAM_N1; i++) {
        uint8_t *blk = c + (size_t)i * BLK;
        memset(blk, 0, BLK);
        for (int q = 0; q < 128 * MULT; q++)
            if ((m[i] >> 7) ^ __builtin_parity((unsigned)((m[i] & 0x7F) & (q & 127)))) blk[q >> 3] |= (uint8_t)(1u << (7 - (q & 7)));
    }
}

void reed_muller_decode(uint64_t *msg, const uint64_t *cdw) {
    uint8_t *m = (uint8_t *)msg;
    const uint8_t *c = (const uint8_t *)cdw;
    for (int i = 0; i < PARAM_N1; i++) {
        const uint8_t *blk = c + (size_t)i * BLK;
        int f[128];
        for (int p = 0; p < 128; p++) {
            int s = 0;
            for (int k = 0; k < MULT; k++) s += 1 - 2 * bitq(blk, 128 * k + p);
            f[p] = s;
        }
        for (int len = 1; len < 128; len <<= 1)
            for (int j = 0; j < 128; j += 2 * len)
                for (int k = j; k < j + len; k++) { int x = f[k], y = f[k + len]; f[k] = x + y; f[k + len] = x - y; }
        int mx = 0;
        for (int k = 0; k < 128; k++) { int a = f[k] < 0 ? -f[k] : f[k]; if (a > mx) mx = a; }
        int L = mx / 2 - 1;
#ifdef MOCK_W
        if (L > MOCK_W) L = MOCK_W;
#endif
        int idx = 0;
        for (int k = 0; k < 128; k++) { int a = (f[k] < 0 ? -f[k] : f[k]) / 2; if (a > L) { idx = k; break; } }
        m[i] = (uint8_t)(idx | (f[idx] < 0 ? 0x80 : 0));
    }
}

void code_encode(uint64_t *em, const uint64_t *m) { (void)m; memset(em, 0, (size_t)VEC_N1N2_SIZE_64 * 8); }
void code_decode(uint64_t *m, const uint64_t *em) { (void)em; memset(m, 0, PARAM_K); }
