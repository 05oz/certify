# hqc-bracket/msg_search.py
#!/usr/bin/env python3
"""msg_search.py SET : the message search of design section 2.  Writes search-SET.json.

Unknown u = 8 b + t is bit t of message byte b, so a solution x, read as a little-endian integer, is the message.
Codewords are packed the same way: symbol i is byte i of a little-endian integer."""
import heapq
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import bracket_lib as B

V = B.V
BIT4 = {"HQC-1": 10, "HQC-3": 56, "HQC-5": 50}       # number of symbols that also get bit 4, taken in index order


def system(setname):
    """bits 6 and 5 set on every symbol, bit 4 set on the first BIT4 symbols whose row is new.
       Returns (particular solution, kernel basis, linear encoder, rank, symbols with a bit-4 row)."""
    S = V.SPEC[setname]
    n1, k1 = S["n1"], S["k1"]
    g = V.RS_GEN_PRINTED[setname]
    B.need(g == V.rs_generator_from_roots(S["t1"]), "printed generator = product over the roots")
    nv = 8 * k1
    E = [int.from_bytes(bytes(V.rs_encode(list((1 << u).to_bytes(k1, "little")), n1, k1, g)), "little") for u in range(nv)]
    piv = {}                                          # leading bit -> (row mask, right side)

    def add(q):                                       # equation: bit q of the packed codeword equals 1
        mask, rhs = sum(((E[u] >> q) & 1) << u for u in range(nv)), 1
        while mask:
            p = mask.bit_length() - 1
            if p not in piv:
                piv[p] = (mask, rhs)
                return "new"
            mask, rhs = mask ^ piv[p][0], rhs ^ piv[p][1]
        return "bad" if rhs else "dep"
    for i in range(n1):
        for bit in (6, 5):
            B.need(add(8 * i + bit) != "bad", "bits 6 and 5 are consistent")
    bit4 = []
    for i in range(n1):
        if len(bit4) < BIT4[setname] and add(8 * i + 4) == "new":   # a dependent or inconsistent row is skipped
            bit4.append(i)

    def back(x, hom):                                 # a row with leading bit p has no bit above p
        for p in sorted(piv):
            m, r = piv[p]
            if ((m & x).bit_count() + (0 if hom else r)) & 1:
                x |= 1 << p
        return x

    def enc(x):
        c = 0
        while x:
            b = x & -x
            c ^= E[b.bit_length() - 1]
            x ^= b
        return c
    return back(0, False), [back(1 << f, True) for f in range(nv) if f not in piv], enc, len(piv), bit4


def top64(c0, D, n1, k1, keep=64):
    """Gray-code walk over c0 + span(D).  Returns [(sum of the low 7 bits, message hex)], largest sum first,
       ties by smallest hex."""
    LOW = int.from_bytes(b"\x7f" * n1, "little")
    sh = 8 * (n1 - k1)
    heap = []                                         # min-heap of (sum, minus the message read as a hex number)

    def offer(cw, s):
        key = (s, -int.from_bytes((cw >> sh).to_bytes(k1, "little"), "big"))
        if len(heap) < keep:
            heapq.heappush(heap, key)
        elif key > heap[0]:
            heapq.heapreplace(heap, key)
    cw = c0
    offer(cw, sum((cw & LOW).to_bytes(n1, "little")))
    thr = 0
    for g in range(1, 1 << len(D)):
        cw ^= D[(g & -g).bit_length() - 1]
        s = sum((cw & LOW).to_bytes(n1, "little"))
        if s >= thr:
            offer(cw, s)
            if len(heap) == keep:
                thr = heap[0][0]
    return [(s, "%0*x" % (2 * k1, -v)) for s, v in sorted(heap, reverse=True)]


def in_family(cw, bit4):
    return all((c & 0x60) == 0x60 for c in cw) and all(cw[i] & 0x10 for i in bit4)


def brute(setname, x0, ker, bit4, keep=64):
    """the same list for x0 + span(ker), every member encoded from scratch with rs_encode"""
    S = V.SPEC[setname]
    rows = []
    for t in range(1 << len(ker)):
        x = x0
        for i, kv in enumerate(ker):
            if (t >> i) & 1:
                x ^= kv
        msg = x.to_bytes(S["k1"], "little")
        cw = V.rs_encode(list(msg), S["n1"], S["k1"], V.RS_GEN_PRINTED[setname])
        B.need(in_family(cw, bit4), "member of the subfamily satisfies the system")
        rows.append((-sum(c & 0x7F for c in cw), msg.hex()))
    return [(-a, m) for a, m in sorted(rows)[:keep]]


def main(argv):
    if len(argv) != 2 or argv[1] not in V.SPEC:
        print(__doc__)
        return 2
    setname = argv[1]
    S = V.SPEC[setname]
    n1, k1 = S["n1"], S["k1"]
    x0, ker, enc, rank, bit4 = system(setname)
    B.need(top64(enc(x0), [enc(k) for k in ker[:10]], n1, k1) == brute(setname, x0, ker[:10], bit4),
           "Gray walk = brute force on the 2^10 subfamily")
    print("brute-force test on the 2^%d subfamily: PASS" % min(10, len(ker)))
    top = top64(enc(x0), [enc(k) for k in ker], n1, k1)
    rows = []
    for s, mh in top:
        cw = B.symbols(setname, mh)
        B.need(in_family(cw, bit4) and sum(c & 0x7F for c in cw) == s, "reported message re-encodes into its constraints")
        rows.append({"message_hex": mh, "sum_low7": s, "mean_low7": s / n1, "min_low7": min(c & 0x7F for c in cw)})
    rec = {"set": setname, "system": {"bits_6_and_5": "all %d symbols" % n1, "bit_4_symbols": bit4, "unknowns": 8 * k1},
           "rank": rank, "family_log2": len(ker), "kernel_sha256": V.digest([x0] + ker),
           "brute_force_subfamily_log2": min(10, len(ker)), "top": rows}
    out = "search-%s.json" % setname
    with open(out, "w") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
        f.write("\n")
    print("P1 %s: rank %d, family 2^%d ; bit 4 on %d symbols" % (setname, rank, len(ker), len(bit4)))
    print("P2 %s: best message %s, mean low 7 bits %.4f, min %d ; written %s" % (
        setname, rows[0]["message_hex"], rows[0]["mean_low7"], rows[0]["min_low7"], out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
