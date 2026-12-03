#!/usr/bin/env python3
"""
Tamper tests for verify_hqc_lb.py (standard library only).

Each case changes ONE field of a valid certificate and runs the verifier on the changed file.
The verifier must REJECT every changed certificate (exit code 1) and ACCEPT the unchanged one (exit code 0).

    python3 -I tamper/run_tamper_tests.py         HQC-1 cases (about a minute)
    python3 -I tamper/run_tamper_tests.py --hqc5  adds three HQC-5 cases (about a minute more)

The verifier is started as a separate process with python -I, so no file next to it can stand in for a module it
imports. It refuses to run without -I or under -O. Eight HQC-1 cases were added for version 0.21.1: five change no
number but add a field or change a type, one moves a floating-point field by 1e-7, and two change the form of the
configuration (a key added to c_centre; c_shift written as true).

Writes tamper/cases/*.json (the changed certificates) and tamper/tamper_tests.log.
Exit code 0 iff every case behaved as required.
"""
import sys

if __name__ == "__main__" and (not sys.flags.isolated or sys.flags.optimize):
    sys.stderr.write("run_tamper_tests.py: run it as  python3 -I tamper/run_tamper_tests.py --hqc5  (isolated mode, without -O); README section 2\n")
    sys.exit(2)
import os
import json
import copy
import time
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VERIFIER = os.path.join(ROOT, "verify_hqc_lb.py")
CASES = os.path.join(HERE, "cases")


def bump_hex(hs, delta):
    return "%x" % (int(hs, 16) + delta)


def flip_hexdigit(hs, pos):
    d = int(hs[pos], 16) ^ 1
    return hs[:pos] + "%x" % d + hs[pos + 1:]


def setp(dct, path, value):
    for k in path[:-1]:
        dct = dct[k]
    dct[path[-1]] = value


def getp(dct, path):
    for k in path:
        dct = dct[k]
    return dct


def cases_for(name, cert):
    """list of (label, description, mutated certificate)"""
    out = []

    def add(label, desc, fn):
        c = copy.deepcopy(cert)
        fn(c)
        out.append((label, desc, c))

    msg = cert["message_hex"]
    add("message_nibble", "message_hex: one hex digit changed (%s -> %s)" % (msg[:4], flip_hexdigit(msg, 3)[:4]),
        lambda c: setp(c, ("message_hex",), flip_hexdigit(msg, 3)))
    add("L_num_plus_1", "results.L.num_hex: numerator of L raised by 1",
        lambda c: setp(c, ("results", "L", "num_hex"), bump_hex(c["results"]["L"]["num_hex"], 1)))
    if name != "HQC-1":
        add("Dn_hi_minus_1", "results.eq8.Dn_hi_hex: upper end of the enclosure of Pr[S_n = s] lowered by one unit",
            lambda c: setp(c, ("results", "eq8", "Dn_hi_hex"), bump_hex(c["results"]["eq8"]["Dn_hi_hex"], -1)))
        return out
    add("L_num_minus_1", "results.L.num_hex: numerator of L lowered by 1 (a weaker statement, still not what is recomputed)",
        lambda c: setp(c, ("results", "L", "num_hex"), bump_hex(c["results"]["L"]["num_hex"], -1)))
    add("low7_entry", "results.low7[0]: %d -> %d" % (cert["results"]["low7"][0], cert["results"]["low7"][0] - 1),
        lambda c: c["results"]["low7"].__setitem__(0, c["results"]["low7"][0] - 1))
    add("rs_codeword_byte", "results.rs_codeword_hex: one hex digit changed",
        lambda c: setp(c, ("results", "rs_codeword_hex"), flip_hexdigit(c["results"]["rs_codeword_hex"], 5)))
    add("count_Q2", "results.block_counts.Q2_hex[50]: exact pair count raised by 1",
        lambda c: c["results"]["block_counts"]["Q2_hex"].__setitem__(50, bump_hex(c["results"]["block_counts"]["Q2_hex"][50], 1)))
    add("count_T1", "results.block_counts.T1_hex[10]: exact tie count raised by 1",
        lambda c: c["results"]["block_counts"]["T1_hex"].__setitem__(10, bump_hex(c["results"]["block_counts"]["T1_hex"][10], 1)))
    add("count_B1", "results.block_counts.B1_hex[70]: exact beat count lowered by 1",
        lambda c: c["results"]["block_counts"]["B1_hex"].__setitem__(70, bump_hex(c["results"]["block_counts"]["B1_hex"][70], -1)))
    add("Dn_hi_minus_1", "results.eq8.Dn_hi_hex: upper end of the enclosure of Pr[S_n = s] lowered by one unit",
        lambda c: setp(c, ("results", "eq8", "Dn_hi_hex"), bump_hex(c["results"]["eq8"]["Dn_hi_hex"], -1)))
    add("R_digest", "results.dp.R_sha256: one hex digit changed",
        lambda c: setp(c, ("results", "dp", "R_sha256"), flip_hexdigit(c["results"]["dp"]["R_sha256"], 0)))
    add("exceeds_flag", "results.L.exceeds_claim: true -> false",
        lambda c: setp(c, ("results", "L", "exceeds_claim"), False))
    add("claim_exponent", "claim_log2: %d -> %d" % (cert["claim_log2"], cert["claim_log2"] + 1),
        lambda c: setp(c, ("claim_log2",), c["claim_log2"] + 1))
    add("param_t1", "params.t1: %d -> %d" % (cert["params"]["t1"], cert["params"]["t1"] - 1),
        lambda c: setp(c, ("params", "t1"), c["params"]["t1"] - 1))
    add("param_w", "params.w: %d -> %d (the v5.0 value)" % (cert["params"]["w"], cert["params"]["w"] - 1),
        lambda c: setp(c, ("params", "w"), c["params"]["w"] - 1))
    add("set_name", "set: HQC-1 -> HQC-5", lambda c: setp(c, ("set",), "HQC-5"))
    add("config_u_window", "config.u_window: upper end lowered by 1 (a sound configuration, but not the one the numbers belong to)",
        lambda c: c["config"]["u_window"].__setitem__(1, c["config"]["u_window"][1] - 1))
    add("config_precision", "config.P_dp: %d -> %d" % (cert["config"]["P_dp"], cert["config"]["P_dp"] + 8),
        lambda c: setp(c, ("config", "P_dp"), c["config"]["P_dp"] + 8))
    add("config_tilt", "config.tilt: [11, 5] -> [12, 5]", lambda c: setp(c, ("config", "tilt"), [12, 5]))
    add("config_tilt_invalid", "config.tilt: [11, 5] -> [32, 5] (reference probability 1, not allowed)", lambda c: setp(c, ("config", "tilt"), [32, 5]))
    add("schema", "schema string changed", lambda c: setp(c, ("schema",), c["schema"] + "x"))
    add("results_extra_field", "results.L.upper_bound_log2 = -100.0 added (a field the builder does not write)",
        lambda c: setp(c, ("results", "L", "upper_bound_log2"), -100.0))
    add("top_extra_field", "a top-level field statement added (a field the builder does not write)",
        lambda c: setp(c, ("statement",), "L > 2^-100"))
    add("type_den_log2", "results.L.den_log2: %d -> %d.0 (same value, a float)" % (cert["results"]["L"]["den_log2"], cert["results"]["L"]["den_log2"]),
        lambda c: setp(c, ("results", "L", "den_log2"), float(c["results"]["L"]["den_log2"])))
    add("type_exceeds_claim", "results.L.exceeds_claim: true -> 1 (equal in Python, not the same JSON type)",
        lambda c: setp(c, ("results", "L", "exceeds_claim"), 1))
    add("type_param_w", "params.w: %d -> %d.0 (same value, a float)" % (cert["params"]["w"], cert["params"]["w"]),
        lambda c: setp(c, ("params", "w"), float(c["params"]["w"])))
    add("float_L_log2", "results.L.log2 moved by +1e-7 (inside the relative 1e-9 that v0.21.0 allowed)",
        lambda c: setp(c, ("results", "L", "log2"), c["results"]["L"]["log2"] + 1e-7))
    add("config_extra_key", "config.c_centre.L_log2 = -100 added (a key the builder does not write)",
        lambda c: setp(c, ("config", "c_centre", "L_log2"), -100))
    add("config_bool", "config.c_shift: %d -> true (a boolean where an integer is required)" % cert["config"]["c_shift"],
        lambda c: setp(c, ("config", "c_shift"), True))
    return out


def run(path):
    t0 = time.perf_counter()
    r = subprocess.run([sys.executable, "-I", VERIFIER, path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    fails = [ln.strip() for ln in r.stdout.splitlines() if ln.strip().startswith("[FAIL]")]
    last = [ln for ln in r.stdout.splitlines() if ln.startswith("CERTIFICATE")]
    return r.returncode, fails, (last[-1] if last else "(no verdict line)"), time.perf_counter() - t0


def main():
    names = ["HQC-1"] + (["HQC-5"] if "--hqc5" in sys.argv else [])
    os.makedirs(CASES, exist_ok=True)
    lines = []

    def out(s=""):
        print(s)
        lines.append(s)
        sys.stdout.flush()

    all_ok = True
    out("tamper tests for verify_hqc_lb.py ; python %s" % sys.version.split()[0])
    for name in names:
        base = os.path.join(ROOT, "cert", "%s.cert.json" % name)
        with open(base) as f:
            cert = json.load(f)
        out("")
        out("%s" % name)
        rc, fails, verdict, dt = run(base)
        ok = (rc == 0)
        all_ok &= ok
        out("  %-22s %-9s exit %d  %5.1f s  unchanged certificate  ->  %s" % ("control", "OK" if ok else "WRONG", rc, dt, verdict))
        for label, desc, c in cases_for(name, cert):
            path = os.path.join(CASES, "%s_%s.json" % (name, label))
            with open(path, "w") as f:
                json.dump(c, f, indent=1, sort_keys=True)
                f.write("\n")
            rc, fails, verdict, dt = run(path)
            ok = (rc == 1 and verdict.startswith("CERTIFICATE REJECTED"))
            all_ok &= ok
            out("  %-22s %-9s exit %d  %5.1f s  %s" % (label, "REJECTED" if ok else "WRONG", rc, dt, desc))
            for fl in fails[:4]:
                out("        %s" % fl[:150])
            if len(fails) > 4:
                out("        ... and %d more failed checks" % (len(fails) - 4))
    out("")
    out("RESULT: %s" % ("every changed certificate was rejected and every unchanged one accepted" if all_ok else "AT LEAST ONE CASE BEHAVED WRONGLY"))
    with open(os.path.join(HERE, "tamper_tests.log"), "w") as f:
        f.write("\n".join(lines) + "\n")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
