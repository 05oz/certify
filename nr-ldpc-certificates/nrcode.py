#!/usr/bin/env python3
"""Definition of the codes checked in this directory, written out plainly. Standard library only.

THE TABLE. Rows 0 to 5 and columns 0 to 27 of Table 5.3.2-2 (LDPC base graph 1) of 3GPP TS 38.212,
set index 1 (lifting sizes 3, 6, 12, 24, 48, 96, 192, 384), as a text file:
    6 28
    <28 integers per line, 6 lines; -1 means that the table has no entry there>
The file is not stored in this repository. bg1tab.py builds it from a copy of the standard or from
two public transcriptions, and every checker refuses a file whose SHA-256 differs from TABLE_SHA256.

THE CODES, in the notation of arXiv:2607.04716 (Sections 2.2, 2.3 and 3.1). Rows and blocks are
numbered from 1. For a lifting size q, block j of a word is a polynomial c_j(x) in
F2[x]/(x^q + 1); here it is stored as the set of its exponents. Row i of the table gives the check
    sum over the blocks j with an entry E_ij of   x^(E_ij mod q) * c_j(x)   =   0.
C(E[r],q) is the set of block vectors (c_1, ..., c_(22+r)) that satisfy rows 1 to r (r = 4, 5, 6).
C'(E[r],q) is C(E[r],q) with blocks 1 and 2 deleted (the 2q bits that are not transmitted).

A word is a dict {block: [exponents]}. Nothing in this module searches for anything.
"""
import hashlib

TABLE_SHA256 = "188e5c37425d31eb88bf6bec71d3207a8ed43a662ccac96df0fc14b41239bdd2"
SIZES = (3, 6, 12, 24, 48, 96, 192, 384)


class TableError(Exception):
    pass


def read_table(path):
    """Return (table, sha256 hex) for a table file in the canonical text form."""
    with open(path, "rb") as f:
        raw = f.read()
    digest = hashlib.sha256(raw).hexdigest()
    try:
        lines = raw.decode("ascii").split("\n")
        nrows, ncols = (int(v) for v in lines[0].split())
        table = [[int(v) for v in lines[1 + i].split()] for i in range(nrows)]
    except (ValueError, IndexError, UnicodeDecodeError):
        raise TableError("the table file is not in the form '6 28' followed by 6 lines of 28 integers")
    if (nrows, ncols) != (6, 28) or any(len(row) != 28 for row in table):
        raise TableError("the table must have 6 rows and 28 columns")
    if any(v < -1 for row in table for v in row):
        raise TableError("entries must be -1 or non-negative")
    return table, digest


def pinned_table(path):
    """Read the table and stop unless it is the pinned one. Prints one line about the hash."""
    table, digest = read_table(path)
    if digest != TABLE_SHA256:
        print("table sha256 %s : NOT THE PINNED TABLE (%s)" % (digest, TABLE_SHA256))
        raise TableError("wrong table")
    print("table sha256 %s (as pinned)" % digest)
    return table


def shape(layers):
    """(number of rows, number of blocks) of the unpunctured code with the given number of layers."""
    if layers not in (4, 5, 6):
        raise ValueError("layers must be 4, 5 or 6")
    return layers, 22 + layers


def well_formed(word, q, nblocks):
    """Every block label is in 1..nblocks and every block is a non-empty list of distinct exponents in 0..q-1."""
    for j, exps in word.items():
        if not (isinstance(j, int) and 1 <= j <= nblocks):
            return False
        if not exps or len(set(exps)) != len(exps):
            return False
        if any((not isinstance(t, int)) or t < 0 or t >= q for t in exps):
            return False
    return True


def weight(word, first_block=1):
    """Number of nonzero coefficients in the blocks numbered first_block and higher."""
    return sum(len(exps) for j, exps in word.items() if j >= first_block)


def row_terms(table, q, word, i):
    """Row i (from 1): the list of (block, E_ij, exponents of x^(E_ij) c_j) over the blocks of the word."""
    out = []
    for j in sorted(word):
        e = table[i - 1][j - 1]
        if e >= 0:
            out.append((j, e, [(t + e) % q for t in word[j]]))
    return out


def row_residue(table, q, word, i):
    """Exponents that survive in row i after cancellation (the empty list means the check holds)."""
    odd = set()
    for (_, _, exps) in row_terms(table, q, word, i):
        for k in exps:
            if k in odd:
                odd.remove(k)
            else:
                odd.add(k)
    return sorted(odd)


def failing_rows(table, layers, q, word):
    """List of (row, surviving exponents) over rows 1..layers; empty means the word is a codeword."""
    bad = []
    for i in range(1, layers + 1):
        res = row_residue(table, q, word, i)
        if res:
            bad.append((i, res))
    return bad


def is_codeword(table, layers, q, word):
    nrows, nblocks = shape(layers)
    return well_formed(word, q, nblocks) and not failing_rows(table, layers, q, word)


def standard_form_failures(table, layers, q, word):
    """The same test written as the standard writes it. Block (i, j) of the binary matrix is the
    q x q identity circularly shifted to the right P = E_ij mod q times, so its row r has its one in
    column (r + P) mod q. A word given by exponents t in the convention above has its ones at the
    offsets (-t) mod q there. Returns the number of scalar checks (i, r) with odd parity."""
    bad = 0
    for i in range(1, layers + 1):
        par = [0] * q
        for j, exps in word.items():
            e = table[i - 1][j - 1]
            if e < 0:
                continue
            for t in exps:
                offset = (-t) % q
                par[(offset - e) % q] ^= 1        # row r has a one at column offset when r + P = offset
        bad += sum(par)
    return bad


def table_facts(table):
    """The three facts about the table that the arguments in the note use."""
    t1 = table[1][1] == -1 and table[1][0] >= 0 and table[0][0] >= 0 and table[0][1] >= 0
    t2 = all(table[i][j] == -1 for i in range(4) for j in (26, 27))
    t3 = ([table[i][26] for i in range(6)] == [-1, -1, -1, -1, 0, -1]
          and [table[i][27] for i in range(6)] == [-1, -1, -1, -1, -1, 0])
    return t1, t2, t3


def solve_blocks_1_2(table, q, transmitted):
    """Given the blocks 3..26 of a word, return (c_1, c_2) as sorted exponent lists, the only blocks 1
    and 2 for which rows 2 and 1 hold. Row 2 has an entry in block 1 and none in block 2, so it gives
    c_1; row 1 then gives c_2. (Fact T1 is checked first.)"""
    t1, _, _ = table_facts(table)
    if not t1:
        raise TableError("the table does not have the entry pattern that this step uses")
    rest = {j: list(exps) for j, exps in transmitted.items() if 3 <= j <= 26}
    c1 = sorted((k - table[1][0]) % q for k in row_residue(table, q, rest, 2))
    with_c1 = dict(rest)
    if c1:
        with_c1[1] = c1
    c2 = sorted((k - table[0][1]) % q for k in row_residue(table, q, with_c1, 1))
    return c1, c2


def preimage(table, q, transmitted):
    """The word of blocks 1..26 that has the given blocks 3..26 and satisfies rows 1 and 2."""
    c1, c2 = solve_blocks_1_2(table, q, transmitted)
    full = {j: list(exps) for j, exps in transmitted.items()}
    if c1:
        full[1] = c1
    if c2:
        full[2] = c2
    return full


def in_punctured_4(table, q, transmitted):
    """Is the block vector on blocks 3..26 a word of C'(E[4],q)? It is one exactly when its preimage
    under rows 1 and 2 also satisfies rows 3 and 4."""
    if any(j < 3 or j > 26 for j in transmitted):
        return False
    if not well_formed(transmitted, q, 26):
        return False
    return not failing_rows(table, 4, q, preimage(table, q, transmitted))


def shift(word, s, q):
    return {j: sorted((t + s) % q for t in exps) for j, exps in word.items()}


def as_pairs(word):
    return tuple(sorted((j, t) for j, exps in word.items() for t in exps))


def canonical(word, q):
    """(representative, stabiliser size) of the orbit of the word under the simultaneous cyclic shift
    of all blocks. The representative is the smallest sorted list of (block, exponent) pairs among the
    shifts that put a bit of the lowest block at exponent 0."""
    lowest = min(word)
    images = [as_pairs(shift(word, -t, q)) for t in word[lowest]]
    best = min(images)
    return best, sum(1 for im in images if im == best)


def from_pairs(pairs):
    word = {}
    for j, t in pairs:
        word.setdefault(j, []).append(t)
    return word


def parse_word(text):
    """'6:0 7:196 26:123,253,256' -> {6: [0], 7: [196], 26: [123, 253, 256]}"""
    word = {}
    for item in text.split():
        j, exps = item.split(":")
        if int(j) in word:
            raise ValueError("block %s listed twice" % j)
        word[int(j)] = [int(t) for t in exps.split(",")]
    return word


def show_word(word):
    parts = []
    for j in sorted(word):
        terms = " + ".join("1" if t == 0 else ("x" if t == 1 else "x^%d" % t) for t in sorted(word[j]))
        parts.append("c_%d = %s" % (j, terms))
    return ", ".join(parts)


def block_support(word, first_block=1):
    return sorted(j for j in word if j >= first_block)


def gf2_rank(vectors):
    """Rank over GF(2) of a list of integers read as bit vectors."""
    pivots = {}
    for v in vectors:
        while v:
            top = v.bit_length() - 1
            if top in pivots:
                v ^= pivots[top]
            else:
                pivots[top] = v
                break
    return len(pivots)


def column(table, layers, q, j, t):
    """The checks that contain the single bit x^t of block j, as an integer: bit (i - 1) * q + k is
    set when row i gets the term x^k."""
    m = 0
    for i in range(1, layers + 1):
        e = table[i - 1][j - 1]
        if e >= 0:
            m |= 1 << ((i - 1) * q + (t + e) % q)
    return m
