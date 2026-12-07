# 3GPP conformance of the radio configurations (repository material)

Sources, read from the published documents (text extracted from the ETSI PDFs with `pdftotext`):
- ETSI TS 138 101-1 V17.5.0 (2022-05) = 3GPP TS 38.101-1 version 17.5.0 Release 17, "User Equipment (UE) radio transmission and reception; Part 1: Range 1 Standalone" — https://www.etsi.org/deliver/etsi_ts/138100_138199/13810101/17.05.00_60/ts_13810101v170500p.pdf
- ETSI TS 138 101-2 V17.5.0 (2022-04) = 3GPP TS 38.101-2 version 17.5.0 Release 17, "… Part 2: Range 2 Standalone" — https://www.etsi.org/deliver/etsi_ts/138100_138199/13810102/17.05.00_60/ts_13810102v170500p.pdf

## What the specifications define
| item | clause / table | content used here |
|---|---|---|
| frequency ranges | 38.101-1 clause 5.1, Table 5.1-1 | FR1 = 410 – 7125 MHz, FR2 = 24250 – 52600 MHz |
| FR1 operating bands | 38.101-1 clause 5.2, Table 5.2-1 | n28: UL 703–748 MHz, DL 758–803 MHz, FDD; n1: UL 1920–1980, DL 2110–2170 MHz, FDD; n40: 2300–2400 MHz, TDD; n41: 2496–2690 MHz, TDD; n78: 3300–3800 MHz, TDD |
| FR1 subcarrier spacings and resource blocks | 38.101-1 clause 5.3.2, Table 5.3.2-1 | only 15, 30 and 60 kHz; 15 kHz up to 50 MHz (270 RB), 30 kHz up to 100 MHz (273 RB), 60 kHz 10–100 MHz (135 RB); N_RB e.g. 30 MHz: 160 / 78 (15 / 30 kHz), 50 MHz: 270 / 133 / 65, 100 MHz: 273 / 135 (30 / 60 kHz) |
| FR1 channel bandwidth per band | 38.101-1 clause 5.3.5, Table 5.3.5-1 | n28: 15 kHz 5, 10, 15, 20, 30 MHz; 30 kHz 10, 15, 20, 30 MHz; no 60 kHz (20 and 30 MHz with Note 7 on the usable carrier positions). n1: 15, 30, 60 kHz up to 50 MHz (45 MHz optional). n41: 15 kHz 10–50 MHz, 30 and 60 kHz 10–100 MHz. n78: 15 kHz 10–50 MHz, 30 and 60 kHz 10–100 MHz |
| FR2 operating bands | 38.101-2 clause 5.2, Table 5.2-1 | n257: 26500–29500 MHz, TDD; n258: 24250–27500 MHz, TDD; n261: 27500–28350 MHz, TDD |
| FR2 subcarrier spacings and resource blocks | 38.101-2 clause 5.3.2, Table 5.3.2-1 | 60 kHz: 50 / 100 / 200 MHz = 66 / 132 / 264 RB; 120 kHz: 50 / 100 / 200 / 400 MHz = 32 / 66 / 132 / 264 RB |
| FR2 channel bandwidth per band | 38.101-2 clause 5.3.5, Table 5.3.5-1 | n257, n258, n261: 60 kHz 50, 100, 200 MHz; 120 kHz 50, 100, 200, 400 MHz (400 MHz optional) |

## The configurations of the submitted paper and of the campaigns C1–C7
| configuration | conformant? | reason |
|---|---|---|
| 0.7 GHz, 100 MHz, numerology 1 / 2 / 3 | no | the only band around 0.7 GHz with these frequencies is n28 (FDD), whose largest channel is 30 MHz; 60 kHz is not defined for n28 and 120 kHz (numerology 3) not for FR1; 700.0 MHz itself lies below the n28 uplink range |
| 2.1 GHz, 100 MHz, numerology 1 / 2 / 3 | no | n1 (FDD) has at most 50 MHz; 120 kHz is not defined for FR1 |
| 3.5 GHz, 100 MHz, numerology 1 / 2 | yes | n78 (TDD), 100 MHz with 30 or 60 kHz (273 / 135 RB) |
| 3.5 GHz, 100 MHz, numerology 3 | no | 120 kHz is not defined for FR1 |
Numerology 3 exists only in FR2. Of the nine grid cells two are conformant (n78 with 100 MHz at 30 and at 60 kHz). The reported experiments use conformant cells only: mobility (C2s, C2m), request-versus-delivered (C4) and cyclic traffic (C5) the 3.5 GHz / 100 MHz / numerology 2 cell, the closed-loop experiments and their capacity sweep n78 with 100 MHz at 30 kHz, the range sweep n78 at 30 kHz and n257 at 120 kHz (section 'Cells used for the reported results'). The grid itself, its range sweep (C7) and an earlier closed-loop series on 0.7 GHz at numerology 3 are archived material.

## Conformant configuration set (`work/ns3_runs/conformant.py`)
| id | band | duplex of the band | carrier used | channel bandwidth | subcarrier spacing (numerology) | N_RB 3GPP | N_RB simulator |
|---|---|---|---|---|---|---|---|
| n28-30-15 | n28 | FDD | 780 MHz (downlink range) | 30 MHz | 15 kHz (0) | 160 | 160 |
| n28-30-30 | n28 | FDD | 780 MHz | 30 MHz | 30 kHz (1) | 78 | 80 |
| n1-50-15 | n1 | FDD | 2140 MHz (downlink range) | 50 MHz | 15 kHz (0) | 270 | 266 |
| n1-50-30 | n1 | FDD | 2140 MHz | 50 MHz | 30 kHz (1) | 133 | 133 |
| n41-50-30 | n41 | TDD | 2600 MHz | 50 MHz | 30 kHz (1) | 133 | 133 |
| n78-50-15 | n78 | TDD | 3500 MHz | 50 MHz | 15 kHz (0) | 270 | 266 |
| n78-50-30 | n78 | TDD | 3500 MHz | 50 MHz | 30 kHz (1) | 133 | 133 |
| n78-100-30 | n78 | TDD | 3500 MHz | 100 MHz | 30 kHz (1) | 273 | 266 |
| n78-100-60 | n78 | TDD | 3500 MHz | 100 MHz | 60 kHz (2) | 135 | 133 |
| n257-100-120 | n257 | TDD | 28 GHz | 100 MHz | 120 kHz (3) | 66 | 66 |
| n257-200-120 | n257 | TDD | 28 GHz | 200 MHz | 120 kHz (3) | 132 | 133 |
| n257-200-60 | n257 | TDD | 28 GHz | 200 MHz | 60 kHz (2) | 264 | 266 |
The set contains the largest channel of the low and the mid band of the paper with both of their common subcarrier spacings, a TDD mid band at 50 MHz (n41), n78 with two bandwidths and three spacings (bandwidth effect at 30 kHz, numerology effect at 50 and at 100 MHz), and one FR2 band in which numerology 3 is defined.

## Where the simulator still deviates
- **Duplex.** The driver creates one bandwidth part and operates every band as an unpaired carrier in which each slot is flexible (downlink and uplink symbols in the same slot, 5G-LENA default pattern `F|F|…`). This is a TDD operation; for the TDD bands (n78, n257; also n40, n41, n79) only the slot pattern is idealised (no fixed DL/UL pattern, no guard period). For the FDD bands n28 and n1 it is a deviation: a real FDD cell has the channel bandwidth in each direction at the same time, so the simulated unpaired carrier has about half the resources of the paired band. 5G-LENA itself supports paired operation (two bandwidth parts with downlink-only and uplink-only patterns, example `cttc-nr-traffic-ngmn-mixed.cc`); the driver does not (one bandwidth part, bearers not mapped to bandwidth parts). TDD bands should therefore be preferred for any reported result; the n28 and n1 rows are to be read as "this bandwidth, unpaired".
- **Resource blocks.** The simulator takes N_RB = ⌊0.96 · bandwidth / (12 · subcarrier spacing)⌋ (fixed 4 % guard overhead) instead of Table 5.3.2-1; the difference is at most 7 RB (last two columns).
- **Carrier position.** One centre frequency per band; for n28 and n1 the downlink range is used for both directions.
- **Channel and antennas.** 3GPP TR 38.901 UMa, line of sight, at every carrier including 28 GHz; one 8 × 8 gNB panel with ideal direct-path beams, isotropic single-antenna UEs, UEs 10–50 m from the gNB — as in all other campaigns. The cell is one sector of one site: the panel faces one direction and there is no second panel or neighbour cell to hand over to, so the reported results place the UEs in the 120° sector in front of the panel where the placement matters (28 GHz, moving UEs); `METHOD.md` gives the placement of every campaign. No blockage, which matters most at 28 GHz. The urban-macro line-of-sight model stands for an outdoor campus cell with an elevated antenna (25 m) and devices at 10–50 m. At these distances every link below 6 GHz works at the highest modulation and coding scheme with a wide margin (uplink SINR of at least 40 dB in the traced run on n78, `sector_trace_summary.csv`), so the results below 6 GHz are set by scheduling and airtime and not by propagation; at 28 GHz the margin is small (uplink SINR from 22 dB, 99.99 % of the transport blocks at the highest scheme). An indoor-factory channel (TR 38.901, InF) was not simulated: by its definition it adds a few dB of path loss in line of sight and of the order of 10 dB or more behind clutter, with a clutter-dependent line-of-sight probability, which would leave the short-range results below 6 GHz unchanged and would lower what the 28 GHz cells carry, shorten the ranges of the range sweep and move the onset of the coverage case closer to the gNB.
- **Unchanged properties of the set-up** (see `mechanism.md`): every stream crosses the cell twice, a video frame is one datagram, RLC unacknowledged mode, TDMA proportional-fair scheduler.

## Cells used for the reported results
TDD cells only: n41-50-30, n78-100-30, n78-100-60, n257-100-120 and n257-200-120 in Table 1 of `RESULTS.md`; n78-100-60 for mobility, requested-versus-delivered and cyclic traffic; n78-100-30 and n257-200-120 for the range sweep; n78-100-30 for the closed-loop experiments (`artifacts/closedloop/`). The paired bands operated unpaired (n28, n1) appear only in `RESULTS_conformant.md`.
