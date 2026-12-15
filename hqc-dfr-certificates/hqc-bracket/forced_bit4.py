# Item 1 remainder (task 12 fix 1): for HQC-3, record for each symbol whose bit-4 row msg_search skipped whether
# bit 4 is forced to 1 (row dependent: implied by the system) or to 0 (row inconsistent with it) on the family.
# Replicates msg_search.system() exactly up to the bit-4 loop, recording add()'s answer for every symbol.
import json, os, sys
HB = sys.argv[1]
sys.path.insert(0, HB)
import bracket_lib as B
V = B.V
setname = "HQC-3"
S = V.SPEC[setname]; n1, k1 = S["n1"], S["k1"]
g = V.RS_GEN_PRINTED[setname]
nv = 8 * k1
E = [int.from_bytes(bytes(V.rs_encode(list((1 << u).to_bytes(k1, "little")), n1, k1, g)), "little") for u in range(nv)]
piv = {}
def add(q):
    mask, rhs = sum(((E[u] >> q) & 1) << u for u in range(nv)), 1
    while mask:
        p = mask.bit_length() - 1
        if p not in piv:
            piv[p] = (mask, rhs); return "new"
        mask, rhs = mask ^ piv[p][0], rhs ^ piv[p][1]
    return "bad" if rhs else "dep"
for i in range(n1):
    for bit in (6, 5):
        assert add(8 * i + bit) != "bad"
ans = {}
bit4 = []
for i in range(n1):
    if len(bit4) < 56:
        r = add(8 * i + 4)
        ans[i] = r
        if r == "new": bit4.append(i)
rec = json.load(open(os.path.join(HB, "search-HQC-3.json")))
assert bit4 == rec["system"]["bit_4_symbols"], "bit-4 symbols differ from the record"
assert len(piv) == rec["rank"], (len(piv), rec["rank"])
skipped = [i for i in range(n1) if ans[i] != "new"]
print("rank", len(piv), "bit-4 rows new:", len(bit4), "skipped:", skipped)
for i in skipped:
    print("symbol %d: row %s -> bit 4 forced to %d on the family" % (i, ans[i], 1 if ans[i] == "dep" else 0))
# cross-check against the encoded top messages of the record
for t in rec["top"]:
    m = bytes.fromhex(t["message_hex"])
    c = V.rs_encode(list(m), n1, k1, g)
    got = {i: (c[i] >> 4) & 1 for i in skipped}
    exp = {i: 1 if ans[i] == "dep" else 0 for i in skipped}
    assert got == exp, (t["message_hex"], got, exp)
    assert all((c[i] >> 6) & 1 and (c[i] >> 5) & 1 for i in range(n1))
print("checked on the", len(rec["top"]), "recorded top messages: bits 6 and 5 set on all 56 symbols, skipped bit-4 values as forced")
