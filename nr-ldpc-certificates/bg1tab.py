#!/usr/bin/env python3
"""Table readers for 3GPP TS 38.212 Table 5.3.2-2 (LDPC base graph 1), standard library only.

Three independent sources can be read and compared entry by entry:
  etsi    the text of the ETSI PDF of TS 138 212 made with "pdftotext -layout" (primary source)
  sionna  the CSV transcription 5G_bg1.csv
  srsran  the C transcription base_graph.c (array BG1_matrices)
Each reader returns a dict {(row i, column j): [V for set index 0..7]} with i in 0..45, j in 0..67.

It also writes the small table the verifiers in this folder read: rows 0..5 and columns 0..27 of
set index 1 (lifting sizes 3, 6, 12, 24, 48, 96, 192, 384), as text:
    6 28
    <28 integers, -1 = no entry>      (6 lines)
The SHA-256 of that text is printed so that a reader who builds it from another copy of the
standard can confirm that it is the same table.

Usage:
  python3 bg1tab.py compare <etsi_layout.txt> <sionna.csv> <srsran_base_graph.c>
  python3 bg1tab.py write   <kind> <source file> <out.txt>      kind = etsi | sionna | srsran
"""
import hashlib
import re
import sys

NROWS, NCOLS, NSETS = 46, 68, 8


def read_sionna(path):
    tab = {}
    row = None
    with open(path, encoding="ascii") as f:
        lines = f.read().splitlines()
    if not lines[0].startswith("Row index;Column index;Set index"):
        raise ValueError("unexpected first header line in %s" % path)
    if lines[1].split(";")[2:10] != [str(k) for k in range(8)]:
        raise ValueError("unexpected second header line in %s" % path)
    for ln in lines[2:]:
        if not ln.strip():
            continue
        f = ln.split(";")
        if len(f) != 10:
            raise ValueError("bad line: %r" % ln)
        if f[0].strip():
            row = int(f[0])
        col = int(f[1])
        if (row, col) in tab:
            raise ValueError("duplicate entry %r" % ((row, col),))
        tab[(row, col)] = [int(v) for v in f[2:10]]
    return tab


def read_srsran(path):
    src = open(path, encoding="ascii", errors="replace").read()
    a = src.index("BG1_matrices[NOF_LIFTSIZE][BG1M][BG1Nfull] = {")
    b = src.index("BG2_matrices[NOF_LIFTSIZE][BG2M][BG2Nfull] = {")
    body = src[a:b]
    body = body[body.index("{"):]
    body = re.sub(r"//[^\n]*", " ", body)
    body = re.sub(r"/\*.*?\*/", " ", body, flags=re.S)
    # innermost brace groups are the base-graph rows: 8 sets x 46 rows, 68 entries each
    rows = re.findall(r"\{([^{}]*)\}", body)
    if len(rows) != NSETS * NROWS:
        raise ValueError("expected %d rows, found %d" % (NSETS * NROWS, len(rows)))
    tab = {}
    for s in range(NSETS):
        for i in range(NROWS):
            toks = re.findall(r"NO_CNCT|\d+", rows[s * NROWS + i])
            if len(toks) != NCOLS:
                raise ValueError("set %d row %d has %d entries" % (s, i, len(toks)))
            for j, t in enumerate(toks):
                if t == "NO_CNCT":
                    if s > 0 and (i, j) in tab:
                        raise ValueError("entry pattern differs between sets at %r" % ((i, j),))
                    continue
                if s == 0:
                    tab[(i, j)] = [int(t)] + [None] * 7
                else:
                    if (i, j) not in tab:
                        raise ValueError("entry pattern differs between sets at %r" % ((i, j),))
                    tab[(i, j)][s] = int(t)
    for k, v in tab.items():
        if None in v:
            raise ValueError("incomplete entry %r" % (k,))
    return tab


def read_etsi(path):
    """Table 5.3.2-2 from 'pdftotext -layout' text of ETSI TS 138 212.

    The table is printed in two halves side by side, over several pages. Every data line carries one
    entry of the left half and one of the right half: column index j followed by the eight values.
    A row label (i) is printed beside each row, either at the start of a half on a data line or
    alone on a line of its own. Reading order: the left halves of all pages from top to bottom,
    then the right halves of all pages (in V19.4.0 row 15 starts at the foot of the left half and
    continues at the head of the right half, and is labelled in both places). Inside a row j
    increases, so a new row starts where j does not increase. The printed labels are then checked
    against the rows found this way.
    """
    text = open(path, encoding="utf-8", errors="replace").read()
    lines = text.split("\n")
    start = end = None
    for n, ln in enumerate(lines):
        if start is None and re.search(r"Table 5\.3\.2-2:\s*LDPC base graph 1", ln):
            start = n
        elif start is not None and re.search(r"Table 5\.3\.2-3:\s*LDPC base graph 2", ln):
            end = n
            break
    if start is None or end is None:
        raise ValueError("table captions not found")
    pages = [{"L": [], "R": []}]
    for n in range(start + 1, end):
        ln = lines[n]
        if "\f" in ln:
            pages.append({"L": [], "R": []})
            ln = ln.replace("\f", " ")
        toks = [(m.group(0), m.start()) for m in re.finditer(r"\S+", ln)]
        if not toks or not all(t.isdigit() for t, _ in toks):
            continue                       # captions, headers, page furniture
        vals = [int(t) for t, _ in toks]
        k = len(vals)
        left_label = toks[0][1] < 8        # a left row label is printed at the far left
        pg = pages[-1]
        if k == 18:
            pg["L"].append((n, None, vals[0], vals[1:9]))
            pg["R"].append((n, None, vals[9], vals[10:18]))
        elif k == 19 and left_label:
            pg["L"].append((n, vals[0], vals[1], vals[2:10]))
            pg["R"].append((n, None, vals[10], vals[11:19]))
        elif k == 19:
            pg["L"].append((n, None, vals[0], vals[1:9]))
            pg["R"].append((n, vals[9], vals[10], vals[11:19]))
        elif k == 20:
            pg["L"].append((n, vals[0], vals[1], vals[2:10]))
            pg["R"].append((n, vals[10], vals[11], vals[12:20]))
        elif k == 2:
            pg["L"].append((n, vals[0], None, None))
            pg["R"].append((n, vals[1], None, None))
        elif k == 1:
            pg["L" if left_label else "R"].append((n, vals[0], None, None))
        else:
            raise ValueError("line %d has %d numbers: %r" % (n + 1, k, ln))
    tab = {}
    row, prev_j = 0, -1
    labels_seen = []
    row_lines = {}
    label_at = []
    for side in ("L", "R"):
        for pno, pg in enumerate(pages):
            for (n, label, j, v) in pg[side]:
                if label is not None:
                    labels_seen.append(label)
                    label_at.append((label, pno, side, n))
                if j is None:
                    continue
                if j <= prev_j:
                    row += 1
                prev_j = j
                if (row, j) in tab:
                    raise ValueError("duplicate entry %r" % ((row, j),))
                tab[(row, j)] = v
                row_lines.setdefault(row, []).append((pno, side, n))
    if row != NROWS - 1:
        raise ValueError("found %d rows" % (row + 1))
    # labels: every row 0..45 is labelled, in order; a label may repeat only where a row is split
    if sorted(set(labels_seen)) != list(range(NROWS)) or labels_seen != sorted(labels_seen):
        raise ValueError("printed row labels are not 0..45 in reading order: %r" % (labels_seen,))
    for (lab, pno, side, n) in label_at:
        same = [m for (p, s, m) in row_lines[lab] if p == pno and s == side]
        if not same or not (min(same) - 1 <= n <= max(same) + 1):
            raise ValueError("printed label %d is not beside the row found by grouping" % lab)
    return tab


READERS = {"etsi": read_etsi, "sionna": read_sionna, "srsran": read_srsran}


def check_shape(tab):
    if not all(0 <= i < NROWS and 0 <= j < NCOLS and len(v) == NSETS for (i, j), v in tab.items()):
        raise ValueError("entry out of range")
    return len(tab)


def sub_table(tab, nrows=6, ncols=28, set_index=1):
    return [[tab[(i, j)][set_index] if (i, j) in tab else -1 for j in range(ncols)] for i in range(nrows)]


def sub_text(sub):
    return "%d %d\n" % (len(sub), len(sub[0])) + "".join(" ".join(str(v) for v in row) + "\n" for row in sub)


def load_sub(path):
    """Read the small table file written by this module; returns (table, sha256 of the file text)."""
    raw = open(path, "rb").read()
    lines = raw.decode("ascii").split("\n")
    nr, nc = (int(x) for x in lines[0].split())
    sub = [[int(x) for x in lines[1 + i].split()] for i in range(nr)]
    if any(len(r) != nc for r in sub):
        raise ValueError("bad table file")
    if sub_text(sub).encode("ascii") != raw:
        raise ValueError("table file is not in canonical form")
    return sub, hashlib.sha256(raw).hexdigest()


def main(argv):
    if len(argv) >= 2 and argv[1] == "compare" and len(argv) == 5:
        tabs = {}
        for kind, path in zip(("etsi", "sionna", "srsran"), argv[2:5]):
            tabs[kind] = READERS[kind](path)
            raw = open(path, "rb").read()
            print("%-7s %d entries  (file sha256 %s, %d bytes)" % (
                kind, check_shape(tabs[kind]), hashlib.sha256(raw).hexdigest(), len(raw)))
        ref = tabs["etsi"]
        ok = True
        for kind in ("sionna", "srsran"):
            t = tabs[kind]
            keys_equal = set(t) == set(ref)
            diff = sum(1 for k in ref if k in t for s in range(NSETS) if t[k][s] != ref[k][s])
            print("%-7s against etsi: same set of (row, column) entries: %s ; differing values over all 8 sets: %d" % (
                kind, keys_equal, diff))
            ok = ok and keys_equal and diff == 0
        texts = {kind: sub_text(sub_table(t)) for kind, t in tabs.items()}
        for kind, tx in texts.items():
            print("%-7s rows 0-5, columns 0-27, set index 1: sha256 %s" % (kind, hashlib.sha256(tx.encode("ascii")).hexdigest()))
        ok = ok and len(set(texts.values())) == 1
        print("RESULT:", "the three sources give the same table" if ok else "SOURCES DIFFER")
        return 0 if ok else 1
    if len(argv) == 5 and argv[1] == "write" and argv[2] in READERS:
        tab = READERS[argv[2]](argv[3])
        check_shape(tab)
        tx = sub_text(sub_table(tab))
        with open(argv[4], "wb") as f:
            f.write(tx.encode("ascii"))
        print("wrote %s ; sha256 %s" % (argv[4], hashlib.sha256(tx.encode("ascii")).hexdigest()))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
