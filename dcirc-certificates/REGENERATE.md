# Proofs of Part T that are not in this repository

The stand-alone record of Part T, [doi:10.5281/zenodo.25034804](https://doi.org/10.5281/zenodo.25034804), holds 123 LRAT proofs. This folder
holds 105 of them. The 18 below (217,465,357 bytes together) are in the record only, in its zip file, under
`tesseract-dcirc-v1.0/proofs/`. `SHA256SUMS` lists them with the record's other files, so until they are added, check the rest with

    shasum -a 256 -c --ignore-missing SHA256SUMS      # or: sha256sum -c --ignore-missing SHA256SUMS

and run only `bb108_Z.manifest.json` and `bb108_X.manifest.json`, whose proofs are all here. To add them, download
the zip from the record, check its SHA-256 against the record's description, and copy the 18 files below from its
`tesseract-dcirc-v1.0/proofs/` folder into `proofs/` here; then `shasum -a 256 -c SHA256SUMS` checks every file, and all six manifests can
be run.

These 18 proofs were regenerated in November 2026 from the same formulas with CaDiCaL 3.0.1 and the proof trimmer
(`lrat_trim.cpp`, the author's own, from the staged version; not part of the record);
`README.md` (section "Checks made, and checks not made") says how they compare with the proofs first produced. The
checker replays the shipped files; nothing needs to be regenerated.

| file | bytes | SHA-256 |
|---|---|---|
| `proofs/bb72_X_w5_k0.lrat.gz` | 10945072 | `555f36f13dc1248a52a6438d9a59aa79cb011a770b6bb27b8adbaba07ef2f9ac` |
| `proofs/bb72_X_w5_k1.lrat.gz` | 10677907 | `a144c19e766b5b9533e504fdb161762124201ba1d2e2d4ce34432dd037f1c5bb` |
| `proofs/bb72_X_w5_k2.lrat.gz` | 7010457 | `9579ad614a495ec8403cb1e5365717db4d24c597c20caa503d326c8a4ffca6dc` |
| `proofs/bb72_X_w5_k3.lrat.gz` | 17554152 | `2b05f18cdb8f08496c8b88bd2229b4036587b7929656d3ba4864e49a161f09f9` |
| `proofs/bb72_X_w5_k4.lrat.gz` | 8967221 | `d333f04b3b8b2a383f698ba5225a766cc1e46af1c55887f180d9b5efb79c63f5` |
| `proofs/bb72_X_w5_k7.lrat.gz` | 1300412 | `5a82d30b35e31c993778acc433162fc1623f0df75eca84a939f1c0511a49c361` |
| `proofs/bb72_Z_w5_k0.lrat.gz` | 10059583 | `a2693c3ba5c4f35cc8600479c1c858af18e98846e2778c51343515cc36710944` |
| `proofs/bb72_Z_w5_k1.lrat.gz` | 5978181 | `0372dc5eb412f54e9ac63ac8dddf592c9561b77ef79b1653b37474aa84934ac5` |
| `proofs/bb72_Z_w5_k2.lrat.gz` | 18548878 | `405e448d2025ad7c279ef710e1e6590eab6271485356ffabe2a5f41e99576115` |
| `proofs/bb72_Z_w5_k3.lrat.gz` | 2077535 | `0b23cd8e6872f625d4cbcac7f5dda5be07d4eb949e8578eea77ee76a56160985` |
| `proofs/bb72_Z_w5_k4.lrat.gz` | 13702219 | `b8d212cd0a580d68e517ec1a597848715502c5e6cd28fd69773881e81459623e` |
| `proofs/bb72_Z_w5_k9.lrat.gz` | 7591591 | `0478aca6f1d85e4845213047fd22720e4f2aa6f57342f183182087da0c5a2064` |
| `proofs/proj_bb90_X_w7_blk_k0.lrat.gz` | 37417099 | `3076394e2529911321c6ffdb078a3d5717d93c2777ca3851e6481b0f0d95d10e` |
| `proofs/proj_bb90_X_w7_blk_k1.lrat.gz` | 11243914 | `a718eb39d449bf4d2dae7d759d83797b64068c8dc833c4bb6a2b53b5930d0371` |
| `proofs/proj_bb90_X_w7_blk_k2.lrat.gz` | 2212161 | `c97ae1fc62fb750c9a10462218eddfbbc475968a0cbf80d016e2bf0fd3fb29ba` |
| `proofs/proj_bb90_Z_w7_blk_k0.lrat.gz` | 38328310 | `7120b2405882973ad95306be4e77abd0b4515f070d32a5cc90731642946e0d84` |
| `proofs/proj_bb90_Z_w7_blk_k1.lrat.gz` | 10382185 | `96848f26f3ef8e744fc7ec6b19225598c3bbd4cbbb20e79696980b8a2b591de3` |
| `proofs/proj_bb90_Z_w7_blk_k2.lrat.gz` | 3468480 | `9a3fbe43f5b78d2f5de8540c03fa86983b4c69aa2f5929fa02dd949caef1e118` |
