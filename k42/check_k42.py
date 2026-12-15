#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""check_k42.py: the whole check of the release "R_5(K_{2,3}) >= 43".

Claim checked: the file K42_5col.txt is a colouring of the 861 edges of the complete
graph K_42 with 5 colours in which no copy of the complete bipartite graph K_{2,3}
has its six edges of one colour. Such a colouring shows R_5(K_{2,3}) >= 43.

Run it with the isolated-mode flag, from any working directory:

    python3 -I check_k42.py            (Windows:  py -I check_k42.py)

It takes no argument, uses the Python standard library only, reads the files of
its own folder, writes nothing and opens no network connection. It prints PASS
and exits with status 0 only if every step holds. Otherwise it prints FAIL and
exits with status 1, or prints REFUSED and exits with status 2.

Steps:
  0  refuse to run without -I, or under -O
  1  SHA256SUMS lists exactly the files of this folder, and every hash matches
  2  K42_5col.txt has the SHA-256 pinned below and passes a strict parse
  3  the matrix is symmetric, uses colours 0 to 4, and has the pinned edge counts
  4  method A: in each colour, any two vertices have at most two common neighbours
  5  method B: each of the C(42,2) * C(40,3) = 8506680 copies of K_{2,3} in K_42 is
     examined, and none has its six edges of one colour
  6  the matrix equals the colouring T(g^-1 h) of the table pinned below, on the
     group of the 42 maps x -> u*x + a modulo 7; T(g^-1) = T(g); for each colour
     class S and each of the 41 maps d other than the identity, S and dS share at
     most two maps
  7  controls: the two methods, the parser, the symmetry test, the group and
     table tests and the reader of the file list reject inputs they must reject
  8  side facts used in the note: the largest number of common neighbours in the
     colourings by power-residue classes modulo 19, 31 and 41, and the
     arithmetic of the upper bound 56

The elapsed time goes to the standard error stream, so that the standard output
is the same on every run.
"""
import sys


def _refuse(message):
    sys.stdout.write("REFUSED: " + message + "\n")
    sys.exit(2)


# Step 0 comes before any other import: without -I a file in this folder or in
# the working directory could replace a standard module.
if not sys.flags.isolated:
    _refuse("run this program in isolated mode:  python3 -I check_k42.py")
if sys.flags.optimize:
    _refuse("do not run this program under -O")

import hashlib
import itertools
import os
import time

# ---------------------------------------------------------------------------
# Pinned values. They are the published values of the release; the program
# prints them and fails if the files disagree with them.
# ---------------------------------------------------------------------------
N = 42
K = 5
P = 7
CERT_NAME = "K42_5col.txt"
SUMS_NAME = "SHA256SUMS"
CERT_SHA256 = "2583053ff095ce888428b2642fa81aad8de7b53470b8b0b529f9784df5ef4426"
# The table T of the note. Row u - 1 (u = 1..6), column a (a = 0..6): the colour of
# the map x -> u*x + a modulo 7. None stands for the identity map, which has no colour.
TABLE = (
    (None, 2, 3, 1, 1, 3, 2),
    (0, 3, 2, 2, 3, 4, 1),
    (1, 4, 0, 1, 4, 2, 0),
    (0, 4, 2, 3, 1, 3, 2),
    (1, 4, 4, 2, 0, 0, 1),
    (0, 3, 3, 3, 4, 4, 0),
)
PIN_EDGES = (168, 168, 168, 189, 168)
PIN_CLASS_SIZES = (8, 8, 8, 9, 8)
# Step 4. Among the 5 * 861 = 4305 pairs of vertices taken with a colour: how many have 0, 1, 2 common neighbours.
PIN_PAIR_COUNTS = (693, 1008, 2604)
PIN_COPIES = 8506680
# Step 6. Among the 5 * 41 = 205 pairs (class S, map d): how many have 0, 1, 2 maps in both S and dS.
PIN_SHIFT_COUNTS = (33, 48, 124)
PIN_RECOLOURINGS = 3444
PIN_RECOLOURINGS_REJECTED = 3423
PIN_RECOLOURINGS_ACCEPTED = 21
# The accepted recolourings: an edge {g, g d} with d the map x -> 6*x + 2, from colour 3 to colour 2.
PIN_ACCEPTED_KIND = ((6, 2), 3, 2)
# Step 8. (modulus p, number of classes k, largest number of common neighbours in one colour).
PIN_RESIDUE_COLOURINGS = ((19, 3, 2), (31, 5, 2), (41, 5, 3))


class Fail(Exception):
    """A step does not hold."""


def need(condition, message):
    if not condition:
        raise Fail(message)


# ---------------------------------------------------------------------------
# Step 1: the file list
# ---------------------------------------------------------------------------
def parse_sums(text):
    """Parse SHA256SUMS: one line per file, 64 lower-case hex digits, two spaces,
    a plain file name. Returns a list of (name, digest) in file order."""
    need(text.endswith("\n"), SUMS_NAME + " does not end with a newline")
    entries = []
    seen = set()
    for line in text[:-1].split("\n"):
        need(len(line) > 66 and line[64:66] == "  ", "bad line in " + SUMS_NAME + ": " + repr(line))
        digest, name = line[:64], line[66:]
        need(all(ch in "0123456789abcdef" for ch in digest), "bad digest in " + SUMS_NAME + ": " + repr(line))
        need(name == name.strip() and "/" not in name and "\\" not in name and not name.startswith("."),
             "bad file name in " + SUMS_NAME + ": " + repr(name))
        need(name != SUMS_NAME, SUMS_NAME + " must not list itself")
        need(name not in seen, "file listed twice in " + SUMS_NAME + ": " + repr(name))
        seen.add(name)
        entries.append((name, digest))
    need(entries, SUMS_NAME + " lists no file")
    return entries


def listing_problems(listed, present):
    """Compare the names listed in SHA256SUMS with the names present in the folder.
    Names that begin with a dot are left out of 'present' by the caller."""
    problems = []
    for name in sorted(set(present) - set(listed) - {SUMS_NAME}):
        problems.append("in the folder but not listed: " + name)
    for name in sorted(set(listed) - set(present)):
        problems.append("listed but not in the folder: " + name)
    if SUMS_NAME not in present:
        problems.append(SUMS_NAME + " is not in the folder")
    return problems


def check_folder(here):
    names = sorted(n for n in os.listdir(here) if not n.startswith("."))
    for name in names:
        path = os.path.join(here, name)
        need(os.path.isfile(path) and not os.path.islink(path),
             "not a plain file in the folder of the release: " + name)
    need(SUMS_NAME in names, SUMS_NAME + " is not in the folder")
    with open(os.path.join(here, SUMS_NAME), "rb") as handle:
        sums_raw = handle.read()
    need(all(byte < 0x80 for byte in sums_raw), SUMS_NAME + " holds a non-ASCII byte")
    entries = parse_sums(sums_raw.decode("ascii"))
    problems = listing_problems([name for name, _ in entries], names)
    need(not problems, "; ".join(problems))
    contents = {}
    for name, digest in entries:
        with open(os.path.join(here, name), "rb") as handle:
            data = handle.read()
        need(hashlib.sha256(data).hexdigest() == digest, "SHA-256 differs from " + SUMS_NAME + ": " + name)
        contents[name] = data
    need(CERT_NAME in contents, CERT_NAME + " is not listed in " + SUMS_NAME)
    return len(entries), hashlib.sha256(sums_raw).hexdigest(), contents[CERT_NAME]


# ---------------------------------------------------------------------------
# Step 2: strict parse of the certificate
# ---------------------------------------------------------------------------
def parse_certificate(raw):
    """Layout: comment lines that start with '#', then the line '42 5', then 42 rows
    of 42 entries separated by single spaces: '-' on the diagonal and one of the
    digits 0 to 4 elsewhere. Nothing else. Returns the matrix, None on the diagonal."""
    need(len(raw) > 0, "empty file")
    need(all(byte < 0x80 for byte in raw), "non-ASCII byte")
    text = raw.decode("ascii")
    need("\r" not in text, "carriage return in the file")
    need(text.endswith("\n"), "the file does not end with a newline")
    lines = text[:-1].split("\n")
    first = 0
    while first < len(lines) and lines[first].startswith("#"):
        first += 1
    body = lines[first:]
    need(len(body) == N + 1, "expected one header line and %d rows, found %d lines" % (N, len(body)))
    need(body[0] == "%d %d" % (N, K), "the header line is not '%d %d'" % (N, K))
    allowed = set(str(colour) for colour in range(K))
    matrix = []
    for r in range(N):
        tokens = body[1 + r].split(" ")
        need(len(tokens) == N, "row %d has %d entries" % (r, len(tokens)))
        row = []
        for c in range(N):
            token = tokens[c]
            if r == c:
                need(token == "-", "entry (%d,%d) on the diagonal is not '-'" % (r, c))
                row.append(None)
            else:
                need(token in allowed, "entry (%d,%d) is not a colour: %r" % (r, c, token))
                row.append(int(token))
        matrix.append(row)
    return matrix


# ---------------------------------------------------------------------------
# Steps 3 to 5: the checks on the matrix
# ---------------------------------------------------------------------------
def asymmetric_pairs(matrix):
    n = len(matrix)
    return [(i, j) for i in range(n) for j in range(i + 1, n) if matrix[i][j] != matrix[j][i]]


def edge_counts(matrix, k):
    n = len(matrix)
    counts = [0] * k
    for i in range(n):
        for j in range(i + 1, n):
            counts[matrix[i][j]] += 1
    return tuple(counts)


def neighbour_masks(matrix, k):
    """masks[colour][i] has bit j set when the edge {i, j} has that colour."""
    n = len(matrix)
    masks = [[0] * n for _ in range(k)]
    for i in range(n):
        for j in range(n):
            if i != j:
                masks[matrix[i][j]][i] |= 1 << j
    return masks


def common_neighbour_report(matrix, k):
    """Method A. A graph contains K_{2,3} exactly when some two distinct vertices
    have three common neighbours. For each colour and each pair u < v this counts
    the vertices joined to both u and v by edges of that colour.
    Returns (number of (colour, pair) with a count of 3 or more, largest count,
    the list of how many (colour, pair) have each count)."""
    n = len(matrix)
    masks = neighbour_masks(matrix, k)
    bad = 0
    largest = 0
    histogram = {}
    for colour in range(k):
        row = masks[colour]
        for u in range(n):
            mask_u = row[u]
            for v in range(u + 1, n):
                count = bin(mask_u & row[v]).count("1")
                histogram[count] = histogram.get(count, 0) + 1
                if count > largest:
                    largest = count
                if count >= 3:
                    bad += 1
    return bad, largest, tuple(histogram.get(count, 0) for count in range(largest + 1))


def first_copy(matrix, k):
    """A monochromatic K_{2,3} found through method A, as (colour, (u, v), (a, b, c)), or None."""
    n = len(matrix)
    masks = neighbour_masks(matrix, k)
    for colour in range(k):
        row = masks[colour]
        for u in range(n):
            for v in range(u + 1, n):
                common = row[u] & row[v]
                if bin(common).count("1") >= 3:
                    three = [w for w in range(n) if common >> w & 1][:3]
                    return colour, (u, v), tuple(three)
    return None


def is_literal_copy(matrix, colour, pair, triple):
    """The definition, edge by edge: five distinct vertices and six edges of the given colour."""
    if len(set(pair) | set(triple)) != 5:
        return False
    return all(matrix[p][t] == colour for p in pair for t in triple)


def copies_report(matrix):
    """Method B, the definition taken literally. A copy of K_{2,3} in K_n is a set
    {u, v} of two vertices and a set {a, b, c} of three other vertices; its edges
    are u-a, u-b, u-c, v-a, v-b, v-c.
    Returns (number of copies examined, number with six edges of one colour)."""
    n = len(matrix)
    vertices = range(n)
    examined = 0
    monochromatic = 0
    for u, v in itertools.combinations(vertices, 2):
        row_u, row_v = matrix[u], matrix[v]
        others = [w for w in vertices if w != u and w != v]
        for a, b, c in itertools.combinations(others, 3):
            examined += 1
            colour = row_u[a]
            if (row_u[b] == colour and row_u[c] == colour and row_v[a] == colour
                    and row_v[b] == colour and row_v[c] == colour):
                monochromatic += 1
    return examined, monochromatic


def differences(first, second):
    n = len(first)
    return sum(1 for i in range(n) for j in range(n) if first[i][j] != second[i][j])


# ---------------------------------------------------------------------------
# Step 6: the group of the maps x -> u*x + a modulo 7, and the table
# ---------------------------------------------------------------------------
GROUP = tuple((u, a) for u in range(1, P) for a in range(P))    # vertex 7(u-1)+a is the map (u, a)
IDENTITY = (1, 0)


def compose(g, h):
    """The map x -> g(h(x)): (u, a)(v, b) = (u*v, u*b + a)."""
    return ((g[0] * h[0]) % P, (g[0] * h[1] + g[1]) % P)


def inverse(g):
    u_inverse = next(w for w in range(1, P) if (g[0] * w) % P == 1)
    return (u_inverse, (-u_inverse * g[1]) % P)


def table_value(table, g):
    return table[g[0] - 1][g[1]]


def table_problems(table):
    """Shape and symmetry of a table: 6 rows of 7, no colour for the identity only,
    colours 0 to 4 elsewhere, and T(g^-1) = T(g)."""
    problems = []
    if len(table) != P - 1 or any(len(row) != P for row in table):
        return ["the table is not 6 rows of 7"]
    for g in GROUP:
        value = table_value(table, g)
        if g == IDENTITY:
            if value is not None:
                problems.append("the identity has a colour")
        elif value not in range(K):
            problems.append("no colour for the map %r" % (g,))
        elif table_value(table, inverse(g)) != value:
            problems.append("T differs on the map %r and its inverse" % (g,))
    return problems


def table_colouring(table):
    """The matrix whose entry (g, h) is T(g^-1 h), vertices in the order of GROUP."""
    return [[None if g == h else table_value(table, compose(inverse(g), h)) for h in GROUP] for g in GROUP]


def classes_of(table):
    return [frozenset(g for g in GROUP if g != IDENTITY and table_value(table, g) == colour) for colour in range(K)]


def shift_report(table):
    """For each colour class S and each map d other than the identity: the number of
    maps that lie in both S and dS = {d s : s in S}. By the lemma of the note this is
    the number of common neighbours, in that colour, of any two vertices g and g d.
    Returns (largest number, the list of how many (S, d) have each number)."""
    largest = 0
    histogram = {}
    for cls in classes_of(table):
        for d in GROUP:
            if d == IDENTITY:
                continue
            count = sum(1 for s in cls if compose(d, s) in cls)
            histogram[count] = histogram.get(count, 0) + 1
            if count > largest:
                largest = count
    return largest, tuple(histogram.get(count, 0) for count in range(largest + 1))


# ---------------------------------------------------------------------------
# Step 8: side facts used in the note
# ---------------------------------------------------------------------------
def residue_colouring_largest(p, k):
    """The colouring of the complete graph on the integers modulo a prime p = 1 (mod 2k)
    in which the edge {x, y} gets the class of x - y among the k cosets of the k-th
    powers. Returns the largest number of common neighbours of two vertices in one colour."""
    need(p > 2 and all(p % q for q in range(2, p)) and (p - 1) % (2 * k) == 0, "bad modulus %d for %d classes" % (p, k))
    powers = set(pow(x, k, p) for x in range(1, p))
    need(len(powers) == (p - 1) // k and (p - 1) in powers, "the %d-th powers modulo %d" % (k, p))
    classes = []
    covered = set()
    for x in range(1, p):
        if x not in covered:
            coset = set((x * y) % p for y in powers)
            classes.append(coset)
            covered |= coset
    need(len(classes) == k and len(covered) == p - 1, "the cosets modulo %d" % p)
    return max(len(cls & set((d + s) % p for s in cls)) for cls in classes for d in range(1, p))


def upper_bound_arithmetic():
    """The numbers in the proof, quoted in the note, that K_56 has no colouring with
    5 colours and no monochromatic K_{2,3}. Returns a line of text."""
    n, k, t = 56, 5, 2
    d = t * k + 1
    need(n - 1 == k * d and d == 11, "56 - 1 = 5 * 11")
    # least value of the sum of C(x_i, 2) over five colour degrees x_1 >= ... >= x_5 that add up to 55
    def splits(total, parts, largest):
        # all ways to write total as a sum of the given number of integers, largest first, none above 'largest'
        if parts == 1:
            if 0 <= total <= largest:
                yield (total,)
            return
        for first in range(min(total, largest), -1, -1):
            for rest in splits(total - first, parts - 1, first):
                yield (first,) + rest

    best, where, seen = None, [], 0
    for degrees in splits(n - 1, k, n - 1):
        seen += 1
        value = sum(x * (x - 1) // 2 for x in degrees)
        if best is None or value < best:
            best, where = value, [degrees]
        elif value == best:
            where.append(degrees)
    need(seen > 1000 and best == k * (d * (d - 1) // 2) == 275 and where == [(d,) * k], "the least sum of C(x, 2)")
    pairs = n * (n - 1) // 2
    need(n * best == k * t * pairs == 15400, "56 * 275 = 5 * 2 * C(56,2)")
    need(d - t == 9 and 3 * 3 == 9 and d % 3 != 0, "9 = 3 * 3 and 3 does not divide 11")
    need(all((d + 3 * x) != 0 for x in range(-(n - 1), n)), "11 + 3x = 0 has no solution in integers")
    return ("least sum of C(x,2) over five degrees adding to 55: %d, only at 11,11,11,11,11; "
            "56 * %d = 5 * 2 * C(56,2) = %d; 11 - 2 = 9 = 3 * 3; 3 does not divide 11" % (best, best, n * best))


# ---------------------------------------------------------------------------
# Step 7: controls
# ---------------------------------------------------------------------------
def one_colour(n):
    return [[None if i == j else 0 for j in range(n)] for i in range(n)]


def parse_fails(raw):
    try:
        parse_certificate(raw)
    except Fail:
        return True
    return False


def sums_fail(text):
    try:
        parse_sums(text)
    except Fail:
        return True
    return False


def run_controls(raw, matrix):
    lines = []

    # 7a. Every recolouring of one edge, through method A. Where method A rejects, a
    # monochromatic K_{2,3} is taken from it and checked edge by edge against the
    # definition. Where method A accepts, method B examines every copy of K_{2,3}.
    work = [row[:] for row in matrix]
    tried = rejected = accepted = shown = confirmed = 0
    kinds = set()
    for u in range(N):
        for v in range(u + 1, N):
            old = work[u][v]
            for colour in range(K):
                if colour == old:
                    continue
                work[u][v] = work[v][u] = colour
                tried += 1
                bad, _, _ = common_neighbour_report(work, K)
                if bad > 0:
                    rejected += 1
                    found = first_copy(work, K)
                    if found is not None and is_literal_copy(work, *found):
                        shown += 1
                else:
                    accepted += 1
                    kinds.add((compose(inverse(GROUP[u]), GROUP[v]), old, colour))
                    kinds.add((compose(inverse(GROUP[v]), GROUP[u]), old, colour))
                    examined, monochromatic = copies_report(work)
                    if examined == PIN_COPIES and monochromatic == 0:
                        confirmed += 1
            work[u][v] = work[v][u] = old
    need(differences(work, matrix) == 0, "control 7a did not restore the matrix")
    need(tried == PIN_RECOLOURINGS, "control 7a tried %d recolourings, not %d" % (tried, PIN_RECOLOURINGS))
    need(rejected == PIN_RECOLOURINGS_REJECTED and accepted == PIN_RECOLOURINGS_ACCEPTED,
         "control 7a: %d rejected and %d accepted, not the pinned numbers" % (rejected, accepted))
    need(shown == rejected, "control 7a: %d rejections without a monochromatic K_{2,3} to show" % (rejected - shown))
    need(confirmed == accepted, "control 7a: methods A and B disagree on %d recolourings" % (accepted - confirmed))
    need(kinds == {PIN_ACCEPTED_KIND}, "control 7a: the accepted recolourings are not the pinned ones")
    lines.append("  7a  recolourings of one edge: %d tried; method A rejects %d, each with a monochromatic K_{2,3} checked edge by edge;"
                 % (tried, rejected))
    lines.append("      it accepts %d (an edge {g, g d}, d the map x -> %d*x + %d, moved from colour %d to colour %d), and method B finds"
                 % ((accepted,) + PIN_ACCEPTED_KIND[0] + PIN_ACCEPTED_KIND[1:]))
    lines.append("      no monochromatic K_{2,3} in any of them")

    # 7b. A planted K_{2,3} with parts {0, 1} and {2, 3, 4} in colour 0 must be found by both methods.
    planted = [row[:] for row in matrix]
    for p in (0, 1):
        for q in (2, 3, 4):
            planted[p][q] = planted[q][p] = 0
    bad, largest, _ = common_neighbour_report(planted, K)
    examined, monochromatic = copies_report(planted)
    need(bad > 0 and largest >= 3 and monochromatic > 0 and examined == PIN_COPIES,
         "control 7b: a planted K_{2,3} was not found")
    need(is_literal_copy(planted, 0, (0, 1), (2, 3, 4)) and not is_literal_copy(matrix, 0, (0, 1), (2, 3, 4)),
         "control 7b: the edge-by-edge test")
    lines.append("  7b  planted K_{2,3} on {0,1} and {2,3,4}: found by method A (%d pairs) and by method B (%d copies)"
                 % (bad, monochromatic))

    # 7c. Small graphs with known answers. K_5 in one colour holds C(5,2) = 10 copies of
    # K_{2,3}, and each of its 10 pairs has 3 common neighbours. K_5 with one K_{2,3} in
    # colour 0 and its other 4 edges in colour 1 holds exactly one monochromatic copy.
    # K_4 in one colour has no K_{2,3}, and its pairs have exactly 2 common neighbours.
    need(copies_report(one_colour(5)) == (10, 10), "control 7c: K_5, method B")
    need(common_neighbour_report(one_colour(5), 1)[:2] == (10, 3), "control 7c: K_5, method A")
    single = [[None if i == j else 1 for j in range(5)] for i in range(5)]
    for p in (0, 1):
        for q in (2, 3, 4):
            single[p][q] = single[q][p] = 0
    need(copies_report(single) == (10, 1), "control 7c: one K_{2,3} on 5 vertices, method B")
    need(common_neighbour_report(single, 2)[:2] == (1, 3), "control 7c: one K_{2,3} on 5 vertices, method A")
    need(first_copy(single, 2) == (0, (0, 1), (2, 3, 4)), "control 7c: one K_{2,3} on 5 vertices, the copy shown")
    need(copies_report(one_colour(4)) == (0, 0), "control 7c: K_4, method B")
    need(common_neighbour_report(one_colour(4), 1) == (0, 2, (0, 0, 6)), "control 7c: K_4, method A")
    lines.append("  7c  small graphs: K_5 10 of 10 copies; one K_{2,3} on 5 vertices found once by each method; K_4 none, with counts exactly 2")

    # 7d. The parser and the symmetry test. Each changed copy of the file must fail
    # the parse, except the first, which must parse and then fail the symmetry test.
    text = raw.decode("ascii")
    head, rows = text[:-1].split("\n")[:-N], text[:-1].split("\n")[-N:]

    def rebuilt(new_head, new_rows):
        return ("\n".join(new_head + new_rows) + "\n").encode("ascii")

    need(rebuilt(head, rows) == raw, "control 7d: the file was not rebuilt exactly")
    row0 = rows[0].split(" ")
    flipped = row0[:]
    flipped[1] = str((int(row0[1]) + 1) % K)
    asymmetric = parse_certificate(rebuilt(head, [" ".join(flipped)] + rows[1:]))
    need(len(asymmetric_pairs(asymmetric)) == 1, "control 7d: an asymmetric entry was not found")
    need(len(asymmetric_pairs(matrix)) == 0, "control 7d: the matrix itself")

    def with_entry(position, token):
        changed = row0[:]
        changed[position] = token
        return rebuilt(head, [" ".join(changed)] + rows[1:])

    broken = [
        with_entry(1, str(K)),                                  # colour out of range
        with_entry(1, "-"),                                     # '-' off the diagonal
        with_entry(0, "0"),                                     # a colour on the diagonal
        with_entry(1, "0" + row0[1]),                           # leading zero
        with_entry(1, "+" + row0[1]),                           # sign
        with_entry(1, ""),                                      # empty entry (two spaces)
        rebuilt(head, rows[:-1]),                               # a row missing
        rebuilt(head, rows + [rows[-1]]),                       # a row too many
        rebuilt(head, [rows[0] + " 0"] + rows[1:]),             # an entry too many
        rebuilt(head, [" ".join(row0[:-1])] + rows[1:]),        # an entry missing
        rebuilt(head[:-1] + ["%d %d" % (N, K - 1)], rows),      # wrong number of colours
        rebuilt(head[:-1] + ["%d %d" % (N - 1, K)], rows),      # wrong number of vertices
        rebuilt(head[:-1], rows),                               # no header line
        rebuilt(head, [rows[0].replace(" ", "\t", 1)] + rows[1:]),  # a tab
        raw.replace(b"\n", b"\r\n"),                            # other line ends
        raw[:-1],                                               # no final newline
        raw + b"\n",                                            # an empty line at the end
        raw + b"# end\n",                                       # a comment after the matrix
        raw[:-2] + bytes([0xB2]) + b"\n",                       # a non-ASCII byte
        b"",                                                    # empty file
    ]
    failed = sum(1 for candidate in broken if parse_fails(candidate))
    need(failed == len(broken), "control 7d: %d of %d damaged files passed the parser" % (len(broken) - failed, len(broken)))
    lines.append("  7d  parser: asymmetric entry found; %d of %d damaged copies of the file rejected" % (failed, len(broken)))

    # 7e. The group and the table.
    need(len(set(GROUP)) == N and IDENTITY in GROUP, "control 7e: the 42 maps")
    need(all(compose(g, h) in GROUP for g in GROUP for h in GROUP), "control 7e: closure")
    need(all(compose(IDENTITY, g) == g == compose(g, IDENTITY) for g in GROUP), "control 7e: the identity")
    need(all(compose(g, inverse(g)) == IDENTITY == compose(inverse(g), g) for g in GROUP), "control 7e: inverses")
    triples = sum(1 for f in GROUP for g in GROUP for h in GROUP
                  if compose(compose(f, g), h) == compose(f, compose(g, h)))
    need(triples == N ** 3, "control 7e: associativity fails on %d triples" % (N ** 3 - triples))
    # the product must be the composition of the maps, checked on every point
    need(all((compose(g, h)[0] * x + compose(g, h)[1]) % P == (g[0] * ((h[0] * x + h[1]) % P) + g[1]) % P
             for g in GROUP for h in GROUP for x in range(P)), "control 7e: the product is not the composition")
    need(any(compose(g, h) != compose(h, g) for g in GROUP for h in GROUP), "control 7e: the group commutes")
    need(not table_problems(TABLE), "control 7e: the pinned table")
    # a table with the colours of one map and its inverse changed: symmetric, but its colouring differs
    # from the file and has a monochromatic K_{2,3}
    changed = [list(row) for row in TABLE]
    g = (2, 1)
    for target in (g, inverse(g)):
        changed[target[0] - 1][target[1]] = (table_value(TABLE, g) + 1) % K
    need(not table_problems(changed), "control 7e: the changed table should still be symmetric")
    changed_matrix = table_colouring(changed)
    need(differences(changed_matrix, matrix) > 0, "control 7e: a changed table gives the same matrix")
    need(common_neighbour_report(changed_matrix, K)[0] > 0 and shift_report(changed)[0] >= 3,
         "control 7e: a changed table gives no monochromatic K_{2,3}")
    # a table changed on one map only is not symmetric
    lopsided = [list(row) for row in TABLE]
    lopsided[g[0] - 1][g[1]] = (table_value(TABLE, g) + 1) % K
    need(table_problems(lopsided), "control 7e: a table that differs on a map and its inverse was accepted")
    # the rule T(g h^-1) in place of T(g^-1 h) gives another matrix
    other_rule = [[None if a == b else table_value(TABLE, compose(a, inverse(b))) for b in GROUP] for a in GROUP]
    other = differences(other_rule, matrix)
    need(other > 0, "control 7e: the rule T(g h^-1) gives the same matrix")
    lines.append("  7e  group: 42 maps, closed, with inverses, associative on %d triples, not commutative; a changed table and the rule T(g h^-1) told apart"
                 % triples)

    # 7f. The file list.
    good = "0" * 64 + "  a.txt\n" + "f" * 64 + "  b.txt\n"
    need(not sums_fail(good), "control 7f: a good list was refused")
    bad_lists = [
        "",                                                     # empty
        good[:-1],                                              # no final newline
        "0" * 64 + " a.txt\n",                                  # one space
        "0" * 63 + "  a.txt\n",                                 # short digest
        "0" * 64 + "xya  b.txt\n",                              # no two spaces after the digest
        "A" * 64 + "  a.txt\n",                                 # upper case
        "0" * 64 + "  dir/a.txt\n",                             # a path
        "0" * 64 + "  .hidden\n",                               # a dot name
        "0" * 64 + "  a.txt\n" + "1" * 64 + "  a.txt\n",        # listed twice
        "0" * 64 + "  " + SUMS_NAME + "\n",                     # lists itself
    ]
    refused_lists = sum(1 for candidate in bad_lists if sums_fail(candidate))
    need(refused_lists == len(bad_lists), "control 7f: a bad list was accepted")
    need(listing_problems(["a", "b"], ["a", "b", SUMS_NAME]) == [], "control 7f: a matching folder")
    need(len(listing_problems(["a", "b"], ["a", "b", "c.py", SUMS_NAME])) == 1, "control 7f: an extra file")
    need(len(listing_problems(["a", "b"], ["a", SUMS_NAME])) == 1, "control 7f: a missing file")
    need(len(listing_problems(["a", "b"], ["a", "b"])) == 1, "control 7f: no list in the folder")
    lines.append("  7f  file list: %d of %d bad lists refused; an extra file, a missing file and a missing list reported"
                 % (refused_lists, len(bad_lists)))
    return lines


# ---------------------------------------------------------------------------
def main():
    started = time.time()
    out = sys.stdout.write
    out("check_k42.py: checking that %s is a colouring of the edges of K_%d with %d colours\n" % (CERT_NAME, N, K))
    out("and no K_{2,3} in one colour, which shows R_%d(K_{2,3}) >= %d\n" % (K, N + 1))
    out("pinned: sha256 of %s = %s\n" % (CERT_NAME, CERT_SHA256))
    out("pinned: table T, rows u = 1..6, columns a = 0..6 (the map x -> u*x + a modulo 7)\n")
    for position, row in enumerate(TABLE):
        out("pinned:   u = %d:  %s\n" % (position + 1, " ".join("-" if x is None else str(x) for x in row)))
    out("pinned: edges per colour = %s; copies of K_{2,3} in K_%d = %d\n"
        % (" ".join(str(x) for x in PIN_EDGES), N, PIN_COPIES))
    try:
        if len(sys.argv) != 1:
            raise Fail("this program takes no argument")
        out("step 0  isolated mode, no -O: ok\n")

        here = os.path.dirname(os.path.realpath(__file__))
        listed, sums_digest, raw = check_folder(here)
        out("step 1  %s lists %d files; the folder holds exactly these and %s; every SHA-256 matches: ok\n"
            % (SUMS_NAME, listed, SUMS_NAME))
        out("        sha256 of %s = %s\n" % (SUMS_NAME, sums_digest))
        out("        (compare this value with the one published with the release)\n")

        digest = hashlib.sha256(raw).hexdigest()
        need(digest == CERT_SHA256, "the SHA-256 of %s is %s, not the pinned value" % (CERT_NAME, digest))
        matrix = parse_certificate(raw)
        out("step 2  %s: SHA-256 equal to the pinned value; strict parse: ok\n" % CERT_NAME)

        need(not asymmetric_pairs(matrix), "the matrix is not symmetric")
        counts = edge_counts(matrix, K)
        need(counts == PIN_EDGES, "edges per colour are %r, not the pinned values" % (counts,))
        need(sum(counts) == N * (N - 1) // 2, "the edge counts do not add up to %d" % (N * (N - 1) // 2))
        out("step 3  symmetric; colours 0 to %d; edges per colour %s, total %d: ok\n"
            % (K - 1, " ".join(str(x) for x in counts), sum(counts)))

        bad, largest, histogram = common_neighbour_report(matrix, K)
        need(bad == 0 and largest == 2, "method A: %d pairs with three or more common neighbours in one colour" % bad)
        need(histogram == PIN_PAIR_COUNTS, "method A: the counts %r are not the pinned ones" % (histogram,))
        need(first_copy(matrix, K) is None, "method A: a monochromatic K_{2,3} can be shown")
        out("step 4  method A: pairs with three or more common neighbours in one colour: %d; largest count: %d: ok\n"
            % (bad, largest))
        out("        (pairs with 0, 1, 2 common neighbours: %s of %d)\n"
            % (", ".join(str(x) for x in histogram), sum(histogram)))

        examined, monochromatic = copies_report(matrix)
        need(examined == PIN_COPIES, "method B examined %d copies, not %d" % (examined, PIN_COPIES))
        need(examined == (N * (N - 1) // 2) * ((N - 2) * (N - 3) * (N - 4) // 6), "the number of copies of K_{2,3}")
        need(monochromatic == 0, "method B: %d copies of K_{2,3} in one colour" % monochromatic)
        out("step 5  method B: copies of K_{2,3} examined: %d; in one colour: %d: ok\n" % (examined, monochromatic))

        problems = table_problems(TABLE)
        need(not problems, "the pinned table: " + "; ".join(problems[:3]))
        sizes = tuple(len(cls) for cls in classes_of(TABLE))
        need(sizes == PIN_CLASS_SIZES and sum(sizes) == N - 1, "the classes have %r maps, not the pinned numbers" % (sizes,))
        mismatches = differences(table_colouring(TABLE), matrix)
        need(mismatches == 0, "the matrix differs from the colouring of the pinned table in %d entries" % mismatches)
        shift_largest, shift_histogram = shift_report(TABLE)
        need(shift_largest == 2 and shift_histogram == PIN_SHIFT_COUNTS,
             "the classes: largest overlap %d, counts %r" % (shift_largest, shift_histogram))
        out("step 6  matrix equal to the colouring T(g^-1 h) of the pinned table; T(g^-1) = T(g); classes of %s maps;\n"
            % ", ".join(str(x) for x in sizes))
        out("        maps in both S and dS, over the %d pairs of a class S and a map d: at most %d (0, 1, 2 for %s pairs): ok\n"
            % (sum(shift_histogram), shift_largest, ", ".join(str(x) for x in shift_histogram)))

        control_lines = run_controls(raw, matrix)
        out("step 7  controls: ok\n")
        for line in control_lines:
            out(line + "\n")

        parts = []
        for p, classes, pin_largest in PIN_RESIDUE_COLOURINGS:
            found = residue_colouring_largest(p, classes)
            need(found == pin_largest, "step 8: modulus %d with %d classes has largest count %d, not %d"
                 % (p, classes, found, pin_largest))
            parts.append("modulo %d with %d classes: %d" % (p, classes, found))
        out("step 8  largest number of common neighbours in a colour, colourings by power-residue classes: %s: ok\n"
            % "; ".join(parts))
        out("        upper bound 56: %s: ok\n" % upper_bound_arithmetic())
    except Fail as problem:
        out("FAIL: %s\n" % problem)
        sys.stderr.write("elapsed: %.1f s\n" % (time.time() - started))
        return 1
    except OSError as problem:
        out("FAIL: a file of the folder could not be read (%s)\n" % (problem.strerror or type(problem).__name__))
        sys.stderr.write("elapsed: %.1f s\n" % (time.time() - started))
        return 1
    out("PASS: %s is a colouring of the edges of K_%d with %d colours and no K_{2,3} in one colour. R_%d(K_{2,3}) >= %d.\n"
        % (CERT_NAME, N, K, K, N + 1))
    sys.stderr.write("elapsed: %.1f s\n" % (time.time() - started))
    return 0


if __name__ == "__main__":
    sys.exit(main())
