#!/usr/bin/env python3
"""Figure 1 of the note: where the two decoders differ, and how the difference in P_L is shared.

usage: python3 -I figure/make_figure_1.py      (standard library; run from any directory)

Reads the two Part K certificates and the two claim files of the record, recomputes the joint law P(s, o) exactly
(the same convolution as check_ml_d3.py, written again here), checks the syndromes decided differently and both
values of P_L against the claim files, prints the facts behind the caption, and writes figure/figure-1.svg.
Nothing in the figure is typed in by hand: every cell, mark and curve comes from these files.
"""
import sys

if not sys.flags.isolated:
    sys.exit("run as: python3 -I figure/make_figure_1.py")

import json
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.dirname(HERE)
ACCENT = "#a8322a"
GREY = "#808080"
FONT = "Charter, 'Bitstream Charter', 'XCharter', serif"
TOP = 10


def fail(msg):
    print("FAIL: " + msg)
    sys.exit(1)


def load(tag):
    c = json.load(open(os.path.join(REL, "partK", f"certificate_d3_r1_p1over{tag}_exact.json"), encoding="utf-8"))
    claim = json.load(open(os.path.join(REL, "claims", f"ml_d3_p1over{tag}.json"), encoding="utf-8"))
    law = [Fraction(0)] * 512
    law[0] = Fraction(1)
    for x in c["mechanisms"]:
        d, o, p = x["det"], x["obs"], Fraction(x["p_num"], x["p_den"])
        new = [Fraction(0)] * 512
        for i, v in enumerate(law):
            if v:
                s, b = divmod(i, 2)
                new[i] += v * (1 - p)
                new[(s ^ d) * 2 + (b ^ o)] += v * p
        law = new
    look = [int(ch) for ch in claim["lookup_decision"]]
    ml = [0 if law[2 * s] > law[2 * s + 1] else 1 for s in range(256)]
    diff = [s for s in range(256) if ml[s] != look[s]]
    if diff != claim["syndromes_decided_differently"]:
        fail(f"p = 1/{tag}: the syndromes decided differently differ from the claim file")
    pl_look = sum(law[2 * s + 1 - look[s]] for s in range(256))
    pl_ml = sum(law[2 * s + 1 - ml[s]] for s in range(256))
    for key, val in (("P_L_lookup_exact", pl_look), ("P_L_ml_exact", pl_ml)):
        if Fraction(int(claim[key]["num"]), int(claim[key]["den"])) != val:
            fail(f"p = 1/{tag}: {key} differs from the claim file")
    gap = {s: abs(law[2 * s + 1] - law[2 * s]) for s in diff}
    if sum(gap.values()) != pl_look - pl_ml:
        fail(f"p = 1/{tag}: the shares do not add up to the difference of the two P_L")
    order = sorted(diff, key=lambda s: (-gap[s], s))
    total = pl_look - pl_ml
    cum, acc = [], Fraction(0)
    for s in order:
        acc += gap[s]
        cum.append(acc / total)
    ps = [law[2 * s] + law[2 * s + 1] for s in range(256)]
    return {"diff": diff, "order": order, "cum": cum, "ps": ps}


def main():
    a, b = load("1000"), load("100")
    top_a, top_b = set(a["order"][:TOP]), set(b["order"][:TOP])
    if top_a != top_b:
        fail("the ten largest shares are not at the same syndromes at the two values of p")
    lg = [math.log10(float(x)) for x in a["ps"]]
    lo, hi = min(lg), max(lg)
    in54 = [math.log10(float(a["ps"][s])) for s in a["diff"]]
    print(f"p = 1/1000: P(s) runs from 10^{lo:.2f} to 10^{hi:.2f}; over the 54 syndromes from 10^{min(in54):.2f} "
          f"to 10^{max(in54):.2f}")
    print(f"the {TOP} largest shares, p = 1/1000, in order: {a['order'][:TOP]}")
    print(f"the {TOP} largest shares, p = 1/100, in order:  {b['order'][:TOP]} (the same set)")
    for k in (1, 5, TOP, 54):
        print(f"cumulative share of the difference after {k:2d} syndromes: p = 1/1000 {float(a['cum'][k - 1]):.4f}, "
              f"p = 1/100 {float(b['cum'][k - 1]):.4f}")
    w_a = sorted(bin(s).count("1") for s in a["order"][:TOP])
    print(f"numbers of detectors in the {TOP} syndromes: {w_a}")

    W, H = 470.0, 236.0
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%gpt" height="%gpt" viewBox="0 0 %g %g">' % (W, H, W, H),
         '<rect x="0" y="0" width="%g" height="%g" fill="#ffffff"/>' % (W, H)]

    def text(x, y, s, size=7.5, anchor="start", fill="#000000", rotate=None, style="normal"):
        tr = ' transform="rotate(%g %.2f %.2f)"' % (rotate, x, y) if rotate is not None else ""
        o.append('<text x="%.2f" y="%.2f" font-family="%s" font-size="%g" text-anchor="%s" fill="%s" font-style="%s"%s>'
                 '%s</text>' % (x, y, FONT, size, anchor, fill, style, tr, s))

    # panel (a): the 16 x 16 syndrome grid, cell (r, c) = syndrome r + 16 c
    cs, gx, gy = 10.5, 36.0, 34.0
    text(4, 14, "(a)", 8.5, style="normal")
    for c in range(16):
        for r in range(16):
            s = r + 16 * c
            t = (lg[s] - lo) / (hi - lo)
            g = int(round(236 - t * (236 - 84)))
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#%02x%02x%02x"/>'
                     % (gx + c * cs, gy + r * cs, cs, cs, g, g, g))
    for s in a["diff"]:
        r, c = s % 16, s // 16
        filled = s in top_a
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" stroke="%s" stroke-width="1.1"/>'
                 % (gx + c * cs + 1.6, gy + r * cs + 1.6, cs - 3.2, cs - 3.2, ACCENT if filled else "none", ACCENT))
    o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="#000000" stroke-width="0.5"/>'
             % (gx, gy, 16 * cs, 16 * cs))
    for k in (0, 4, 8, 12, 15):
        text(gx - 3, gy + k * cs + cs * 0.72, str(k), 6.5, "end")
        text(gx + k * cs + cs / 2, gy - 3.5, str(k), 6.5, "middle")
    text(gx + 8 * cs, gy - 13, "column c: detectors 4 to 7", 7.2, "middle")
    text(gx - 17, gy + 8 * cs, "row r: detectors 0 to 3", 7.2, "middle", rotate=-90)
    # grey scale key
    kx, ky, kh = gx + 16 * cs + 10, gy, 16 * cs
    steps = 40
    for i in range(steps):
        t = 1 - i / steps
        g = int(round(236 - t * (236 - 84)))
        o.append('<rect x="%.2f" y="%.2f" width="6" height="%.3f" fill="#%02x%02x%02x"/>'
                 % (kx, ky + i * kh / steps, kh / steps + 0.05, g, g, g))
    o.append('<rect x="%.2f" y="%.2f" width="6" height="%.2f" fill="none" stroke="#000000" stroke-width="0.4"/>'
             % (kx, ky, kh))
    for e in range(0, int(math.floor(lo)) - 1, -4):
        if lo <= e <= hi + 0.05:
            y = ky + max(0.0, (hi - e) / (hi - lo)) * kh
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#000000" stroke-width="0.4"/>'
                     % (kx + 6, y, kx + 8.5, y))
            text(kx + 10, y + 2.3, "1" if e == 0 else
                 "10<tspan baseline-shift=\"super\" font-size=\"5\">−%d</tspan>" % -e, 6.5)
    text(kx + 3, ky + kh + 11, "P(s)", 7.2, "middle", style="italic")

    # panel (b): cumulative share of the difference
    px, py, pw, ph = 296.0, 30.0, 160.0, 160.0
    text(262, 14, "(b)", 8.5)
    o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="#000000" stroke-width="0.5"/>'
             % (px, py, pw, ph))

    def X(k):
        return px + k / 54.0 * pw

    def Y(v):
        return py + ph - v * ph

    for v in (0, 0.25, 0.5, 0.75, 1.0):
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#000000" stroke-width="0.4"/>'
                 % (px - 2.5, Y(v), px, Y(v)))
        text(px - 4, Y(v) + 2.3, "%d%%" % round(v * 100), 6.5, "end")
    for k in (0, 10, 20, 30, 40, 54):
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#000000" stroke-width="0.4"/>'
                 % (X(k), py + ph, X(k), py + ph + 2.5))
        text(X(k), py + ph + 9.5, str(k), 6.5, "middle")
    for data, colour in ((b, GREY), (a, ACCENT)):
        pts = ["M %.2f %.2f" % (X(0), Y(0))]
        prev = 0.0
        for k, v in enumerate(data["cum"], 1):
            pts.append("L %.2f %.2f L %.2f %.2f" % (X(k - 1), Y(prev), X(k), Y(float(v))))
            prev = float(v)
        o.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.1"/>' % (" ".join(pts), colour))
    text(px + pw / 2, py + ph + 21, "syndromes, in decreasing order of their share", 7.2, "middle")
    pl = '<tspan font-style="italic">P</tspan><tspan baseline-shift="sub" font-size="5.2">L</tspan>'
    text(px - 27, py + ph / 2, "share of %s(lookup) − %s(ML)" % (pl, pl), 7.2, "middle", rotate=-90)
    lx, ly = px + 70, py + ph - 40
    o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.1"/>' % (lx, ly, lx + 14, ly, ACCENT))
    text(lx + 18, ly + 2.4, "p = 1/1000", 7.2, style="italic")
    o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="1.1"/>' % (lx, ly + 11, lx + 14, ly + 11, GREY))
    text(lx + 18, ly + 13.4, "p = 1/100", 7.2, style="italic")
    o.append("</svg>")
    path = os.path.join(HERE, "figure-1.svg")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(o) + "\n")
    print("wrote", os.path.relpath(path, REL))


if __name__ == "__main__":
    main()
