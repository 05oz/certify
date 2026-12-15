# D1, review edits 9 and 12: assertions on the model's inputs, 5.3a, and an emulated AVX2 find_peaks D_W.
# D_W (src/x86_64/avx256/reed_muller.c at F1, lines 160-232): t[i] = dist(y, C(i)) - d for i = 0..127; L = min(max|t| - 1, W);
# output index = the lowest i with |t[i]| > L; top bit set when t[i] > 0. W = 1 << (5 + m/2) at F1 (V), 1 << (6 + m/2) at F2 (P).
import sys, json, hashlib, subprocess, importlib.util
OUT, CERTIFY = sys.argv[1], sys.argv[2]
def sha(b): return hashlib.sha256(b).hexdigest()
for path, local in (("hqc-dfr-certificates/tie_rule_check.py", "tie_rule_check.py"), ("hqc-dfr-certificates/cert/HQC-1.cert.json", "HQC-1.cert.json"), ("hqc-dfr-certificates/cert/HQC-5.cert.json", "HQC-5.cert.json")):
    tag = subprocess.run(["git", "-C", CERTIFY, "show", f"v0.21.1:{path}"], capture_output=True, check=True).stdout
    assert sha(tag) == sha(open(f"{OUT}/note/{local}", "rb").read()), local
spec = importlib.util.spec_from_file_location("trc", f"{OUT}/note/tie_rule_check.py"); trc = importlib.util.module_from_spec(spec); spec.loader.exec_module(trc)
par = lambda x: bin(x).count("1") & 1
def C(x, m):
    a, b7 = x & 0x7F, x >> 7
    w = sum(1 << p for p in range(128) if b7 ^ par(a & p)); return sum(w << (128 * c) for c in range(m))
R = {}
for m in (3, 5):
    d = 64 * m; CW = [C(x, m) for x in range(256)]; key = f"m={m}"
    assert all(CW[x] ^ CW[z] == CW[x ^ z] for x in range(256) for z in range(256)), "linearity"
    supp = [q for q in range(2 * d) if CW[0x7F] >> q & 1]
    E = sum(1 << P for P in trc.tie_pattern(m)); assert E == sum(1 << q for q in supp[-(d // 2):]), "E is the last d/2 of supp C(0x7F)"
    def h_of(F): return [abs((F ^ CW[u]).bit_count() - d) for u in range(128)]
    def count(F, W):  # mismatches of D_W against M over all 256 bytes a, for y = C(a) ^ F, via |t[i]| = h[low7(a) ^ i]
        h = h_of(F); mx = max(h); L = min(mx - 1, W)
        if L == mx - 1: return 0
        U = [u for u in range(128) if h[u] > L]; Umax = [u for u in range(128) if h[u] == mx]
        return 2 * sum(min(a7 ^ u for u in U) != min(a7 ^ u for u in Umax) for a7 in range(128))
    def direct(a, F, W):  # literal emulation on one word, as a check of the shortcut above
        y = CW[a] ^ F; t = [(y ^ CW[i]).bit_count() - d for i in range(128)]; mx = max(abs(v) for v in t); L = min(mx - 1, W)
        i = min(j for j in range(128) if abs(t[j]) > L); return i | (0x80 if t[i] > 0 else 0)
    def M(a, F):
        y = CW[a] ^ F; dist = [(y ^ CW[z]).bit_count() for z in range(256)]; dm = min(dist)
        return min((z for z in range(256) if dist[z] == dm), key=lambda z: z & 0x7F)
    pairs = [s for s in range(1, 256) if s & 0x7F]
    for label, W in (("V", 1 << (5 + m // 2)), ("P", 1 << (6 + m // 2))):
        res = {"K": count(0, W)}; spot = 0
        for fam in ("A1", "A2", "A3", "A4", "T"):
            n = 0
            for s in pairs:
                S = [q for q in range(2 * d) if CW[s] >> q & 1]
                if fam == "T":
                    for w in range(d + 1):
                        F = sum(1 << q for q in S[:w]); n += count(F, W)
                        if s in (1, 0x15, 0x95, 0xFF) and w in (d // 2 - 31, d // 2 - 1, d // 2, d // 2 + 1, d // 2 + 31):
                            h = h_of(F); mx = max(h); L = min(mx - 1, W); U = [u for u in range(128) if h[u] > L]; Umax = [u for u in range(128) if h[u] == mx]
                            for a in (0, 0x7F, 0xC3):
                                assert (direct(a, F, W) != M(a, F)) == (min((a & 0x7F) ^ u for u in U) != min((a & 0x7F) ^ u for u in Umax)), ("shortcut T", s, w, a)
                                spot += 1
                    continue
                if fam == "A1": F = S[: d // 2]
                elif fam == "A2": F = S[d // 2:]
                else:
                    F = []
                    for c in range(m):
                        Sc = [q for q in S if 128 * c <= q < 128 * (c + 1)]; F += Sc[:32] if fam == "A3" else Sc[:31] + [Sc[32]]
                Fi = sum(1 << q for q in F); n += count(Fi, W)
                for a in (0, 0x7F, 0xC3):
                    lit = direct(a, Fi, W) != M(a, Fi); spot += 1
                    h = h_of(Fi); mx = max(h); L = min(mx - 1, W); U = [u for u in range(128) if h[u] > L]; Umax = [u for u in range(128) if h[u] == mx]
                    assert lit == (min((a & 0x7F) ^ u for u in U) != min((a & 0x7F) ^ u for u in Umax)), ("shortcut", fam, s, a)
            res[fam] = n
        R[f"{key} {label} (W = {W}) mismatches of D_W against M"] = res
    # 5.3a: e in any single block, note message: every block decodes wrongly (model)
for name, m, n1 in (("HQC-1", 3, 46), ("HQC-5", 5, 90)):
    d = 64 * m; CW = [C(x, m) for x in range(256)]; E = sum(1 << P for P in trc.tie_pattern(m))
    code = list(bytes.fromhex(json.load(open(f"{OUT}/note/{name}.cert.json"))["results"]["rs_codeword_hex"]))
    wrong = 0
    for i in range(n1):
        y = CW[code[i]] ^ E; dist = [(y ^ CW[z]).bit_count() for z in range(256)]; dm = min(dist)
        Mx = min((z for z in range(256) if dist[z] == dm), key=lambda z: z & 0x7F); wrong += Mx != code[i]
    R[f"{name} 5.3a: e in one block, every block i = 0..n1-1, note message: blocks decoded wrongly"] = f"{wrong} of {n1}"
txt = json.dumps(R, indent=1); open(f"{OUT}/model/emulation-results.json", "w").write(txt); print(txt)
print("assertions passed: tag hashes of tie_rule_check.py and both certificates; linearity; E = last d/2 of supp C(0x7F); shortcut = literal emulation on sampled words")
print("results sha256", sha(txt.encode()), "script sha256", sha(open(sys.argv[0], "rb").read()))
