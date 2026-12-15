#!/usr/bin/env python3
"""Figure 1 of the note: the certificate for bb108_Z.stim.

usage: python3 -I figure/make_figure_1.py      (standard library; run from any directory)

Reads circuits/bb108_Z.stim, bb108_Z.manifest.json, witnesses/bb108_Z_w8.json and
expected-output/bb108_Z.txt from the release folder, recomputes from the circuit every
number that it can (with the parser of check_dcirc.py), checks those numbers against the
checker's output, prints the facts behind the caption, and writes figure/figure-1.svg.
Nothing in the figure is typed in by hand: every count and coordinate comes from these files.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.dirname(HERE)
sys.path.insert(0, REL)
import check_dcirc as C  # noqa: E402

ACCENT = "#a8322a"
GREY = "#808080"
LIGHT = "#b8b8b8"
FONT = "Charter, 'Bitstream Charter', 'XCharter', serif"


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def facts():
    man = json.load(open(os.path.join(REL, "bb108_Z.manifest.json")))
    raw = open(os.path.join(REL, man["circuit"]), "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != man["circuit_sha256"]:
        fail("circuit hash differs from the manifest")
    text = raw.decode()
    dem = C.derive(text)
    nd, no = dem["num_detectors"], dem["num_observables"]
    masks = set(m for m, _ in dem["faults"] if m)
    parity = man["lower_bound_proj"]["keep_x_parity"]
    keep = 0
    nkeep = 0
    for d, c in enumerate(dem["det_coords"]):
        if int(c[0]) % 2 == parity:
            keep |= 1 << d
            nkeep += 1
    keep |= ((1 << no) - 1) << nd
    relaxed = set(m & keep for m in masks) - {0}

    out = open(os.path.join(REL, "expected-output", "bb108_Z.txt")).read()
    g = re.search(r"detectors (\d+) observables (\d+) distinct mechanisms (\d+)", out)
    if not g or (int(g.group(1)), int(g.group(2)), int(g.group(3))) != (nd, no, len(masks)):
        fail("DEM counts differ from the checker output")
    g = re.search(r"projected DEM: (\d+) spatial detectors, (\d+) columns; (\d+) relaxed columns project to zero", out)
    nspat, nproj, nzero = (int(x) for x in g.groups())
    steps = re.findall(r"^  projected step (\d+):.*VERIFIED", out, re.M)
    g = re.search(r"listed projected solutions: (\d+) \(sizes \[(\d+)\]\)", out)
    nlist, wlist = int(g.group(1)), int(g.group(2))
    if not re.search(r"^ *%d listed projected solutions: every lift refuted \(LRAT verified\)$" % nlist, out, re.M):
        fail("lift line not found")
    g = re.search(r"witness: PASS weight (\d+), flips observables \[([0-9, ]+)\]", out)
    wweight, wobs = int(g.group(1)), g.group(2)
    if not re.search(r"^PASS: d_circ = %d$" % wweight, out, re.M):
        fail("verdict line not found")

    flat = C.flatten(C.parse(text))
    coords = {}
    for name, a, t in flat:
        if name == "QUBIT_COORDS":
            coords[int(t[0])] = (int(a[0]), int(a[1]))
    meas = [i for i, (n, a, t) in enumerate(flat) if n in C.MEAS_Z or n in C.MEAS_X]
    final = meas[-1]
    data = set(int(q) for q in flat[final][2])
    checks = set(coords) - data
    zchk = set(q for q in checks if coords[q][0] % 2 == parity)
    xchk = checks - zchk
    wit = json.load(open(os.path.join(REL, man["witness"])))["faults"]
    pairs, flips = [], []
    for f in wit:
        if f[0] == "P2":
            idx, u, v, pu, pv = f[1:]
            rnd = sum(1 for i in meas[:-1] if i < idx) + 1
            start = max([i for i in meas if i < idx] + [-1])
            layers, seen = 0, False
            for i in range(start + 1, idx + 1):
                n = flat[i][0]
                if n == "CZ" and not seen:
                    layers += 1
                    seen = True
                elif n == "TICK":
                    seen = False
            pairs.append((idx, u, v, "IXYZ"[pu], "IXYZ"[pv], rnd, layers))
        elif f[0] == "MFLIP":
            if f[1] != final:
                fail("a measurement flip is not on the final data measurement")
            flips.append(f[2])
        else:
            fail("unexpected fault type " + f[0])
    lx, ly = man["lower_bound_proj"]["LX"], man["lower_bound_proj"]["LY"]
    cz_layers_per_round = 0
    seen = False
    for i in range(meas[-3] + 1, meas[-2] + 1):
        n = flat[i][0]
        if n == "CZ" and not seen:
            cz_layers_per_round += 1
            seen = True
        elif n == "TICK":
            seen = False
    return dict(sha=sha, nd=nd, no=no, nmech=len(masks), nkeep=nkeep, nrelaxed=len(relaxed),
                nspat=nspat, nproj=nproj, nzero=nzero, nsteps=len(steps), nlist=nlist, wlist=wlist,
                wweight=wweight, wobs=wobs, coords=coords, data=data, zchk=zchk, xchk=xchk,
                pairs=pairs, flips=flips, lx=lx, ly=ly, rounds=len(meas) - 1,
                czl=cz_layers_per_round, nq=len(coords))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(F):
    W, H = 504.0, 262.0
    o = []
    o.append('<svg xmlns="http://www.w3.org/2000/svg" width="7in" height="%.3fin" viewBox="0 0 %g %g">'
             % (H / 72.0, W, H))
    o.append('<rect x="0" y="0" width="%g" height="%g" fill="#ffffff"/>' % (W, H))

    def text(x, y, s, size=8, anchor="start", fill="#000000", style="normal", weight="normal"):
        body = esc(s).replace("d_circ", '<tspan font-style="italic">d</tspan>'
                                        '<tspan baseline-shift="sub" font-size="%g">circ</tspan>' % (0.72 * size))
        o.append('<text x="%.2f" y="%.2f" font-family="%s" font-size="%g" text-anchor="%s" fill="%s" '
                 'font-style="%s" font-weight="%s">%s</text>'
                 % (x, y, esc(FONT), size, anchor, fill, style, weight, body))

    # panel (a): the chain of reductions
    text(4, 11, "(a)", 9, weight="bold")
    boxes = [
        ("Circuit file bb108_Z.stim (Tesseract test data)",
         "SHA-256 %s…%s" % (F["sha"][:8], F["sha"][-6:])),
        ("Detector error model, derived without Stim",
         "{:,} detectors, {} observables, {:,} mechanisms".format(F["nd"], F["no"], F["nmech"])),
        ("L1: keep the {} Z-type detectors".format(F["nkeep"]),
         "{:,} distinct relaxed columns".format(F["nrelaxed"])),
        ("L2: sum over time",
         "{} columns on {} spatial checks; {} map to zero".format(F["nproj"], F["nspat"], F["nzero"])),
        ("L3 to L5: translation ladder, {} steps, each LRAT-refuted".format(F["nsteps"]),
         "after blocking {} listed projected sets of weight {}".format(F["nlist"], F["wlist"])),
        ("Lifts of the {} listed sets: {} LRAT refutations".format(F["nlist"], F["nlist"]),
         "no set of at most {} mechanisms is logical: d_circ ≥ {}".format(F["wweight"] - 1, F["wweight"])),
        ("Witness: {} mechanisms, no detector flipped".format(F["wweight"]),
         "observables {} flipped: d_circ ≤ {}".format(F["wobs"].replace(" ", "").replace(",", ", "),
                                                           F["wweight"])),
    ]
    bx, bw, bh, gap, y0 = 6.0, 226.0, 25.0, 7.6, 20.0
    for k, (l1, l2) in enumerate(boxes):
        y = y0 + k * (bh + gap)
        last = k == len(boxes) - 1
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="%s" stroke-width="%s"/>'
                 % (bx, y, bw, bh, ACCENT if last else "#000000", "0.9" if last else "0.6"))
        text(bx + 5, y + 10.2, l1, 7.6)
        text(bx + 5, y + 20.2, l2, 7.1, fill="#333333")
        if k < len(boxes) - 2:
            ax, ay1, ay2 = bx + bw / 2, y + bh, y + bh + gap
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#000000" stroke-width="0.6"/>'
                     % (ax, ay1 + 0.5, ax, ay2 - 2.4))
            o.append('<path d="M %.2f %.2f L %.2f %.2f L %.2f %.2f Z" fill="#000000"/>'
                     % (ax - 2.0, ay2 - 3.2, ax + 2.0, ay2 - 3.2, ax, ay2 - 0.4))
    yres = y0 + len(boxes) * (bh + gap) + 3
    text(bx + bw / 2, yres, "Together: d_circ = %d" % F["wweight"], 8.2, anchor="middle", weight="bold")

    # panel (b): the witness on the qubit layout (torus LX x LY, y axis up)
    text(250, 11, "(b)", 9, weight="bold")
    u = 13.0
    gx0, gy0 = 262.0, 30.0
    lx, ly = F["lx"], F["ly"]

    def P(x, y):
        return gx0 + x * u, gy0 + (ly - 1 - y) * u

    o.append('<defs><clipPath id="torus"><rect x="%.2f" y="%.2f" width="%.2f" height="%.2f"/></clipPath></defs>'
             % (gx0 - u / 2, gy0 - u / 2, lx * u, ly * u))
    o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="%s" stroke-width="0.5" '
             'stroke-dasharray="2,2"/>' % (gx0 - u / 2, gy0 - u / 2, lx * u, ly * u, GREY))
    for x in range(0, lx, 2):
        X, _ = P(x, 0)
        text(X, gy0 + ly * u + 2.5, str(x), 6.2, anchor="middle", fill=GREY)
    for y in range(0, ly, 2):
        _, Y = P(0, y)
        text(gx0 - u / 2 - 3, Y + 2.2, str(y), 6.2, anchor="end", fill=GREY)
    text(gx0 + (lx - 1) * u / 2, gy0 + ly * u + 11, "x", 7, anchor="middle", fill=GREY, style="italic")
    text(gx0 - u / 2 - 12, gy0 + (ly - 1) * u / 2 + 2, "y", 7, anchor="middle", fill=GREY, style="italic")
    for q, (x, y) in sorted(F["coords"].items()):
        X, Y = P(x, y)
        if q in F["data"]:
            o.append('<circle cx="%.2f" cy="%.2f" r="2.1" fill="none" stroke="%s" stroke-width="0.6"/>' % (X, Y, GREY))
        elif q in F["zchk"]:
            o.append('<rect x="%.2f" y="%.2f" width="3.6" height="3.6" fill="%s"/>' % (X - 1.8, Y - 1.8, LIGHT))
        else:
            o.append('<rect x="%.2f" y="%.2f" width="3.6" height="3.6" fill="none" stroke="%s" stroke-width="0.6"/>'
                     % (X - 1.8, Y - 1.8, GREY))
    o.append('<g clip-path="url(#torus)">')
    for (_, a, b, pa, pb, _, _) in F["pairs"]:
        (xa, ya), (xb, yb) = F["coords"][a], F["coords"][b]
        dx = (xb - xa + lx // 2) % lx - lx // 2
        dy = (yb - ya + ly // 2) % ly - ly // 2
        for (sx, sy) in ((xa, ya), (xb - dx, yb - dy)):
            X1, Y1 = P(sx, sy)
            X2, Y2 = P(sx + dx, sy + dy)
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.1"/>'
                     % (X1, Y1, X2, Y2, ACCENT))
    o.append('</g>')
    for (_, a, b, pa, pb, _, _) in F["pairs"]:
        for q, p in ((a, pa), (b, pb)):
            X, Y = P(*F["coords"][q])
            o.append('<circle cx="%.2f" cy="%.2f" r="2.6" fill="%s"/>' % (X, Y, ACCENT))
            text(X + 3.4, Y - 2.6, p, 6.6, fill=ACCENT, style="italic")
    for q in F["flips"]:
        X, Y = P(*F["coords"][q])
        o.append('<circle cx="%.2f" cy="%.2f" r="4.4" fill="none" stroke="%s" stroke-width="1.1"/>' % (X, Y, ACCENT))

    ly0 = gy0 + ly * u + 22
    lxp = 262.0
    o.append('<circle cx="%.2f" cy="%.2f" r="2.1" fill="none" stroke="%s" stroke-width="0.6"/>' % (lxp, ly0, GREY))
    text(lxp + 6, ly0 + 2.4, "data qubit", 7)
    o.append('<rect x="%.2f" y="%.2f" width="3.6" height="3.6" fill="%s"/>' % (lxp + 62 - 1.8, ly0 - 1.8, LIGHT))
    text(lxp + 68, ly0 + 2.4, "Z-check qubit", 7)
    o.append('<rect x="%.2f" y="%.2f" width="3.6" height="3.6" fill="none" stroke="%s" stroke-width="0.6"/>'
             % (lxp + 138 - 1.8, ly0 - 1.8, GREY))
    text(lxp + 144, ly0 + 2.4, "X-check qubit", 7)
    l2 = ly0 + 11
    o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.1"/>'
             % (lxp - 4, l2, lxp + 4, l2, ACCENT))
    text(lxp + 8, l2 + 2.4, "two-qubit fault after CZ layer %d of %d in cycle %d of %d"
         % (F["pairs"][0][6], F["czl"], F["pairs"][0][5], F["rounds"]), 6.8, fill=ACCENT)
    l3 = l2 + 11
    o.append('<circle cx="%.2f" cy="%.2f" r="4.0" fill="none" stroke="%s" stroke-width="1.1"/>' % (lxp, l3, ACCENT))
    text(lxp + 8, l3 + 2.4, "flip of the final measurement of a data qubit", 6.8, fill=ACCENT)
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    if not sys.flags.isolated:
        fail("run with python3 -I")
    F = facts()
    print("circuit sha256", F["sha"])
    print("qubits %d: data %d, Z-check %d, X-check %d; torus %d x %d" %
          (F["nq"], len(F["data"]), len(F["zchk"]), len(F["xchk"]), F["lx"], F["ly"]))
    print("DEM: detectors %d, observables %d, mechanisms %d" % (F["nd"], F["no"], F["nmech"]))
    print("L1: kept detectors %d, distinct nonzero relaxed columns %d" % (F["nkeep"], F["nrelaxed"]))
    print("L2 (checker output): %d spatial checks, %d projected columns, %d map to zero" %
          (F["nspat"], F["nproj"], F["nzero"]))
    print("ladder steps %d; listed sets %d of size %d" % (F["nsteps"], F["nlist"], F["wlist"]))
    print("syndrome cycles %d; CZ layers per cycle %d" % (F["rounds"], F["czl"]))
    for (idx, a, b, pa, pb, rnd, lay) in F["pairs"]:
        print("two-qubit fault: instruction %d, %s on qubit %d %s (%s), %s on qubit %d %s (%s), cycle %d, CZ layer %d"
              % (idx, pa, a, F["coords"][a], "X-check" if a in F["xchk"] else ("Z-check" if a in F["zchk"] else "data"),
                 pb, b, F["coords"][b], "data" if b in F["data"] else "check", rnd, lay))
    for q in F["flips"]:
        print("final measurement flip: qubit %d %s (%s)" % (q, F["coords"][q], "data" if q in F["data"] else "check"))
    path = os.path.join(HERE, "figure-1.svg")
    open(path, "w", encoding="utf-8").write(svg(F))
    print("wrote", path)


if __name__ == "__main__":
    main()
