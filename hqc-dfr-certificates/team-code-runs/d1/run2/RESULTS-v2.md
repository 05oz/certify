# D1 results against the predictions file version 1

prepare 2026-12-03 09:36:30 UTC, run 47077663156, runner ubuntu24 20261129.29.1
v5.1.0 -> 06567ccbad10580d78dd7863b15d23f41076d57f
main -> 06567ccbad10580d78dd7863b15d23f41076d57f
merge request 20 head -> 85777a6933af6884a89e9dae318de55997d59784
m=3: family outputs and the D_W mismatch counts equal the hashed results: {'V': {'K': 0, 'A1': 0, 'A2': 0, 'A3': 0, 'A4': 32512, 'T': 2015744}, 'P': {'K': 0, 'A1': 0, 'A2': 0, 'A3': 0, 'A4': 0, 'T': 0}}
m=5: family outputs and the D_W mismatch counts equal the hashed results: {'V': {'K': 0, 'A1': 0, 'A2': 0, 'A3': 0, 'A4': 32512, 'T': 2015744}, 'P': {'K': 0, 'A1': 0, 'A2': 0, 'A3': 0, 'A4': 0, 'T': 0}}
HQC-1: part (b) data written; B = 30..45
HQC-5: part (b) data written; B = 60..89
files: 14
data manifest sha256 b70164119d682d648e6960d9c02ffbb88e6c3ba9c8b536997bb8148a8d90840e


**Rows:** 381; PASS 357, FAIL 3, VOID 3, RECORDED 18 (recorded: outside version 1, or not predicted).

**Stop rules triggered:** none

| check | config | build | predicted | observed | verdict |
|---|---|---|---|---|---|
| C0 | R-O3 | all | runner reports AVX2 | yes | PASS |
| C3 | R-O3 | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | R-O3 | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | R-O3 | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-1 | b: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-1 | a: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-1 | t: two runs, same log | same | PASS |
| C1 | R-O3 | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-O3 | hqc-1 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-O3 | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-O3 | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-O3 | hqc-1 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-O3 | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| C4 | R-O3 | hqc-1 | reversed 65024, full byte 16256 | (65024, 16256) | PASS |
| 5.1 note | R-O3 | hqc-1 | 46 of 46 blocks equal | 46 | PASS |
| 5.1 zero | R-O3 | hqc-1 | 46 of 46 blocks equal | 46 | PASS |
| 5.3 | R-O3 | hqc-1 | 16 wrong, blocks 30..45 | (16, 30, 45, 0) | PASS |
| 5.3a | R-O3 | hqc-1 | 46 of 46 single blocks wrong | (46, 0) | PASS |
| 5.4 | R-O3 | hqc-1 | 0 wrong | 0 | PASS |
| 5.5 note | R-O3 | hqc-1 | 0 blocks differ from M | 0 | PASS |
| 5.5 zero | R-O3 | hqc-1 | 0 blocks differ from M | 0 | PASS |
| 5.6 | R-O3 | hqc-1 | code_decode returns the all-zero message | 1 | PASS |
| 5.7 [D] | R-O3 | hqc-1 | code_decode output differs from the message | 0 | PASS |
| C2 | R-O3 | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | R-O3 | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-3 | b: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-3 | a: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-3 | t: two runs, same log | same | PASS |
| C1 | R-O3 | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-O3 | hqc-3 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-O3 | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-O3 | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-O3 | hqc-3 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-O3 | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| C4 | R-O3 | hqc-3 | reversed 65024, full byte 16256 | (65024, 16256) | PASS |
| C2 | R-O3 | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | R-O3 | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-5 | b: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-5 | a: two runs, same log | same | PASS |
| C6 | R-O3 | hqc-5 | t: two runs, same log | same | PASS |
| C1 | R-O3 | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-O3 | hqc-5 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-O3 | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-O3 | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-O3 | hqc-5 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-O3 | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| C4 | R-O3 | hqc-5 | reversed 65024, full byte 16256 | (65024, 16256) | PASS |
| 5.1 note | R-O3 | hqc-5 | 90 of 90 blocks equal | 90 | PASS |
| 5.1 zero | R-O3 | hqc-5 | 90 of 90 blocks equal | 90 | PASS |
| 5.3 | R-O3 | hqc-5 | 30 wrong, blocks 60..89 | (30, 60, 89, 0) | PASS |
| 5.3a | R-O3 | hqc-5 | 90 of 90 single blocks wrong | (90, 0) | PASS |
| 5.4 | R-O3 | hqc-5 | 0 wrong | 0 | PASS |
| 5.5 note | R-O3 | hqc-5 | 0 blocks differ from M | 0 | PASS |
| 5.5 zero | R-O3 | hqc-5 | 0 blocks differ from M | 0 | PASS |
| 5.6 | R-O3 | hqc-5 | code_decode returns the all-zero message | 1 | PASS |
| 5.7 [D] | R-O3 | hqc-5 | code_decode output differs from the message | 0 | PASS |
| C0 | R-team | all | runner reports AVX2 | yes | PASS |
| C3 | R-team | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | R-team | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | R-team | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | R-team | hqc-1 | b: two runs, same log | same | PASS |
| C6 | R-team | hqc-1 | a: two runs, same log | same | PASS |
| C6 | R-team | hqc-1 | t: two runs, same log | same | PASS |
| C1 | R-team | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-team | hqc-1 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-team | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-team | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-team | hqc-1 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-team | hqc-1 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 5.1 note | R-team | hqc-1 | 46 of 46 blocks equal | 46 | PASS |
| 5.1 zero | R-team | hqc-1 | 46 of 46 blocks equal | 46 | PASS |
| 5.3 | R-team | hqc-1 | 16 wrong, blocks 30..45 | (16, 30, 45, 0) | PASS |
| 5.3a | R-team | hqc-1 | 46 of 46 single blocks wrong | (46, 0) | PASS |
| 5.4 | R-team | hqc-1 | 0 wrong | 0 | PASS |
| 5.5 note | R-team | hqc-1 | 0 blocks differ from M | 0 | PASS |
| 5.5 zero | R-team | hqc-1 | 0 blocks differ from M | 0 | PASS |
| 5.6 | R-team | hqc-1 | code_decode returns the all-zero message | 1 | PASS |
| 5.7 [D] | R-team | hqc-1 | code_decode output differs from the message | 0 | PASS |
| C2 | R-team | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | R-team | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | R-team | hqc-3 | b: two runs, same log | same | PASS |
| C6 | R-team | hqc-3 | a: two runs, same log | same | PASS |
| C6 | R-team | hqc-3 | t: two runs, same log | same | PASS |
| C1 | R-team | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-team | hqc-3 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-team | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-team | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-team | hqc-3 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-team | hqc-3 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| C2 | R-team | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | R-team | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | R-team | hqc-5 | b: two runs, same log | same | PASS |
| C6 | R-team | hqc-5 | a: two runs, same log | same | PASS |
| C6 | R-team | hqc-5 | t: two runs, same log | same | PASS |
| C1 | R-team | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.1 K | R-team | hqc-5 | 0 of 256 wrong | 0 | PASS |
| 6.1 A1 | R-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A1 | R-team | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A2 | R-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A2 | R-team | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 6.1 A3 | R-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A3 | R-team | hqc-5 | a, b, c, other = (16256, 16256, 16256, 16256) | (16256, 16256, 16256, 16256) | PASS |
| 6.1 A4 | R-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 6.2 A4 | R-team | hqc-5 | a, b, c, other = (32512, 32512, 0, 0) | (32512, 32512, 0, 0) | PASS |
| 7.1 T | R-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 5.1 note | R-team | hqc-5 | 90 of 90 blocks equal | 90 | PASS |
| 5.1 zero | R-team | hqc-5 | 90 of 90 blocks equal | 90 | PASS |
| 5.3 | R-team | hqc-5 | 30 wrong, blocks 60..89 | (30, 60, 89, 0) | PASS |
| 5.3a | R-team | hqc-5 | 90 of 90 single blocks wrong | (90, 0) | PASS |
| 5.4 | R-team | hqc-5 | 0 wrong | 0 | PASS |
| 5.5 note | R-team | hqc-5 | 0 blocks differ from M | 0 | PASS |
| 5.5 zero | R-team | hqc-5 | 0 blocks differ from M | 0 | PASS |
| 5.6 | R-team | hqc-5 | code_decode returns the all-zero message | 1 | PASS |
| 5.7 [D] | R-team | hqc-5 | code_decode output differs from the message | 0 | PASS |
| C0 | V-O3 | all | runner reports AVX2 | yes | PASS |
| C3 | V-O3 | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | V-O3 | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | V-O3 | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-1 | b: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-1 | a: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-1 | t: two runs, same log | same | PASS |
| C1 | V-O3 | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-O3 | hqc-1 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-O3 | hqc-1 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-O3 | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-O3 | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-O3 | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-O3 | hqc-1 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-O3 | hqc-1 | the width defect shows in T | 2015744 | PASS |
| C2 | V-O3 | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | V-O3 | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-3 | b: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-3 | a: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-3 | t: two runs, same log | same | PASS |
| C1 | V-O3 | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-O3 | hqc-3 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-O3 | hqc-3 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-O3 | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-O3 | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-O3 | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-O3 | hqc-3 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-O3 | hqc-3 | the width defect shows in T | 2015744 | PASS |
| C2 | V-O3 | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | V-O3 | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-5 | b: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-5 | a: two runs, same log | same | PASS |
| C6 | V-O3 | hqc-5 | t: two runs, same log | same | PASS |
| C1 | V-O3 | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-O3 | hqc-5 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-O3 | hqc-5 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-O3 | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-O3 | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-O3 | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-O3 | hqc-5 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-O3 | hqc-5 | the width defect shows in T | 2015744 | PASS |
| C0 | V-O2 | all | runner reports AVX2 | yes | PASS |
| C3 | V-O2 | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| build | V-O2 | hqc-1 | compiles (assumed in section 1, not a written prediction) | build failed | FAIL |
| 7.3 | V-O2 | hqc-1 | K: 128 wrong, every output x OR 0x80 | not tested, no binary; cause not among version 1's void conditions | VOID |
| build | V-O2 | hqc-3 | compiles (assumed in section 1, not a written prediction) | build failed | FAIL |
| 7.3 | V-O2 | hqc-3 | K: 128 wrong, every output x OR 0x80 | not tested, no binary; cause not among version 1's void conditions | VOID |
| build | V-O2 | hqc-5 | compiles (assumed in section 1, not a written prediction) | build failed | FAIL |
| 7.3 | V-O2 | hqc-5 | K: 128 wrong, every output x OR 0x80 | not tested, no binary; cause not among version 1's void conditions | VOID |
| C0 | V-team | all | runner reports AVX2 | yes | PASS |
| C3 | V-team | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | V-team | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | V-team | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | V-team | hqc-1 | b: two runs, same log | same | PASS |
| C6 | V-team | hqc-1 | a: two runs, same log | same | PASS |
| C6 | V-team | hqc-1 | t: two runs, same log | same | PASS |
| C1 | V-team | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-team | hqc-1 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-team | hqc-1 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-team | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-team | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-team | hqc-1 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-team | hqc-1 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-team | hqc-1 | the width defect shows in T | 2015744 | PASS |
| C2 | V-team | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | V-team | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | V-team | hqc-3 | b: two runs, same log | same | PASS |
| C6 | V-team | hqc-3 | a: two runs, same log | same | PASS |
| C6 | V-team | hqc-3 | t: two runs, same log | same | PASS |
| C1 | V-team | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-team | hqc-3 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-team | hqc-3 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-team | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-team | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-team | hqc-3 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-team | hqc-3 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-team | hqc-3 | the width defect shows in T | 2015744 | PASS |
| C2 | V-team | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | V-team | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | V-team | hqc-5 | b: two runs, same log | same | PASS |
| C6 | V-team | hqc-5 | a: two runs, same log | same | PASS |
| C6 | V-team | hqc-5 | t: two runs, same log | same | PASS |
| C1 | V-team | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.2a | V-team | hqc-5 | K: 0 of 256 wrong | 0 | PASS |
| 7.2 | V-team | hqc-5 | T: 2015744 mismatches with M, 0 with the emulation | (2015744, 0) | PASS |
| 7.4 A1 | V-team | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A2 | V-team | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A3 | V-team | hqc-5 | 0 mismatches with M, 0 with the emulation | (0, 0) | PASS |
| 7.4 A4 | V-team | hqc-5 | 32512 mismatches with M, 0 with the emulation | (32512, 0) | PASS |
| C5 | V-team | hqc-5 | the width defect shows in T | 2015744 | PASS |
| C0 | P-O3 | all | runner reports AVX2 | yes | PASS |
| C3 | P-O3 | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | P-O3 | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | P-O3 | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-1 | b: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-1 | a: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-1 | t: two runs, same log | same | PASS |
| C1 | P-O3 | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O3 | hqc-1 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O3 | hqc-1 | 0 mismatches with M | 0 | PASS |
| C2 | P-O3 | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | P-O3 | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-3 | b: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-3 | a: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-3 | t: two runs, same log | same | PASS |
| C1 | P-O3 | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O3 | hqc-3 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O3 | hqc-3 | 0 mismatches with M | 0 | PASS |
| C2 | P-O3 | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | P-O3 | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-5 | b: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-5 | a: two runs, same log | same | PASS |
| C6 | P-O3 | hqc-5 | t: two runs, same log | same | PASS |
| C1 | P-O3 | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O3 | hqc-5 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O3 | hqc-5 | 0 mismatches with M | 0 | PASS |
| C0 | P-O2 | all | runner reports AVX2 | yes | PASS |
| C3 | P-O2 | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | P-O2 | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | P-O2 | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-1 | b: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-1 | a: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-1 | t: two runs, same log | same | PASS |
| C1 | P-O2 | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O2 | hqc-1 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O2 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O2 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O2 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O2 | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O2 | hqc-1 | 0 mismatches with M | 0 | PASS |
| C2 | P-O2 | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | P-O2 | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-3 | b: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-3 | a: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-3 | t: two runs, same log | same | PASS |
| C1 | P-O2 | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O2 | hqc-3 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O2 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O2 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O2 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O2 | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O2 | hqc-3 | 0 mismatches with M | 0 | PASS |
| C2 | P-O2 | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | P-O2 | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-5 | b: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-5 | a: two runs, same log | same | PASS |
| C6 | P-O2 | hqc-5 | t: two runs, same log | same | PASS |
| C1 | P-O2 | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-O2 | hqc-5 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-O2 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-O2 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-O2 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-O2 | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-O2 | hqc-5 | 0 mismatches with M | 0 | PASS |
| C0 | P-team | all | runner reports AVX2 | yes | PASS |
| C3 | P-team | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | P-team | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | P-team | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | P-team | hqc-1 | b: two runs, same log | same | PASS |
| C6 | P-team | hqc-1 | a: two runs, same log | same | PASS |
| C6 | P-team | hqc-1 | t: two runs, same log | same | PASS |
| C1 | P-team | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-team | hqc-1 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-team | hqc-1 | 0 mismatches with M | 0 | PASS |
| C2 | P-team | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | P-team | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | P-team | hqc-3 | b: two runs, same log | same | PASS |
| C6 | P-team | hqc-3 | a: two runs, same log | same | PASS |
| C6 | P-team | hqc-3 | t: two runs, same log | same | PASS |
| C1 | P-team | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-team | hqc-3 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-team | hqc-3 | 0 mismatches with M | 0 | PASS |
| C2 | P-team | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | P-team | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | P-team | hqc-5 | b: two runs, same log | same | PASS |
| C6 | P-team | hqc-5 | a: two runs, same log | same | PASS |
| C6 | P-team | hqc-5 | t: two runs, same log | same | PASS |
| C1 | P-team | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.5 K | P-team | hqc-5 | 0 of 256 wrong | 0 | PASS |
| 7.5 A1 | P-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A2 | P-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A3 | P-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 A4 | P-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| 7.5 T | P-team | hqc-5 | 0 mismatches with M | 0 | PASS |
| C0 | V-O2nw | all | runner reports AVX2 | yes | PASS |
| C3 | V-O2nw | all | GCC 13.3.x as gcc-13 | gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 | PASS |
| C2 | V-O2nw | hqc-1 | every file read matches F3 | matched | PASS |
| C6 | V-O2nw | hqc-1 | c1k: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-1 | b: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-1 | a: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-1 | t: two runs, same log | same | PASS |
| C1 | V-O2nw | hqc-1 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.3 extra (recorded) | V-O2nw | hqc-1 | outside version 1: -O2 without -Werror | (128, 256) | RECORDED |
| A1 extra (recorded) | V-O2nw | hqc-1 | outside version 1 | (32512, 32512) | RECORDED |
| A2 extra (recorded) | V-O2nw | hqc-1 | outside version 1 | (32512, 32512) | RECORDED |
| A3 extra (recorded) | V-O2nw | hqc-1 | outside version 1 | (32512, 32512) | RECORDED |
| A4 extra (recorded) | V-O2nw | hqc-1 | outside version 1 | (48768, 32512) | RECORDED |
| T extra (recorded) | V-O2nw | hqc-1 | outside version 1 | (7282688, 6274816) | RECORDED |
| C2 | V-O2nw | hqc-3 | every file read matches F3 | matched | PASS |
| C6 | V-O2nw | hqc-3 | c1k: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-3 | b: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-3 | a: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-3 | t: two runs, same log | same | PASS |
| C1 | V-O2nw | hqc-3 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.3 extra (recorded) | V-O2nw | hqc-3 | outside version 1: -O2 without -Werror | (128, 256) | RECORDED |
| A1 extra (recorded) | V-O2nw | hqc-3 | outside version 1 | (32512, 32512) | RECORDED |
| A2 extra (recorded) | V-O2nw | hqc-3 | outside version 1 | (32512, 32512) | RECORDED |
| A3 extra (recorded) | V-O2nw | hqc-3 | outside version 1 | (32512, 32512) | RECORDED |
| A4 extra (recorded) | V-O2nw | hqc-3 | outside version 1 | (48768, 32512) | RECORDED |
| T extra (recorded) | V-O2nw | hqc-3 | outside version 1 | (11444224, 10436352) | RECORDED |
| C2 | V-O2nw | hqc-5 | every file read matches F3 | matched | PASS |
| C6 | V-O2nw | hqc-5 | c1k: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-5 | b: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-5 | a: two runs, same log | same | PASS |
| C6 | V-O2nw | hqc-5 | t: two runs, same log | same | PASS |
| C1 | V-O2nw | hqc-5 | encoder = model, 256 bytes, distinct blocks | bad 0 | PASS |
| 7.3 extra (recorded) | V-O2nw | hqc-5 | outside version 1: -O2 without -Werror | (128, 256) | RECORDED |
| A1 extra (recorded) | V-O2nw | hqc-5 | outside version 1 | (32512, 32512) | RECORDED |
| A2 extra (recorded) | V-O2nw | hqc-5 | outside version 1 | (32512, 32512) | RECORDED |
| A3 extra (recorded) | V-O2nw | hqc-5 | outside version 1 | (32512, 32512) | RECORDED |
| A4 extra (recorded) | V-O2nw | hqc-5 | outside version 1 | (48768, 32512) | RECORDED |
| T extra (recorded) | V-O2nw | hqc-5 | outside version 1 | (11444224, 10436352) | RECORDED |
