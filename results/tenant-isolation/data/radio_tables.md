Saturation rate of the cell for this traffic pattern (condition K0, n = 2 runs): 161.0 Mbit/s (range 161.0–161.0).

| condition | tenant | streams x rate [Mbit/s] | 5QI (uplink weight in the simulator) | reserved in the model | offered | delivered: mean (range over runs) | per stream | delivered / reserved | weighted max-min prediction | mean delay [ms] | n |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K0_saturation | A | 4 x 40 | 9 (10) | – | 160 | 80.5 (80.5–80.5) | 20.1–20.1 | 0.50 of offered | 80.5 | 712 | 2 |
| K0_saturation | B | 4 x 40 | 9 (10) | – | 160 | 80.5 (80.5–80.5) | 20.1–20.1 | 0.50 of offered | 80.5 | 712 | 2 |
| T2-0_in_profile | A | 2 x 30 | 9 (10) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 4 | 2 |
| T2-0_in_profile | B | 4 x 15 | 9 (10) | 60 | 60 | 60.0 (60.0–60.0) | 15.0–15.0 | 1.00 | 60.0 | 4 | 2 |
| T2-1_B_rate_x2.7 | A | 2 x 30 | 9 (10) | 60 | 60 | 53.9 (53.9–53.9) | 26.9–26.9 | 0.90 | 53.7 | 400 | 2 |
| T2-1_B_rate_x2.7 | B | 4 x 40 | 9 (10) | 60 | 160 | 107.7 (107.7–107.8) | 26.9–26.9 | 1.80 | 107.4 | 526 | 2 |
| T2-2_B_more_flows | A | 2 x 30 | 9 (10) | 60 | 60 | 32.1 (32.1–32.1) | 16.0–16.1 | 0.54 | 32.2 | 864 | 2 |
| T2-2_B_more_flows | B | 8 x 20 | 9 (10) | 60 | 160 | 128.4 (128.4–128.4) | 16.0–16.1 | 2.14 | 128.8 | 711 | 2 |
| T2-3_A_prioritised | A | 2 x 30 | 2 (60) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 3 | 2 |
| T2-3_A_prioritised | B | 8 x 20 | 9 (10) | 60 | 160 | 100.7 (100.7–100.7) | 12.6–12.6 | 1.68 | 101.0 | 1015 | 2 |
| T2-4_same_class | A | 2 x 30 | 2 (60) | 60 | 60 | 32.1 (32.1–32.1) | 16.0–16.1 | 0.54 | 32.2 | 864 | 2 |
| T2-4_same_class | B | 8 x 20 | 2 (60) | 60 | 160 | 128.4 (128.4–128.4) | 16.0–16.1 | 2.14 | 128.8 | 711 | 2 |
| T2-5_two_classes | A | 2 x 30 | 3 (70) | 60 | 60 | 41.6 (41.6–41.6) | 20.8–20.8 | 0.69 | 41.8 | 652 | 2 |
| T2-5_two_classes | B | 8 x 20 | 4 (50) | 60 | 160 | 118.8 (118.8–118.8) | 14.8–14.9 | 1.98 | 119.3 | 817 | 2 |
| T2-6_A_exceeds | A | 2 x 60 | 2 (60) | 60 | 120 | 120.0 (120.0–120.0) | 60.0–60.0 | 2.00 | 120.0 | 3 | 2 |
| T2-6_A_exceeds | B | 4 x 15 | 9 (10) | 60 | 60 | 41.7 (41.7–41.7) | 10.4–10.4 | 0.69 | 41.0 | 1095 | 2 |
| T2-7_B_policed | A | 2 x 30 | 9 (10) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 4 | 2 |
| T2-7_B_policed | B | 8 x 7.5 | 9 (10) | 60 | 60 | 60.0 (60.0–60.0) | 7.5–7.5 | 1.00 | 60.0 | 5 | 2 |
| T3-0_in_profile | A | 2 x 30 | 2 (60) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 4 | 2 |
| T3-0_in_profile | L | 4 x 2 | 83 (78) | 15 | 8 | 8.0 (8.0–8.0) | 2.0–2.0 | 0.53 | 8.0 | 5 | 2 |
| T3-0_in_profile | C | 4 x 15 | 9 (10) | 60 | 60 | 60.0 (60.0–60.0) | 15.0–15.0 | 1.00 | 60.0 | 4 | 2 |
| T3-1_C_overload | A | 2 x 30 | 2 (60) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 4 | 2 |
| T3-1_C_overload | L | 4 x 2 | 83 (78) | 15 | 8 | 8.0 (8.0–8.0) | 2.0–2.0 | 0.53 | 8.0 | 4 | 2 |
| T3-1_C_overload | C | 8 x 25 | 9 (10) | 60 | 200 | 86.8 (86.7–86.9) | 10.8–10.9 | 1.45 | 93.0 | 1241 | 2 |
| T3-2_C_overload_no_priority | A | 2 x 30 | 9 (10) | 60 | 60 | 29.7 (29.7–29.7) | 14.8–14.8 | 0.49 | 30.6 | 934 | 2 |
| T3-2_C_overload_no_priority | L | 4 x 2 | 9 (10) | 15 | 8 | 8.0 (8.0–8.0) | 2.0–2.0 | 0.53 | 8.0 | 4 | 2 |
| T3-2_C_overload_no_priority | C | 8 x 25 | 9 (10) | 60 | 200 | 118.8 (118.8–118.8) | 14.8–14.8 | 1.98 | 122.4 | 905 | 2 |
| SH-0_scheduler_only | A | 2 x 30 | 9 (10) | – | 60 | 29.1 (29.1–29.1) | 14.5–14.6 | 0.48 of offered | 29.3 | 954 | 2 |
| SH-0_scheduler_only | B | 6 x 15 | 9 (10) | – | 90 | 87.3 (87.3–87.3) | 14.5–14.6 | 0.97 of offered | 87.8 | 138 | 2 |
| SH-0_scheduler_only | C | 3 x 20 | 9 (10) | – | 60 | 43.6 (43.6–43.6) | 14.5–14.6 | 0.73 of offered | 43.9 | 843 | 2 |
| SH-1_shaped_to_max_min | A | 2 x 21.4286 | 9 (10) | – | 42.86 | 42.8 (42.8–42.8) | 21.4–21.4 | 1.00 of offered | 42.9 | 4 | 2 |
| SH-1_shaped_to_max_min | B | 6 x 10.7143 | 9 (10) | – | 64.29 | 64.3 (64.3–64.3) | 10.7–10.7 | 1.00 of offered | 64.3 | 4 | 2 |
| SH-1_shaped_to_max_min | C | 3 x 14.2857 | 9 (10) | – | 42.86 | 42.8 (42.8–42.8) | 14.3–14.3 | 1.00 of offered | 42.9 | 4 | 2 |
| SH-2_weights_prop_to_rate | A | 2 x 30 | 2 (60) | – | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 of offered | 60.0 | 4 | 2 |
| SH-2_weights_prop_to_rate | B | 6 x 15 | 7 (10) | – | 90 | 65.5 (65.3–65.6) | 10.9–10.9 | 0.73 of offered | 67.4 | 1020 | 2 |
| SH-2_weights_prop_to_rate | C | 3 x 20 | 6 (10) | – | 60 | 32.7 (32.7–32.8) | 10.9–10.9 | 0.55 of offered | 33.7 | 1186 | 2 |
| SH-3_gbr_classes | A | 2 x 30 | 1 (80) | – | 60 | 40.1 (40.0–40.1) | 20.0–20.0 | 0.67 of offered | 40.3 | 682 | 2 |
| SH-3_gbr_classes | B | 6 x 15 | 4 (50) | – | 90 | 75.0 (74.9–75.0) | 12.5–12.5 | 0.83 of offered | 75.5 | 734 | 2 |
| SH-3_gbr_classes | C | 3 x 20 | 2 (60) | – | 60 | 45.0 (45.0–45.0) | 15.0–15.0 | 0.75 of offered | 45.3 | 804 | 2 |
| T2-3_A_prioritised_20s | A | 2 x 30 | 2 (60) | 60 | 60 | 60.0 (60.0–60.0) | 30.0–30.0 | 1.00 | 60.0 | 3 | 1 |
| T2-3_A_prioritised_20s | B | 8 x 20 | 9 (10) | 60 | 160 | 100.7 (100.7–100.7) | 12.6–12.6 | 1.68 | 101.0 | 1124 | 1 |
| T2-2_video | A | 2 x 30 video | 9 (10) | 60 | 60 | 4.8 (4.7–4.8) | 2.4–2.4 | 0.08 | 32.2 | 582 | 2 |
| T2-2_video | B | 8 x 20 video | 9 (10) | 60 | 160 | 80.5 (80.5–80.5) | 9.9–10.2 | 1.34 | 128.8 | 740 | 2 |
| T2-3_video | A | 2 x 30 video | 2 (60) | 60 | 60 | 59.9 (59.8–59.9) | 29.9–30.0 | 1.00 | 60.0 | 24 | 2 |
| T2-3_video | B | 8 x 20 video | 9 (10) | 60 | 160 | 26.9 (26.7–27.1) | 3.2–3.5 | 0.45 | 101.0 | 956 | 2 |

Weighted max-min prediction against the simulation, constant-rate streams of all conditions except the calibration (n = 310 streams in 31 runs): mean absolute error 0.13 Mbit/s, maximum 0.79 Mbit/s; relative error mean 1.0 %, maximum 6.8 %.
Frame-based video streams (n = 40): delivered rate counts complete frames only; mean absolute difference to the prediction 7.50 Mbit/s, maximum 13.75 Mbit/s.
Simulations in the table: 37; wall-clock per simulation median 179 s, maximum 283 s.
