# Why the carried load rises with the numerology at a fixed 100 MHz — mechanism (repository material)

Probe: the grid configuration (3.5 GHz, 100 MHz, ten video UEs → one observer, 2 × 30 + 8 × 10 = 140 Mbit/s, TDMA-PF, seed 0) at numerology 1, 2 and 3 with the simulator's MAC, PHY, RLC and PDCP traces, 7 s of traffic evaluated from 4 to 10 s (`work/ns3_runs/mechanism/`, `analyze_traces.py`, `mechanism_summary.csv`).

1. **The radio rate does not depend on the numerology.** One OFDM symbol carries 2011 / 1006 / 499 bytes at numerology 1 / 2 / 3, all transport blocks use the highest modulation and coding scheme, none is received in error and there are no HARQ retransmissions: about 386 Mbit/s if the twelve data symbols of every slot went one way.
2. **Every stream crosses the cell twice** (camera uplink, observer downlink on the same carrier), so 140 Mbit/s of video need 280 of those 386 Mbit/s.
3. **The uplink is served completely but with over-sized grants.** All 122.6 MB offered in the uplink arrive at the gNB at every numerology, yet the uplink transport blocks add up to 253 / 228 / 216 Mbit/s. After each 62.5 kB video frame a 30 Mbit/s UE is granted about four full slots more than it needs (excess 98 / 44 / 23 kB per frame = 4.1 / 3.6 / 3.9 slots of 24.1 / 12.1 / 6.0 kB), which is what buffer-status reports that lag the grants already issued produce. The excess is a fixed number of slots, so its cost in symbols is proportional to the slot duration: four times larger at numerology 1 than at numerology 3.
4. **The downlink gets what is left.** The slots are full at numerology 1 and 2 (11.9 of 12 data symbols used, 11.5 at numerology 3); the observer's downlink receives 128 / 154 / 150 Mbit/s of transport blocks, and its RLC queue at the gNB (unacknowledged mode, 2 MB) delivers 80.0 / 112.1 / 122.5 MB of the 122.5 MB handed to it.
5. **Frames amplify the loss.** A video frame is one datagram of up to 43 fragments that counts only if complete, so the missing downlink bytes appear as lost frames and a goodput of 80 / 124 / 140 Mbit/s. The "numerology effect" of the grid is therefore the share of uplink symbols wasted by the scheduler's grant logic under bursty frames on a double-hop carrier — a property of this set-up, not of the physical layer.

**Measured and inferred.** Measured in the traces: bytes per symbol, modulation and coding scheme, block errors and retransmissions (point 1); uplink and downlink transport-block volumes, symbols used per slot, the per-UE grant volumes and the excess per frame (points 3, 4); the bytes entering and leaving the observer's downlink RLC queue (point 4); the goodput (point 5). Inferred, not traced in the scheduler code: that the excess grants are caused by buffer-status reports that do not account for grants already issued. The inference rests on the excess being a constant number of slots per frame burst at all three numerologies.

| per second of traffic | numerology 1 | numerology 2 | numerology 3 |
|---|---|---|---|
| bytes per OFDM symbol (MCS 28) | 2011 | 1006 | 499 |
| uplink transport blocks [Mbit/s] (payload 140) | 253 | 228 | 216 |
| uplink grant to a 30 Mbit/s UE [Mbit/s] | 77 | 51 | 41 |
| data symbols used per slot, uplink + downlink (of 12) | 7.9 + 4.0 | 7.1 + 4.8 | 6.8 + 4.7 |
| downlink transport blocks to the observer [Mbit/s] | 128 | 154 | 150 |
| downlink bytes delivered of 122.5 MB | 80.0 | 112.1 | 122.5 |
| transport blocks in error, HARQ retransmissions | 0 | 0 | 0 |

**Check without fragmentation** (`unfragmented_check.csv`, constant-bit-rate streams of six UEs at n78 / 100 MHz / 60 kHz): with 1400-byte datagrams, which are single IP packets, 180 Mbit/s offered are delivered in full, 210 Mbit/s give 137 and 240 Mbit/s give 94 Mbit/s (101 Mbit/s with 1500-byte datagrams, i.e. two fragments). The fall of the delivered rate beyond the carried load therefore does not come from fragmentation; it follows from points 2–4: on a carrier that every stream crosses twice, the uplink share of the symbols grows with the offered load and the downlink share shrinks.

## Uplink and downlink airtime of a stream inside one cell
A stream from a camera UE to the observer UE of the same cell is transmitted twice on the carrier, on the uplink and on the downlink. Measured in the traced runs (transport blocks of the 5G-LENA `RxPacketTrace`):
- 100 MHz, ten video streams of 140 Mbit/s in total, 30 / 60 / 120 kHz (probe runs above): uplink transport blocks of 253 / 228 / 216 Mbit/s on 7.9 / 7.1 / 6.8 of the 12 data symbols of a slot, downlink transport blocks of 128 / 154 / 150 Mbit/s on 4.0 / 4.8 / 4.7 symbols; all at the highest modulation and coding scheme, 2011 / 1006 / 499 bytes per symbol in both directions.
- n78 / 100 MHz / 60 kHz with the UEs inside the sector, 140 Mbit/s offered and 124 delivered (`sector_trace_summary.csv`): the uplink occupies 50 % and the downlink 34 % of all OFDM symbols.
- n257 / 200 MHz / 120 kHz, five streams of 15 Mbit/s, all delivered: uplink 17 %, downlink 9 % of the symbols.
A capacity value of the cell for such streams (180 Mbit/s of constant-bit-rate traffic and 90 to 150 Mbit/s of video on 100 MHz) therefore counts every Mbit/s twice in airtime and is specific to this traffic pattern; it is not the capacity of the cell for streams that leave the cell on the uplink only. The uplink-only capacity was not measured: the driver does not deliver UDP flows from a UE to the server behind the gNB.

