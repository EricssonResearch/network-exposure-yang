# Radio results on a 3GPP-conformant configuration set — paper-ready summary

Set-up: operating bands, channel bandwidths and subcarrier spacings as allowed by TS 38.101-1 / -2 (`conformance.md`); every band operated as one unpaired carrier with flexible slots; TDMA proportional-fair scheduler; UEs dropped 10–50 m all around the gNB, line of sight (the 28 GHz rows therefore depend on how many UEs fall behind the gNB's single antenna panel; `RESULTS.md` reports the 28 GHz cells with all UEs inside the sector in front of the panel). *Video mix*: the ten-stream mix of the grid (2 × 30 + 8 × 10 = 140 Mbit/s of video, one datagram per frame), 30 s, 3 seeds. *Largest carried load*: six UEs with equal rates on the ladder 0.5 … 30 Mbit/s (video) or 0.5 … 50 Mbit/s (constant bit rate, 1500-byte datagrams), 8 s, one seed; a load counts as carried when the mean goodput deficit is at most 0.05. Goodput and goodput deficit as defined in `RESULTS.md`.

## Table 1 — What the conformant configurations carry

| band, channel bandwidth, subcarrier spacing | video mix: goodput deficit | video mix: delivered [Mbit/s] | video mix: mean frame delay [ms] | largest carried load, video [Mbit/s] | largest carried load, constant bit rate [Mbit/s] |
|---|---|---|---|---|---|
| n28 (paired band, simulated unpaired), 30 MHz, 15 kHz | 1.00 | 0 | – | 30 (next step 45: 42 delivered) | 45 (next step 60: 49 delivered) |
| n28 (paired band, simulated unpaired), 30 MHz, 30 kHz | 1.00 | 0 | – | 30 (next step 45: 29 delivered) | 45 (next step 60: 46 delivered) |
| n1 (paired band, simulated unpaired), 50 MHz, 15 kHz | 0.99 | 1 | – | 60 (next step 90: 34 delivered) | 90 (next step 120: 52 delivered) |
| n1 (paired band, simulated unpaired), 50 MHz, 30 kHz | 1.00 | 0 | – | 60 (next step 90: 26 delivered) | 90 (next step 120: 53 delivered) |
| n78 (TDD), 50 MHz, 15 kHz | 0.99 | 1 | – | 60 (next step 90: 34 delivered) | 90 (next step 120: 52 delivered) |
| n78 (TDD), 50 MHz, 30 kHz | 1.00 | 0 | – | 60 (next step 90: 26 delivered) | 90 (next step 120: 53 delivered) |
| n78 (TDD), 100 MHz, 30 kHz | 0.34 (0.32–0.36) | 79 | 180 | 90 (next step 120: 80 delivered) | 180 (next step 240: 95 delivered) |
| n78 (TDD), 100 MHz, 60 kHz | 0.08 (0.07–0.08) | 124 | 123 | 120 (next step 150: 99 delivered) | 180 (next step 240: 101 delivered) |
| n257 (TDD), 100 MHz, 120 kHz | 0.18 (0.00–0.43) | 107 | 125 | 120 (next step 150: 108 delivered) | 120 (next step 150: 126 delivered) |
| n257 (TDD), 200 MHz, 120 kHz | 0.01 (0.00–0.11) | 138 | 8 | ≥ 180 | 240 (next step 300: 202 delivered) |
| n257 (TDD), 200 MHz, 60 kHz | 0.00 | 140 | 11 | 150 (next step 180: 129 delivered) | 240 (next step 300: 209 delivered) |
| n41 (TDD), 50 MHz, 30 kHz | 1.00 | 0 | – | 60 (next step 90: 26 delivered) | 90 (next step 120: 53 delivered) |

Note: the three seeds of the video mix differ by less than the rounding unless a range (minimum–maximum) is given; in FR1 the runs are close to deterministic (static UEs at the highest modulation), so the seeds show repeatability rather than a spread of radio conditions; no delay is given where almost no frame arrives; 'next step' is the first ladder rate that is not carried and what the cell then delivers.

**Figure 1** (`fig_ns3_conformant.pdf`) — Largest carried load of six UEs against the channel bandwidth; marker = subcarrier spacing, open symbols = 28 GHz (n257), filled = FR1 (30 MHz n28, 50 MHz n1, n41 and n78, 100 MHz n78); an arrow marks a configuration that carries the top of the ladder (capacity not reached).

## Reading
1. **The channel bandwidth decides what is carried.** With constant-bit-rate streams six UEs carry 45 / 90 / 180 Mbit/s at 30 / 50 / 100 MHz in FR1, whatever the subcarrier spacing and the band (n1, n41 and n78 at 50 MHz give the same values), and 120 / 240 Mbit/s at 100 / 200 MHz at 28 GHz with the UEs all around the gNB (this table), 180 / at least 300 Mbit/s with all UEs inside the sector in front of the gNB's antenna panel: the 28 GHz values depend on the placement of the UEs, the FR1 values do not (`RESULTS.md`, note of Table 1).
2. **The subcarrier spacing acts mainly on the delay.** At the carried load the mean delay of constant-bit-rate streams falls from 14 ms (15 kHz) to 7 ms (30 kHz), 4 ms (60 kHz) and 2 ms (120 kHz); for video it is 11–23 ms without a clear order, because it also depends on how close the carried ladder step is to the limit.
3. **For frame-sized bursts the spacing adds a correction to the carried load.** Video (one datagram per frame) carries less than constant bit rate — 30 / 60 / 90–120 / 150–≥180 Mbit/s at 30 / 50 / 100 / 200 MHz — and a larger spacing gains one ladder step at 100 MHz (90 → 120 Mbit/s from 30 to 60 kHz) and at 200 MHz (150 → at least 180 Mbit/s from 60 to 120 kHz), none at 30 and 50 MHz; this is the grant mechanism described in `mechanism.md`.
4. **The paper's 140 Mbit/s video mix is carried at 28 GHz.** With all UEs inside the sector in front of the antenna panel both 28 GHz cells carry it in all ten UE drops (deficit 0.00; mean frame delay 9 ms with 100 MHz, 6 ms with 200 MHz); with the UEs all around the gNB the 200 MHz cell carries it in nine of ten drops and the 100 MHz cell in four of ten, according to how many UEs fall behind the panel. With n78 at 100 MHz the deficit is 0.34 (30 kHz) and 0.08 (60 kHz), as in the grid; with 30 or 50 MHz the mix is far beyond the cell (0.99–1.00).
5. **Offering more than the carried load lowers the delivered rate, also without fragmentation.** At n78 / 100 MHz / 60 kHz, 180 Mbit/s offered are delivered in full, 210 give 137 and 240 give 94 Mbit/s with 1400-byte datagrams that are not fragmented (101 Mbit/s with the 1500-byte datagrams of the ladder, which are two fragments); at 50 MHz, 120 offered give 49. The cause is the double hop on one carrier: the uplink is granted first and its share grows with the offered load, the downlink to the observer gets the rest.

Statement that the conformant set supports: "the channel bandwidth sets what the cell carries; the subcarrier spacing sets the delay and, for frame-sized bursts, a correction of one ladder step". "The numerology is the dominant parameter" is supported only for the non-conformant 100 MHz grid.

## Use of this set
The reported results are based on the TDD cells of this set: Table 1 and the range sweep in `RESULTS.md`, the closed-loop experiments in `artifacts/closedloop/RESULTS.md` (n78, 100 MHz, 30 kHz) and the capacity calibration for the recommender study (`capacity_calibration.csv`). Mobility, requested-versus-delivered and cyclic traffic were already run on n78 at 100 MHz and 60 kHz. The rows for n28 and n1 (paired bands operated unpaired), n78 at 50 MHz and n257 at 60 kHz are additional points of the same kind.
