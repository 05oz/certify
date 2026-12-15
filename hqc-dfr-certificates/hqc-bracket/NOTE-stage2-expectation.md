Date: 2026-12-03 22:41 UTC (filled in at commit). Position in the sequence: after step 10 for
HQC-3 on the laptop, before block_s3.py has been run in any mode. PREDICTIONS-bracket-v1.md is not edited;
P9 stays -191.8 (-192.4 to -191.3) and the result is judged against it.

What step 10 showed (laptop values): log2 P_G_lo = -192.855075, U_ds = -192.855075, U = -190.638727.

1. The whole bracket sits lower than predicted. P_G_lo is 0.555 below the P5 centre and U is 0.739 below the P6
   centre. P9 was placed 0.5 bits above the predicted P_G_lo and 1.9 below the predicted U. U_stage2 cannot be
   below P_G_lo, so P9's range now starts 0.455 above the lowest possible value.

2. The gap U - P_G_lo is 2.216 bits (predicted 2.4), or 0.130 bits for each of the 17 blocks that must be in G.
   U_ds equals P_G_lo to six places, so the complement programme loses nothing. U_stage2 - P_G_lo will be the
   block bound and nothing else.

3. How much of the gap third order leaves. The hashed P9 assumed 21 percent. A hand model made for this note
   gives 27 to 34 percent. The model treats the number of events G_k that hold as Poisson in the weight range
   that carries the failing blocks; the 27 percent figure is calibrated to reproduce the 0.130 bits. It is a
   hand estimate with normal tails, not a computation.
     21 percent: -192.39.   27 percent: -192.26.   34 percent: -192.10.

Expectation for P9 now: about -192.3, plausibly -192.6 to -191.9. That is the bottom edge of the hashed range.
A MISS below by up to 0.2 would not surprise me. Stop rule 4 cannot apply if the order holds.

Consequence: stage 2 decides HQC-3 from above if less than 38.6 percent of the gap is left (0.855 of 2.216
bits). The design gave that outcome 25 percent. I now put it at about two in three. If it happens, the row
"HQC-3: U < 2^-192" of design section 5 applies with the stage 2 U, and nothing is written before the review.

What would tell me the model is wrong: U_stage2 above -191.9 would mean the events G_k cluster much more than
independent events do. I would then want S3 reviewed before any text, although no stop rule fires. A value
within 0.05 of P_G_lo would be equally unexpected.

Not changed by step 10: the P1 and P2 misses for HQC-3 concern the message side and do not enter U or U_stage2.
