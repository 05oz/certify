# Item 6 of the HQC bracket (task 12, fix 6): the HQC team's encoder on the messages of the revision

Predictions, version 1, written on 2026-12-04 before any run. The workflow `.github/workflows/item6-run.yml` checks the
SHA-256 of this file and of `cases.json` before it fetches or compiles anything.

## Setting

- Code: gitlab.com/pqc-hqc/hqc, tag v5.1.0 = 06567ccbad10580d78dd7863b15d23f41076d57f (D1, F1); tree `src/ref`;
  translation units code.c, crypto_memset.c, reed_muller.c, reed_solomon.c and gf.c, compiled by
  `d1/harness/build.sh` with the team's flags (D1 configuration R-team: gcc-13 -std=c99 -O3 with the team's warnings
  and -Werror); the harness `item6.c` compiled with -std=gnu11 -O2 and linked to them.
- Machine: a GitHub-hosted ubuntu-24.04 runner. Never this laptop.
- Control C2 of D1: every file the compiler reads for a team translation unit or the harness, inside the team's tree,
  has the SHA-256 of D1's column git-06567cc (`d1/harness/data/SHA256-by-commit.json`).

## Cases (`cases.json`, written by `make_cases.py` on the laptop from the v0.21.1 verifier, SHA-256 6c74f80a...)

For each of HQC-1, HQC-3 and HQC-5:
- `best`: the message of section 4 of the revision (message_hex of `HQC-x.best.cert.json`), with that certificate's
  rs_codeword_hex;
- `v0211` (HQC-1 and HQC-5): the message of the v0.21.1 certificate, with its rs_codeword_hex, a control (D1's B51
  passed on these two);
- `zero`: the all-zero message and the all-zero codeword;
- `unit-u`, u = 0 .. 8 k1 - 1: the message with bit u & 7 of byte u >> 3 set, with our encoder's codeword;
- `rand-i`, i = 0 .. 63: messages from a fixed LCG, with our encoder's codeword.

Our encoder is `rs_encode` of the verifier with the printed generator, which the verifier checks equals the product of
(X + alpha^i), i = 1 .. 2 t1, alpha = 0x03, field polynomial 0x11B. `make_cases.py` recomputes the codeword of every
certified message and stops unless it equals the certificate's. Cases per set: HQC-1 195, HQC-3 258, HQC-5 323.

## Predictions

- P1. C2 passes for the three sets.
- P2. Every case: `reed_solomon_encode` returns exactly the n1 bytes of the case.
- P3. Every case: the n1 blocks of `code_encode` are the model's inner codewords (D1's model) of those n1 bytes.
- P4. The two runs of each set print identical logs.

## What follows if they hold

- The three messages of the revision are encoded by the team's reference code exactly as our encoder and the
  certificates say; this is what the lower bounds of the revision use.
- The two encoders agree on every unit message, so on every message, if both are GF(2)-linear. Ours is (rs_encode is
  linear over GF(2) by construction). The team's `reed_solomon_encode` (src/ref/reed_solomon.c, lines 137 to 160 at
  v5.1.0, read on 2026-12-04) is a shift register of XORs and of gf_mul by the generator's coefficients, so it is
  GF(2)-linear if gf_mul(., c) is; the 64 random messages test that consequence and do not prove it.

## Failure

- A build or C2 failure voids that set. Any mismatch fails P2 or P3: no text may then say that our symbols are the
  specification's encoding; the revision says the symbols come from our encoder only, and the mismatch is reported.
