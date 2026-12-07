# Soft PLC in the loop over the simulated 5G cell — results of the feasibility pilot

Side track; nothing here is in the manuscript. Method, software and licences: `METHOD.md`. Data: `data/`
(`runs.csv` one row per run, `conditions.csv`, `recovery.csv`, `ns3_delay_stats.csv`, `cosim.csv`, `frame_sizes.csv`,
`emulator_error.csv`). Raw logs of every run: `runs/<condition>/drop<k>/`.

**Data set of this file:** timed measurements of 2026-11-15, 19:24–21:09, in six measurement windows on an otherwise idle machine: 108 runs of 24 s, 36 conditions × 3 (device drops 0, 1, 2 of the radio simulation; for the loopback three repetitions); 1-minute load average before and after each accepted run 0.18–1.49; 8 further runs were rejected (a value above 1.5) and repeated. A second data set of 36 functional runs (drop 0) made at a load average of 4.7–6.8 is in `runs_trial_data/` and is used only where stated.

## 1. What ran

- **Controller:** OpenPLC Runtime v3 with an IEC 61131-3 Structured Text program (cyclic task of 1, 2, 4 or 8 ms): position
  control of one axis with velocity feedforward, position gain 50 1/s, a motion program of period 2 s (100 mm strokes, peak
  0.25 m/s), an axis state machine with a following-error supervision of 5 mm and automatic restart.
- **Protocol:** EtherNet/IP, one Class 1 I/O connection (cyclic UDP datagrams both ways at the PLC cycle, connection
  timeout 4 RPIs unless stated; session and Forward Open over TCP). Scanner: EIPScanner, attached to the PLC's process
  image by a hardware layer written for the pilot. Adapter: OpENer. PROFINET could not be run here (raw Ethernet frames
  need root); how the timing and watchdog semantics relate is in `METHOD.md`, section 2.
- **Drive and axis:** a model (speed loop 2 ms, acceleration limit 20 m/s²) running as the application of the adapter.
- **Link:** a user-space emulator that gives every datagram the delay, or the loss, recorded for the cyclic packet of
  the same cycle and direction in the radio simulation (ns-3 3.45 / 5G-LENA, copy of the project's driver with
  per-packet output). Controller on the observer UE, drive on its own UE; O→T = setpoints, T→O = actual values.
- Clock synchronisation over 5G is out of scope.

**Check that the replay is legitimate.** UDP payload of the PLC's datagrams seen at the emulator, all runs: O→T
40 bytes, T→O 40 bytes; simulated frame size 40 bytes in both directions, so no re-simulation was needed.
Mean production interval of the scanner in the loopback runs: 1.000 /
2.000 / 4.000 /
8.001 (8.000–8.004) ms for the 1 / 2 / 4 / 8 ms cycle; of the adapter
1.004 (1.000–1.006) / 2.000 /
4.000 / 8.000 (8.000–8.001) ms.
**Emulator timing error** (instant the datagram was handed on − arrival − recorded delay), 108 runs,
1864291 datagrams: median 41.1 µs (mean of the runs), largest 99th percentile of a run
100 µs, largest share above 250 µs in a run 0.167 %, largest single value
15033 µs. The largest values are stalls of the whole machine, not of the emulator: in the two runs with
an emulator error above 4 ms (12 and 15 ms) the PLC task was late by the same amount in the same run
(`runs.csv`, columns `emu_err_max_us`, `plc_cycle_dev_max_ms`); one of them caused the single connection timeout of
the run A_flex_c1_m16 (timeout 16 ms).

## 2. Baseline: timing noise of the soft PLC, the stacks and the emulator on this machine

**Table 1** — Loopback runs: the same chain with the emulator adding no delay

| condition | cycle [ms] | timeout [RPIs] | n | PLC cycle deviation p99 [ms] | max [ms] | O→T production deviation p99 [ms] | max [ms] | T→O production deviation p99 [ms] | max [ms] | O→T latency median [ms] | max [ms] | T→O latency median [ms] | max [ms] | largest setpoint gap at the drive [cycles] | largest actual-value gap at the PLC [cycles] | connection timeouts | loop age, median [ms] | following error RMS [mm] | max [mm] | emulator error p99 [µs] | max [µs] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline_c1 | 1 | 4 | 3 | 0.056 (0.047–0.062) | 0.71 (0.19–1.16) | 0.071 (0.068–0.075) | 0.34 (0.17–0.65) | 0.119 (0.106–0.126) | 0.85 (0.43–1.07) | 0.224 (0.213–0.236) | 0.57 (0.54–0.62) | 0.238 (0.220–0.254) | 0.49 (0.45–0.53) | 1.46 (1.28–1.68) | 1.89 (1.33–2.22) | 0 | 1 (1–2) | 0.10 (0.07–0.14) | 0.27 (0.20–0.33) | 55 (54–56) | 232 (184–269) |
| baseline_c2 | 2 | 4 | 3 | 0.066 (0.057–0.077) | 0.18 (0.16–0.21) | 0.069 (0.066–0.072) | 0.21 (0.11–0.29) | 0.627 (0.122–0.903) | 1.07 (0.99–1.12) | 0.246 (0.241–0.257) | 0.49 (0.42–0.56) | 0.244 (0.230–0.265) | 0.56 (0.45–0.61) | 1.14 (1.12–1.18) | 1.44 (1.20–1.60) | 0 | 3 (2–4) | 0.19 (0.17–0.22) | 0.47 (0.37–0.56) | 63 (56–73) | 259 (186–402) |
| baseline_c4 | 4 | 4 | 3 | 0.066 (0.057–0.081) | 0.44 (0.19–0.90) | 0.078 (0.068–0.095) | 0.57 (0.23–1.24) | 0.379 (0.189–0.701) | 1.20 (0.74–1.86) | 0.251 (0.237–0.261) | 1.20 (0.48–2.62) | 0.270 (0.269–0.271) | 0.54 (0.44–0.72) | 1.34 (1.09–1.61) | 1.13 (1.08–1.20) | 0 | 8 | 0.20 (0.15–0.27) | 0.47 (0.40–0.52) | 64 (56–75) | 214 (151–328) |
| baseline_c4_kv100 | 4 | 4 | 3 | 0.060 (0.052–0.067) | 0.15 (0.13–0.19) | 0.068 (0.060–0.079) | 0.19 (0.14–0.29) | 0.469 (0.170–1.057) | 1.35 (1.12–1.81) | 0.267 (0.257–0.274) | 0.48 (0.42–0.57) | 0.262 (0.257–0.269) | 0.54 (0.42–0.73) | 1.06 (1.06–1.07) | 1.16 (1.08–1.30) | 0 | 7 (4–8) | 0.26 (0.12–0.50) | 0.55 (0.27–1.06) | 69 (58–76) | 233 (208–251) |
| baseline_c8 | 8 | 4 | 3 | 0.070 (0.058–0.081) | 2.71 (0.10–7.85) | 0.083 (0.080–0.089) | 3.73 (0.12–10.95) | 1.032 (0.994–1.080) | 4.73 (1.07–11.87) | 0.221 (0.199–0.233) | 0.54 (0.33–0.91) | 0.262 (0.253–0.268) | 0.59 (0.42–0.75) | 1.48 (1.02–2.35) | 1.58 (1.13–2.46) | 0 | 16 | 0.62 (0.48–0.77) | 1.71 (1.15–2.50) | 66 (59–79) | 135 (80–186) |

Reading. The set-up's own noise against what the link adds: one-way latency through both stacks and the emulator
0.25 (0.24–0.26) / 0.27 ms (O→T / T→O, median, 4 ms cycle)
against 2.4–6.3 ms in the records (medians); largest gap between consecutive actual-value datagrams at the PLC
1.89 (1.33–2.22) / 1.44 (1.20–1.60) /
1.13 (1.08–1.20) / 1.58 (1.13–2.46) cycles at 1 / 2 / 4 / 8 ms
(the connection times out at 4); connection timeouts 0 /
0 / 0 / 0;
following error 0.20 (0.15–0.27) mm RMS at 4 ms. The adapter stack produces on a 1 ms timer tick (T→O
production deviation up to about one tick at every cycle time) and neither process has real-time priority, so the
margin shrinks with the cycle: at 1 ms the machine's own largest gap is about half of the timeout (the 2.46 cycles of
one repetition at 8 ms are one PLC cycle that was 7.8 ms late). **In the functional
runs made while other jobs loaded the machine (second data set, `runs_trial_data/`), the loopback run had 17
connection timeouts at 1 ms and 1 at 2 ms in 24 s, none at 4 and 8 ms. Results at 1 ms therefore hold for an idle
machine only; 4 and 8 ms do not depend on the load.** The baseline following error differs between repetitions because
the phase between the PLC task and the two cyclic productions is arbitrary at every start (loop age 1 to 2 cycles).
The latency through the idle machine (0.2–0.3 ms) is higher than under load (0.05–0.10 ms); a likely cause, not
verified, is that the processor is in its power-saving states between the datagrams (governor `powersave`).

## 3. Conditions

**Table 2** — The conditions with what the record of the radio simulation says (T→O direction, the one that carries
the load of the controller UE) and what the PLC, the stacks and the axis did. Takeaway: a cyclic connection is not
lost because frames are later than the cycle but because the gap between two consecutive frames exceeds the
watchdog; in the paper's cell and with a watchdog of 4 cycles this happens at the 1 and 2 ms cycle and not at 4 and
8 ms (4 ms is at the limit: largest gaps of 3.3–4.3 cycles), and with the prioritised bearers of the QoS-in-gNB
mechanism it does not happen at 2 ms either.

| condition | cycle [ms] | timeout [RPIs] | n | T→O delay in the record, median / max [ms] | T→O frames later than the cycle [%] | largest T→O gap in the record [cycles] | measured latency O→T / T→O, median [ms] | loop age, median [ms] | PLC cycles without new input [%] | following error RMS [mm] | max [mm] | connection timeouts measured | predicted from the record | predicted for a watchdog of 3 cycles | following-error trips | axis in operation [%] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline_c1 | 1 | 4 | 3 | – / – | – | – | 0.22 (0.21–0.24) / 0.24 (0.22–0.25) | 1 (1–2) | 1 | 0.10 (0.07–0.14) | 0.27 (0.20–0.33) | 0 | – | – | 0 | 100 |
| baseline_c2 | 2 | 4 | 3 | – / – | – | – | 0.25 (0.24–0.26) / 0.24 (0.23–0.27) | 3 (2–4) | 1 (0–3) | 0.19 (0.17–0.22) | 0.47 (0.37–0.56) | 0 | – | – | 0 | 100 |
| baseline_c4 | 4 | 4 | 3 | – / – | – | – | 0.25 (0.24–0.26) / 0.27 | 8 | 0 | 0.20 (0.15–0.27) | 0.47 (0.40–0.52) | 0 | – | – | 0 | 100 |
| baseline_c8 | 8 | 4 | 3 | – / – | – | – | 0.22 (0.20–0.23) / 0.26 (0.25–0.27) | 16 | 4 (0–13) | 0.62 (0.48–0.77) | 1.71 (1.15–2.50) | 0 | – | – | 0 | 100 |
| A_flex_c1 | 1 | 4 | 3 | 3.92 / 11.2 (11.0–11.3) | 100 | 9.8 (9.7–9.9) | 2.15 (2.14–2.17) / 3.41 (3.24–3.60) | 12 (11–13) | 62 (60–63) | – | – | 128 (126–129) | 106 (105–106) | 108 (107–108) | 0 | 0 (0–1) |
| A_flex_c2 | 2 | 4 | 3 | 4.65 / 11.2 (11.0–11.3) | 100 | 4.9 (4.8–4.9) | 3.13 (3.12–3.14) / 4.81 (4.77–4.84) | 12 | 32 (31–32) | 0.83 (0.80–0.85) | 2.01 (1.91–2.10) | 18 (14–20) | 21 (20–21) | 76 (74–80) | 0 | 70 (65–77) |
| A_flex_c4 | 4 | 4 | 3 | 4.68 (4.58–4.76) / 17.7 (15.0–19.3) | 63 (61–64) | 3.8 (3.3–4.3) | 3.12 (3.12–3.13) / 4.92 (4.89–4.95) | 16 | 32 (31–33) | 1.07 (1.06–1.10) | 4.20 (3.39–5.06) | 0 | 0 (0–1) | 6 (5–6) | 0 | 100 |
| A_flex_c8 | 8 | 4 | 3 | 4.95 (4.94–4.97) / 20.6 (20.0–21.6) | 18 (17–18) | 3.2 (3.1–3.3) | 3.13 (3.11–3.13) / 5.19 (5.18–5.20) | 24 | 29 (27–32) | 1.70 (1.66–1.76) | 8.46 (7.71–9.29) | 0 | 0 | 3 (1–5) | 3 (2–5) | 93 (89–96) |
| B_tdd_c1 | 1 | 4 | 3 | 3.17 (3.15–3.17) / 11.2 (11.2–11.3) | 100 | 10.1 | 2.16 (2.15–2.17) / 3.30 (3.26–3.33) | 9 (8–9) | 57 (55–59) | – | – | 117 (114–122) | 102 (102–103) | 108 (107–109) | 0 | 3 (2–4) |
| B_tdd_c2 | 2 | 4 | 3 | 3.61 (3.58–3.64) / 11.5 (11.4–11.6) | 89 (88–91) | 4.9 (4.8–5.0) | 3.14 (3.13–3.15) / 3.77 (3.75–3.79) | 11 (10–12) | 31 (29–34) | 0.75 (0.75–0.76) | 2.03 (1.94–2.14) | 2 (1–4) | 6 (6–7) | 69 (67–74) | 0 | 96 (93–98) |
| B_tdd_c4 | 4 | 4 | 3 | 3.90 (3.76–4.08) / 13.5 (11.7–15.6) | 49 (48–51) | 3.4 (3.1–3.8) | 3.18 (3.17–3.19) / 4.12 (3.98–4.26) | 13 (12–16) | 22 (14–27) | 0.99 (0.94–1.06) | 3.37 (3.24–3.62) | 0 | 0 | 5 (2–10) | 0 | 100 |
| B_tdd_c8 | 8 | 4 | 3 | 4.43 (4.35–4.58) / 15.5 (14.1–17.1) | 11 (11–12) | 2.5 (2.3–2.6) | 3.19 (3.18–3.22) / 4.67 (4.61–4.74) | 19 (16–24) | 16 (12–25) | 1.47 (1.30–1.57) | 6.25 (4.88–7.49) | 0 | 0 | 0 | 0 (0–1) | 99 (98–100) |
| C_v140_def_c4 | 4 | 4 | 3 | 5.34 (5.33–5.35) / 10.7 (10.6–10.8) | 94 (93–94) | 2.5 (2.5–2.6) | 3.15 (3.14–3.15) / 5.56 (5.55–5.56) | 13 (12–16) | 14 (11–17) | 1.07 | 2.97 (2.89–3.07) | 0 | 0 | 0 | 0 | 100 |
| C_v140_prio_c4 | 4 | 4 | 3 | 3.53 / 3.8 | 0 | 1.2 | 3.16 (3.15–3.17) / 3.69 (3.69–3.70) | 12 | 13 (0–21) | 0.77 (0.75–0.79) | 1.66 (1.43–1.86) | 0 | 0 | 0 | 0 | 100 |
| C_v220_def_c2 | 2 | 4 | 3 | 5.60 / 15.2 (14.3–15.8) | 99 | 7.0 (6.7–7.4) | 3.10 (3.09–3.13) / 5.66 (5.60–5.69) | 12 | 35 (34–36) | 0.99 (0.94–1.05) | 2.61 (2.20–2.86) | 27 (25–29) | 34 (32–36) | 87 (84–90) | 0 | 62 (60–66) |
| C_v220_def_c4 | 4 | 4 | 3 | 6.08 (6.06–6.10) / 14.9 (12.6–16.1) | 96 (96–97) | 3.5 (3.4–3.6) | 3.14 (3.14–3.15) / 6.27 (6.21–6.32) | 16 | 17 (14–19) | 1.24 (1.23–1.25) | 4.03 (3.74–4.37) | 0 | 0 | 7 (3–10) | 0 | 100 |
| C_v220_def_c8 | 8 | 4 | 3 | 6.10 / 15.9 (15.3–16.4) | 19 (17–20) | 2.4 (2.3–2.5) | 3.15 (3.14–3.16) / 6.35 (6.32–6.38) | 21 (16–24) | 5 (4–6) | 1.56 (1.52–1.59) | 5.67 (4.83–6.53) | 0 | 0 | 0 | 0 | 100 |
| C_v220_prio_c2 | 2 | 4 | 3 | 3.58 / 3.8 | 80 | 2.0 | 3.11 (3.09–3.13) / 3.72 (3.71–3.73) | 9 (8–10) | 20 (20–22) | 0.62 (0.61–0.63) | 1.26 (1.26–1.28) | 0 | 0 | 0 | 0 | 100 |
| C_v220_prio_c4 | 4 | 4 | 3 | 3.58 / 3.8 | 0 | 1.2 | 3.14 (3.13–3.15) / 3.74 (3.73–3.76) | 12 | 2 (0–7) | 0.66 (0.64–0.68) | 1.46 (1.28–1.73) | 0 | 0 | 0 | 0 | 100 |
| C_v220_prio_c8 | 8 | 4 | 3 | 3.58 / 3.8 | 0 | 1.1 | 3.15 (3.14–3.16) / 3.74 | 19 (16–24) | 13 (0–40) | 1.12 (0.70–1.43) | 2.50 (1.39–3.38) | 0 | 0 | 0 | 0 | 100 |
| D_load_def_c4 | 4 | 4 | 3 | 5.01 (4.89–5.08) / 11.1 (10.1–12.1) | 81 | 2.5 (2.2–2.8) | 3.14 (3.13–3.15) / 5.16 (5.12–5.18) | 16 | 17 (15–20) | 1.04 (1.00–1.06) | 2.97 (2.83–3.24) | 0 | 0 | 0 | 0 | 100 |
| D_load_prio_c4 | 4 | 4 | 3 | 3.48 (3.48–3.49) / 3.8 | 0 | 1.3 (1.2–1.3) | 3.16 (3.14–3.18) / 3.70 (3.70–3.71) | 12 | 7 (0–20) | 0.78 (0.65–0.89) | 1.65 (1.54–1.72) | 0 | 0 | 0 | 0 | 100 |
| D_same_def_c4 | 4 | 4 | 3 | 6.17 (6.10–6.31) / 690.7 (690.1–691.9) | 96 | 3.8 (3.7–3.9) | 3.14 (3.14–3.15) / 6.46 (6.41–6.55) | 16 | 21 (18–26) | 1.10 (1.09–1.11) | 6.80 (6.59–7.08) | 0 | 0 | 7 (5–9) | 12 | 71 |
| D_same_prio_c4 | 4 | 4 | 3 | 3.60 / 8299.5 (8298.5–8300.3) | 34 | 1014.4 (908.1–1190.1) | 3.15 (3.14–3.15) / 3.69 (3.69–3.70) | 12 | 11 (7–15) | 0.79 (0.74–0.88) | 1.77 (1.66–1.88) | 1 | 1 | 1 | 0 | 64 |
| E_qosloss_c2 | 2 | 4 | 3 | 3.60 / 12.4 (11.4–13.6) | 86 | 5.5 (4.9–6.6) | 3.10 (3.09–3.10) / 3.82 (3.81–3.84) | 11 (10–12) | 23 (20–25) | 0.72 (0.67–0.76) | 2.23 (1.85–2.44) | 4 (3–7) | 8 (6–9) | 29 (28–29) | 0 | 92 (88–96) |

Note: n = device drops of the radio simulation (one replay of 24 s per drop); for the baseline, repetitions. Values
are means over the drops, in brackets minimum–maximum where they differ. "Later than the cycle" is the paper's
criterion (one-way delay above the cycle time). "Predicted from the record": connection timeouts that a watchdog of
the same length sees on the recorded arrival times alone, with the re-opening time measured in the run; "for 3
cycles": the same for a watchdog of 3 cycles (the data-hold factor usually quoted for PROFINET; not verified).
Following error only over the time the axis is in steady operation ("–": it never was). A_ = the paper's cyclic
experiment (flexible slots), B_ = the same with the TDD pattern, C_ = cell of the QoS-in-gNB experiment with 140 or
220 Mbit/s of video, cyclic exchange on the default bearer (def) or on prioritised bearers (prio), D_load = plus an
unmanaged 60 Mbit/s stream from another UE (replay time 8–16 s), D_same = the same stream sent by the drive's own UE,
E_ = prioritised bearers taken away between 8 and 16 s (spliced record).

What the table says, by the conditions asked for:

(a) **The paper's cell (flexible slots, default bearer).** One-way delay in the record towards the drive
2.64 / 2.89 / 2.89 /
2.89 ms and towards the controller 3.92 /
4.65 / 4.68 (4.58–4.76) / 4.95 (4.94–4.97) ms
(median, 1 / 2 / 4 / 8 ms cycle; the manuscript gives means of 3.8 / 4.5 / 4.9 ms at 1 / 2 / 4 ms for devices sending
to the controller); cyclic packets lost in the record: 0 / 0 /
0 / 0. Share of T→O frames later
than the cycle: 100 / 100 / 63 (61–64) / 18 (17–18) %
at 1 / 2 / 4 / 8 ms. Largest gap between consecutive T→O frames: 9.8 (9.7–9.9) /
4.9 (4.8–4.9) / 3.8 (3.3–4.3) /
3.2 (3.1–3.3) cycles. Connection timeouts in 24 s with the 4-RPI timeout:
128 (126–129) / 18 (14–20) / 0 /
0; axis in operation 0 (0–1) /
70 (65–77) / 100 / 93 (89–96) % of the time.
The 4 ms cycle is at the limit of this timeout: in drop 2 the largest gap is 4.26 cycles (17.0 ms against 16 ms) and
passed, because the scanner checks its timeout once per production, i.e. a gap is detected when it exceeds 4 RPIs by
up to one RPI. For a watchdog of 3 cycles the records predict 108 (107–108) /
76 (74–80) / 6 (5–6) /
3 (1–5) timeouts in 24 s.
Following error at 4 ms 1.07 (1.06–1.10) mm RMS, 4.20 (3.39–5.06) mm maximum (loopback
0.20 (0.15–0.27) / 0.47 (0.40–0.52) mm); at 8 ms 1.70 (1.66–1.76) /
8.46 (7.71–9.29) mm (loopback 0.62 (0.48–0.77) / 1.71 (1.15–2.50) mm) with
3 (2–5) following-error trips in 24 s: at 8 ms the loop age is
24 ms (median) and the gain 50 1/s is at its limit.

(b) **The same cell with the fixed TDD pattern.** Delay towards the drive 2.39 /
2.89 / 2.89 / 2.89 ms
with a maximum of 3.8 (3.6–3.9) ms, towards the controller 3.17 (3.15–3.17) /
3.61 (3.58–3.64) / 3.90 (3.76–4.08) / 4.43 (4.35–4.58) ms
(median). Largest T→O gap 10.1 / 4.9 (4.8–5.0) /
3.4 (3.1–3.8) / 2.5 (2.3–2.6) cycles. Timeouts 117 (114–122) / 2 (1–4) /
0 / 0 at 1 / 2 / 4 / 8 ms (predicted for a watchdog of 3 cycles:
108 (107–109) / 69 (67–74) /
5 (2–10) / 0); following error at 4 ms
0.99 (0.94–1.06) mm RMS, at 8 ms 1.47 (1.30–1.57) mm RMS.

(c) **Video load, default bearer against prioritised bearers.** With 220 Mbit/s of video offered (overload) the T→O
delay on the default bearer is 6.08 (6.06–6.10) ms (median) with a maximum of
14.9 (12.6–16.1) ms; on the prioritised bearers 3.58 ms
with a maximum of 3.8 ms. At the 2 ms cycle: 27 (25–29)
connection timeouts on the default bearer, 0 on the prioritised bearers — although
80 % of the prioritised frames are later than the cycle (largest gap
7.0 (6.7–7.4) cycles on the default bearer, 2.0 on the
prioritised bearers; predicted for a watchdog of 3 cycles: 87 (84–90) against
0). At 4 ms 0 and
0 timeouts (for 3 cycles: 7 (3–10) against
0); following error 1.24 (1.23–1.25) mm RMS (default) against
0.66 (0.64–0.68) mm RMS (prioritised); with 140 Mbit/s of video 1.07
against 0.77 (0.75–0.79) mm.

(d) **Fault and recovery cases**: section 4.

**Table 3** — Sensitivity on the same records: a longer connection timeout, and the PLC program with twice the position
gain. Takeaway: with a timeout of 8 RPIs (2 ms) or 16 RPIs (1 ms) the short cycles run without connection loss; the
gain 100 1/s, which runs on the loopback, trips the following-error supervision on the default bearer and runs on the
prioritised bearers.

| condition | cycle [ms] | timeout [RPIs] | n | T→O delay in the record, median / max [ms] | T→O frames later than the cycle [%] | largest T→O gap in the record [cycles] | measured latency O→T / T→O, median [ms] | loop age, median [ms] | PLC cycles without new input [%] | following error RMS [mm] | max [mm] | connection timeouts measured | predicted from the record | predicted for a watchdog of 3 cycles | following-error trips | axis in operation [%] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline_c4_kv100 | 4 | 4 | 3 | – / – | – | – | 0.27 (0.26–0.27) / 0.26 (0.26–0.27) | 7 (4–8) | 0 | 0.26 (0.12–0.50) | 0.55 (0.27–1.06) | 0 | – | – | 0 | 100 |
| A_flex_c1_m16 | 1 | 16 | 3 | 3.92 / 11.2 (11.0–11.3) | 100 | 9.8 (9.7–9.9) | 2.14 (2.13–2.15) / 4.10 (4.07–4.15) | 9 | 55 (52–56) | 0.76 (0.75–0.76) | 2.26 (2.19–2.40) | 0 (0–1) | 0 | 141 (108–207) | 0 | 99 (98–100) |
| A_flex_c1_m32 | 1 | 32 | 3 | 3.92 / 11.2 (11.0–11.3) | 100 | 9.8 (9.7–9.9) | 2.16 (2.13–2.18) / 4.07 (4.06–4.08) | 9 | 56 (54–58) | 0.75 (0.73–0.77) | 2.32 (2.23–2.41) | 0 | 0 | 108 (108–109) | 0 | 100 |
| A_flex_c2_m8 | 2 | 8 | 3 | 4.65 / 11.2 (11.0–11.3) | 100 | 4.9 (4.8–4.9) | 3.12 (3.11–3.13) / 4.88 (4.86–4.91) | 11 (10–12) | 33 (30–34) | 0.88 (0.86–0.90) | 2.55 (2.38–2.74) | 0 | 0 | 77 (76–80) | 0 | 100 |
| A_flex_c4_kv100 | 4 | 4 | 3 | 4.68 (4.58–4.76) / 17.7 (15.0–19.3) | 63 (61–64) | 3.8 (3.3–4.3) | 3.12 (3.10–3.14) / 4.92 (4.88–4.94) | 15 (12–16) | 26 (21–33) | 1.91 | 6.94 | 0 | 0 (0–1) | 6 (5–6) | 20 (18–22) | 56 (53–62) |
| B_tdd_c1_m16 | 1 | 16 | 3 | 3.17 (3.15–3.17) / 11.2 (11.2–11.3) | 100 | 10.1 | 2.15 (2.12–2.17) / 3.42 (3.36–3.49) | 8 (8–9) | 55 (53–57) | 0.64 (0.62–0.66) | 1.80 (1.50–2.13) | 0 | 0 | 108 (107–108) | 0 | 100 |
| B_tdd_c2_m8 | 2 | 8 | 3 | 3.61 (3.58–3.64) / 11.5 (11.4–11.6) | 89 (88–91) | 4.9 (4.8–5.0) | 3.10 (3.04–3.17) / 3.75 (3.69–3.78) | 11 (10–12) | 30 (29–32) | 0.73 (0.70–0.76) | 2.03 (1.91–2.25) | 0 | 0 | 69 (67–74) | 0 | 100 |
| B_tdd_c4_kv100 | 4 | 4 | 3 | 3.90 (3.76–4.08) / 13.5 (11.7–15.6) | 49 (48–51) | 3.4 (3.1–3.8) | 3.18 (3.16–3.19) / 4.11 (3.97–4.21) | 13 (12–16) | 24 (21–27) | 1.50 (1.30–1.69) | 6.03 (5.30–6.44) | 0 | 0 | 5 (2–10) | 14 (4–21) | 70 (55–91) |
| C_v220_def_c2_m8 | 2 | 8 | 3 | 5.60 / 15.2 (14.3–15.8) | 99 | 7.0 (6.7–7.4) | 3.08 (3.04–3.12) / 5.82 (5.77–5.87) | 12 | 35 (35–36) | 1.05 (1.03–1.08) | 3.31 (3.05–3.52) | 0 | 0 | 89 (86–91) | 0 | 100 |
| C_v220_def_c4_kv100 | 4 | 4 | 3 | 6.08 (6.06–6.10) / 14.9 (12.6–16.1) | 96 (96–97) | 3.5 (3.4–3.6) | 3.15 (3.15–3.16) / 6.27 (6.22–6.35) | 16 | 23 (21–25) | – | – | 0 | 0 | 7 (3–10) | 22 | 53 (52–53) |
| C_v220_prio_c4_kv100 | 4 | 4 | 3 | 3.58 / 3.8 | 0 | 1.2 | 3.14 (3.12–3.15) / 3.76 (3.75–3.77) | 12 | 0 (0–1) | 0.68 (0.63–0.75) | 1.56 (1.47–1.62) | 0 | 0 | 0 | 0 | 100 |

Note: n as in Table 2. Position gain 100 1/s at 4 ms: following-error trips in 24 s — loopback
0, flexible slots 20 (18–22), TDD
pattern 14 (4–21), 220 Mbit/s video on the default bearer
22, on the prioritised bearers
0. The loop age (setpoint to its visible effect, median) is
7 (4–8) ms on the loopback, 12 ms on
the prioritised bearers and 16 ms on the default bearer; a proportional
position loop on a velocity-controlled axis is stable for gain × dead time below π/2.

## 4. Fault and recovery

**Table 4** — Fault cases, per device drop. Times in seconds from the start of the replay.

| condition | drop | network degraded from – to [s] | worst delay O→T / T→O [ms] | lost O→T / T→O | first expiry [s] | expiries drive / PLC | reconnections | failed opens | axis stopped [s] | cyclic exchange restored [s] | axis running again [s] | control quality restored [s] | after network restored: exchange / run / quality [ms] | not running [s] | following error before / during fault, max [mm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D_load_def_c4 | 0 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 2.41 / 2.01 |
| D_load_def_c4 | 1 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 2.85 / 2.12 |
| D_load_def_c4 | 2 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 3.01 / 2.14 |
| D_load_prio_c4 | 0 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 1.69 / 1.70 |
| D_load_prio_c4 | 1 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 1.68 / 1.69 |
| D_load_prio_c4 | 2 | – | – / – | 0 / 0 | – | 0 / 0 | 0 | 0 | – | – | – | – | – / – / – | 0.00 | 1.46 / 1.54 |
| D_same_def_c4 | 0 | 8.03 – 16.67 | – / 690 | 0 / 54 | – | 0 / 0 | 0 | 0 | 8.20 | – | 16.82 | 16.82 | – / 153 / 153 | 6.98 | 2.63 / 32.57 |
| D_same_def_c4 | 1 | 8.03 – 16.67 | – / 690 | 0 / 52 | – | 0 / 0 | 0 | 0 | 8.19 | – | 16.82 | 16.82 | – / 154 / 154 | 6.98 | 2.55 / 31.93 |
| D_same_def_c4 | 2 | 8.03 – 16.67 | – / 692 | 0 / 48 | – | 0 / 0 | 0 | 0 | 8.19 | – | 16.79 | 16.79 | – / 118 / 118 | 6.98 | 2.68 / 30.57 |
| D_same_prio_c4 | 0 | 8.00 – 16.52 | – / 8298 | 0 / 0 | 8.01 | 1 / 1 | 1 | 8 | 8.02 | 16.55 | 16.58 | 16.58 | 32 / 63 / 63 | 8.57 | 1.44 / 1.74 |
| D_same_prio_c4 | 1 | 8.00 – 16.52 | – / 8300 | 0 / 0 | 8.02 | 1 / 1 | 1 | 8 | 8.02 | 16.55 | 16.58 | 16.58 | 29 / 63 / 63 | 8.56 | 1.63 / 1.86 |
| D_same_prio_c4 | 2 | 8.00 – 16.52 | – / 8300 | 0 / 0 | 8.02 | 1 / 1 | 1 | 8 | 8.02 | 16.55 | 16.59 | 16.59 | 34 / 67 / 67 | 8.57 | 1.66 / 1.35 |
| E_qosloss_c2 | 0 | 8.00 – 16.00 | – / – | 0 / 0 | 10.80 | 3 / 3 | 3 | 3 | 10.80 | 15.78 | 15.86 | 15.86 | -220 / -139 / -139 | 1.06 | 1.25 / 2.72 |
| E_qosloss_c2 | 1 | 8.00 – 16.00 | – / – | 0 / 0 | 10.52 | 3 / 3 | 3 | 3 | 10.52 | 14.22 | 14.52 | 15.00 | -1781 / -1475 / -1001 | 1.57 | 1.19 / 2.41 |
| E_qosloss_c2 | 2 | 8.00 – 16.00 | – / – | 0 / 0 | 8.46 | 7 / 7 | 7 | 7 | 8.46 | 15.22 | 15.53 | 15.96 | -780 / -468 / -40 | 2.87 | 1.23 / 2.16 |

Note: "network degraded" = slots of the record that are lost or later than 20 ms (for E_qosloss the interval without
the prioritised bearers, by construction). "Cyclic exchange restored" = first actual values after the last re-opening;
"control quality restored" = the following error stays inside a band around its maximum before the fault
(`METHOD.md`, 4.7). The scanner retries every 100 ms and the axis waits 0.5 s in the fault state; both are parameters
of the pilot.

- **Unmanaged 60 Mbit/s stream from another UE (D_load).** No timeout, no trip, on either bearer; T→O delay maximum
  11.1 (10.1–12.1) ms (default) and 3.8 ms
  (prioritised); following error 1.04 (1.00–1.06) against 0.78 (0.65–0.89) mm RMS. The
  cyclic device has its own UE and its frames do not share a queue with the stream; the overload of the cell does not
  reach the cyclic exchange in this simulation (why the scheduler keeps serving it was not traced).
- **The same stream on the drive's own UE, default bearer (D_same_def).** The cyclic frames queue behind the stream in
  the UE's uplink: delay up to 690 ms, 54
  frames lost (drop 0). The frames still arrive at the cycle rate, so **neither watchdog expires**
  (0 timeouts); the position loop works on values that are up to 0.7 s old, the
  following-error supervision of the PLC trips 12 times, and between restarts
  the true following error reaches 32.6 mm (before the fault
  2.6 mm). The axis is out of operation for
  7.0 s; it runs again 153 ms after the
  last degraded slot of the record.
- **The same stream on the drive's own UE, cyclic frames on prioritised bearers (D_same_prio).** Not the protection
  one would expect: in the simulated UE the dedicated bearer is not served while the stream of the same UE is active
  (`METHOD.md`, 4.5), so this is an outage of the T→O direction of 8.6 s with
  the O→T direction intact. The PLC times out 15 ms after the
  first missing frame, the drive stops; during the outage the scanner's attempts to re-open fail
  (0 refused by the adapter, 8 without an answer within
  the scanner's 1 s limit: the answers of the adapter travel in the direction that is not served);
  the cyclic exchange is back 32 ms and the axis runs
  63 ms after the last degraded slot.
- **Prioritised bearers taken away and given back (E_qosloss, 2 ms cycle, 220 Mbit/s video).** No timeout while the
  bearers are there (0–8 s and after 16 s); 4 (3–7) timeouts in the 8 s without them
  (first at 10.8 s in drop 0), each followed by a re-opening; the axis is out of
  operation for 1.1 s (drop 0) and stays in operation after the restoration.

**Table 5** — What the stacks do at a re-establishment, runs with at least one timeout

| condition | cycle [ms] | timeout [RPIs] | n | timeouts at the PLC | watchdog expiries at the drive | Forward Open on a session the drive had closed | TCP connect + RegisterSession, median [ms] | Forward Open to first actual values, median [ms] | timeout to first actual values, median [ms] | max [ms] | axis stopped to axis running, median [ms] | max [ms] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_flex_c1 | 1 | 4 | 3 | 128 (126–129) | 128 (126–129) | 83 (80–85) | 6.8 (6.6–6.9) | 8.2 (8.1–8.3) | 215 (215–216) | 940 (662–1079) | 3344 (1309–6406) | 6854 (4723–9863) |
| A_flex_c1_m16 | 1 | 16 | 3 | 0 (0–1) | 0 (0–1) | 0 | 6.2 (6.1–6.4) | 6.8 (6.1–7.9) | 109 | 109 | 509 | 509 |
| A_flex_c2 | 2 | 4 | 3 | 18 (14–20) | 18 (14–20) | 18 (14–20) | 7.8 (7.1–8.7) | 11.4 (10.9–12.5) | 220 (219–222) | 229 (225–235) | 532 (530–536) | 706 (662–728) |
| B_tdd_c1 | 1 | 4 | 3 | 117 (114–122) | 117 (114–122) | 84 (82–86) | 6.3 (6.2–6.4) | 8.1 (7.9–8.4) | 215 (214–215) | 613 (542–649) | 918 (873–982) | 2031 (1291–2763) |
| B_tdd_c2 | 2 | 4 | 3 | 2 (1–4) | 2 (1–4) | 2 (1–4) | 6.7 (5.3–7.7) | 7.0 (6.6–7.8) | 216 | 218 (216–221) | 526 (524–527) | 557 (526–618) |
| C_v220_def_c2 | 2 | 4 | 3 | 27 (25–29) | 27 (25–29) | 27 (25–28) | 9.3 (8.6–10.6) | 11.9 (11.4–12.5) | 223 (221–224) | 382 (234–458) | 530 (528–531) | 1358 (640–2204) |
| D_same_prio_c4 | 4 | 4 | 3 | 1 | 1 | 8 | 140.7 (129.5–160.4) | 8.9 (7.7–10.4) | 8537 (8534–8539) | 8537 (8534–8539) | 8567 (8564–8568) | 8567 (8564–8568) |
| E_qosloss_c2 | 2 | 4 | 3 | 4 (3–7) | 4 (3–7) | 4 (3–7) | 8.1 (7.6–8.8) | 11.1 (9.8–12.3) | 221 (219–222) | 222 (222–223) | 528 (524–530) | 605 (528–756) |

Note: after a timeout at the PLC the adapter's own watchdog expires within one timeout period, and the adapter closes
the TCP session of the originator; the scanner's first Forward Open (100 ms later) therefore fails, the next attempt
(another 100 ms) opens a new TCP connection, registers a session, sends the Forward Open and receives the first actual
values. The two protocol exchanges take one round trip of the link each (medians 6–12 ms on these records); the 0.2 s
from timeout to restored exchange and the 0.5 s to a running axis are the two waiting times chosen in the pilot. At
1 ms the next timeout arrives before the axis has restarted (axis stopped to running: seconds).

## 5. How much of this needs the PLC?

**Table 6** — The same quantities from a plain model of the loop on the same records (PLC program, cyclic productions,
watchdogs, re-opening after a fixed 215 ms and drive model re-implemented in Python; no protocol stack, no operating
system; `src/analysis/cosim.py`)

| condition | cycle [ms] | timeout [RPIs] | n | connection timeouts, measured | model | following-error trips, measured | model | following error RMS [mm], measured | model | following error max [mm], measured | model | axis in operation [%], measured | model |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline_c1 | 1 | 4 | 3 | 0 | 0 | 0 | 0 | 0.10 (0.07–0.14) | 0.09 | 0.27 (0.20–0.33) | 0.17 | 100 | 100 |
| baseline_c2 | 2 | 4 | 3 | 0 | 0 | 0 | 0 | 0.19 (0.17–0.22) | 0.17 | 0.47 (0.37–0.56) | 0.32 | 100 | 100 |
| baseline_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.20 (0.15–0.27) | 0.34 | 0.47 (0.40–0.52) | 0.63 | 100 | 100 |
| baseline_c4_kv100 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.26 (0.12–0.50) | 0.33 | 0.55 (0.27–1.06) | 0.61 | 100 | 100 |
| baseline_c8 | 8 | 4 | 3 | 0 | 0 | 0 | 0 | 0.62 (0.48–0.77) | 0.68 | 1.71 (1.15–2.50) | 1.25 | 100 | 100 |
| A_flex_c1 | 1 | 4 | 3 | 128 (126–129) | 106 (106–107) | 0 | 0 | – | – | – | – | 0 (0–1) | 1 (0–2) |
| A_flex_c1_m16 | 1 | 16 | 3 | 0 (0–1) | 0 | 0 | 0 | 0.76 (0.75–0.76) | 0.69 | 2.26 (2.19–2.40) | 2.27 (2.24–2.31) | 99 (98–100) | 100 |
| A_flex_c1_m32 | 1 | 32 | 3 | 0 | 0 | 0 | 0 | 0.75 (0.73–0.77) | 0.69 | 2.32 (2.23–2.41) | 2.27 (2.24–2.31) | 100 | 100 |
| A_flex_c2 | 2 | 4 | 3 | 18 (14–20) | 9 (7–13) | 0 | 0 | 0.83 (0.80–0.85) | 0.81 (0.80–0.83) | 2.01 (1.91–2.10) | 2.21 (2.20–2.23) | 70 (65–77) | 84 (79–88) |
| A_flex_c2_m8 | 2 | 8 | 3 | 0 | 0 | 0 | 0 | 0.88 (0.86–0.90) | 0.82 (0.81–0.82) | 2.55 (2.38–2.74) | 2.39 (2.35–2.45) | 100 | 100 |
| A_flex_c4 | 4 | 4 | 3 | 0 | 0 (0–1) | 0 | 0 | 1.07 (1.06–1.10) | 1.04 (1.02–1.05) | 4.20 (3.39–5.06) | 3.50 (3.23–3.89) | 100 | 99 (98–100) |
| A_flex_c4_kv100 | 4 | 4 | 3 | 0 | 0 (0–1) | 20 (18–22) | 17 (16–17) | 1.91 | 1.78 (1.75–1.80) | 6.94 | 6.34 (5.79–6.68) | 56 (53–62) | 64 (63–65) |
| A_flex_c8 | 8 | 4 | 3 | 0 | 0 | 3 (2–5) | 0 (0–1) | 1.70 (1.66–1.76) | 1.46 (1.42–1.50) | 8.46 (7.71–9.29) | 6.63 (5.36–8.00) | 93 (89–96) | 99 (98–100) |
| B_tdd_c1 | 1 | 4 | 3 | 117 (114–122) | 101 (101–102) | 0 | 0 | – | – | – | – | 3 (2–4) | 3 (2–3) |
| B_tdd_c1_m16 | 1 | 16 | 3 | 0 | 0 | 0 | 0 | 0.64 (0.62–0.66) | 0.61 (0.61–0.62) | 1.80 (1.50–2.13) | 1.97 (1.65–2.48) | 100 | 100 |
| B_tdd_c2 | 2 | 4 | 3 | 2 (1–4) | 5 (4–5) | 0 | 0 | 0.75 (0.75–0.76) | 0.73 (0.72–0.74) | 2.03 (1.94–2.14) | 1.89 (1.83–1.99) | 96 (93–98) | 91 |
| B_tdd_c2_m8 | 2 | 8 | 3 | 0 | 0 | 0 | 0 | 0.73 (0.70–0.76) | 0.73 (0.72–0.73) | 2.03 (1.91–2.25) | 2.08 (1.85–2.30) | 100 | 100 |
| B_tdd_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.99 (0.94–1.06) | 0.92 (0.91–0.93) | 3.37 (3.24–3.62) | 2.75 (2.59–2.94) | 100 | 100 |
| B_tdd_c4_kv100 | 4 | 4 | 3 | 0 | 0 | 14 (4–21) | 10 (8–11) | 1.50 (1.30–1.69) | 1.54 (1.48–1.62) | 6.03 (5.30–6.44) | 6.02 (5.49–6.42) | 70 (55–91) | 79 (77–83) |
| B_tdd_c8 | 8 | 4 | 3 | 0 | 0 | 0 (0–1) | 0 | 1.47 (1.30–1.57) | 1.36 | 6.25 (4.88–7.49) | 5.36 (4.80–6.02) | 99 (98–100) | 100 (99–100) |
| C_v140_def_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 1.07 | 1.03 (1.02–1.03) | 2.97 (2.89–3.07) | 2.61 (2.54–2.65) | 100 | 100 |
| C_v140_prio_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.77 (0.75–0.79) | 0.77 | 1.66 (1.43–1.86) | 1.48 (1.47–1.48) | 100 | 100 |
| C_v220_def_c2 | 2 | 4 | 3 | 27 (25–29) | 26 (24–27) | 0 | 0 | 0.99 (0.94–1.05) | 0.94 (0.90–0.96) | 2.61 (2.20–2.86) | 2.39 (2.13–2.55) | 62 (60–66) | 64 (64–65) |
| C_v220_def_c2_m8 | 2 | 8 | 3 | 0 | 0 | 0 | 0 | 1.05 (1.03–1.08) | 1.01 (0.99–1.02) | 3.31 (3.05–3.52) | 3.47 (3.22–3.93) | 100 | 100 |
| C_v220_def_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 1.24 (1.23–1.25) | 1.16 (1.15–1.18) | 4.03 (3.74–4.37) | 3.40 (3.28–3.48) | 100 | 100 |
| C_v220_def_c4_kv100 | 4 | 4 | 3 | 0 | 0 | 22 | 18 (18–19) | – | 2.00 (1.80–2.16) | – | 6.35 (6.11–6.65) | 53 (52–53) | 61 (60–61) |
| C_v220_def_c8 | 8 | 4 | 3 | 0 | 0 | 0 | 0 | 1.56 (1.52–1.59) | 1.56 (1.55–1.56) | 5.67 (4.83–6.53) | 4.77 (4.71–4.82) | 100 | 100 |
| C_v220_prio_c2 | 2 | 4 | 3 | 0 | 0 | 0 | 0 | 0.62 (0.61–0.63) | 0.62 | 1.26 (1.26–1.28) | 1.33 | 100 | 100 |
| C_v220_prio_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.66 (0.64–0.68) | 0.77 | 1.46 (1.28–1.73) | 1.48 | 100 | 100 |
| C_v220_prio_c4_kv100 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.68 (0.63–0.75) | 0.77 (0.77–0.78) | 1.56 (1.47–1.62) | 1.72 (1.67–1.78) | 100 | 100 |
| C_v220_prio_c8 | 8 | 4 | 3 | 0 | 0 | 0 | 0 | 1.12 (0.70–1.43) | 0.97 (0.96–0.97) | 2.50 (1.39–3.38) | 2.03 (2.01–2.04) | 100 | 100 |
| D_load_def_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 1.04 (1.00–1.06) | 0.97 (0.97–0.98) | 2.97 (2.83–3.24) | 2.74 (2.63–2.91) | 100 | 100 |
| D_load_prio_c4 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 0.78 (0.65–0.89) | 0.77 | 1.65 (1.54–1.72) | 1.48 (1.47–1.48) | 100 | 100 |
| D_same_def_c4 | 4 | 4 | 3 | 0 | 0 | 12 | 12 | 1.10 (1.09–1.11) | 1.06 (1.05–1.07) | 6.80 (6.59–7.08) | 7.09 (7.07–7.11) | 71 | 71 |
| D_same_prio_c4 | 4 | 4 | 3 | 1 | 37 | 0 | 0 | 0.79 (0.74–0.88) | 0.77 (0.76–0.77) | 1.77 (1.66–1.88) | 1.47 (1.47–1.48) | 64 | 64 |
| E_qosloss_c2 | 2 | 4 | 3 | 4 (3–7) | 5 (4–6) | 0 | 0 | 0.72 (0.67–0.76) | 0.68 (0.66–0.70) | 2.23 (1.85–2.44) | 1.93 (1.81–2.06) | 92 (88–96) | 90 (88–92) |

Reading. The model, which needs only the per-packet records of the radio simulation, gives the connection timeouts,
the following-error trips, the following error and the time in operation of the runs with the real PLC and stacks to
within the differences visible in the table. Measured / model: connection timeouts A_flex_c1
128 (126–129) / 106 (106–107), A_flex_c2 18 (14–20) /
9 (7–13), C_v220_def_c2 27 (25–29) / 26 (24–27);
following-error trips D_same_def_c4 12 / 12,
A_flex_c4_kv100 20 (18–22) / 17 (16–17),
C_v220_prio_c4_kv100 0 / 0;
following error RMS at 4 ms A_flex 1.07 (1.06–1.10) / 1.04 (1.02–1.05) mm, C_v220_def
1.24 (1.23–1.25) / 1.16 (1.15–1.18) mm, C_v220_prio
0.66 (0.64–0.68) / 0.77 mm. It does not give: the timeouts of the machine itself (loopback at 1 and 2 ms
under load, second data set; the stall of A_flex_c1_m16), and the behaviour of the session during an outage (D_same_prio: the model re-opens every 215 ms and
counts a timeout each time; the real stacks time out once and then fail to re-open until the link is back).

## 6. Figures

**Figure 1** (`fig_plc_cycles.pdf`) — Connection timeouts per minute (left; timeout 4 RPIs; axis linear below 1,
logarithmic above) and following error of the axis (right, RMS, runs with steady operation) against the cycle time,
for the loopback, the paper's cell with flexible slots and the same cell with the TDD pattern. Markers: mean over the
drops; bars: minimum to maximum. Takeaway: on both cells the connection is lost at 1 and 2 ms (flexible slots
128 (126–129) and 18 (14–20), TDD pattern 117 (114–122) and
2 (1–4) timeouts in 24 s) and not at 4 and 8 ms, while the loopback has no timeout at any cycle
time; following error at 4 ms: loopback
0.20 (0.15–0.27) mm, flexible slots 1.07 (1.06–1.10) mm, TDD pattern 0.99 (0.94–1.06) mm RMS.

**Figure 2** (`fig_plc_recovery.pdf`) — Following error over time in the two fault cases with the unmanaged stream on
the drive's UE (grey: the stream is active; dark bar: axis not in operation; triangle: connection timeout at the PLC),
drop 0. Top: cyclic frames queued behind the stream (delay up to 0.7 s, no timeout, repeated following-error trips).
Bottom: cyclic frames not served (one timeout, re-opening fails until the stream ends). Takeaway: a delay fault is
not seen by the connection watchdog but by the following-error supervision; after the last degraded slot of the
record the axis is back in operation after 153 ms (top) and
63 ms (bottom).

## 8. What is not shown

No PROFINET, no industrial controller, no physical drive, no radio hardware: the delay process is the simulation's.
One axis, one control law, one gain pair; one protocol with two open-source stacks; one machine without real-time
scheduling. The replay does not let the PLC's traffic act back on the cell. Re-establishment times are those of
EtherNet/IP with the waiting times chosen here. Synchronisation is not covered.
