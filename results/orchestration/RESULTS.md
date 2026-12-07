# Orchestration pipeline on the SEAL emulation server — paper-ready summary

Set-up: the pipeline (analysis, VF2 procedure matching, parameter extraction, payload construction, concurrent dispatch, state update, fallback) against the SEAL emulation server over HTTP on one host; the server's processing time is log-normal with a 5 ms median. n = 30 repetitions per condition, mean with 95 % bootstrap confidence interval. The latencies of Table 1 were measured on the idle host (load average below 1, no other job of the evaluation running).

## Table 1 — Latency per pipeline stage [ms]

| stage | single procedure (1 request) | multi-procedure (3 concurrent requests) |
|---|---|---|
| analysis (routing, allocation) | 7.1 [6.9, 7.5] | 7.2 [7.1, 7.3] |
| procedure matching (VF2) | 2.6 [2.6, 2.7] | 2.8 [2.7, 2.9] |
| parameter extraction | 0.032 [0.030, 0.033] | 0.043 [0.041, 0.045] |
| payload construction | 0.010 [0.010, 0.010] | 0.012 [0.011, 0.014] |
| request dispatch (HTTP round trip) | 9.6 [8.4, 11.0] | 14.9 [13.2, 16.9] |
| state update | 0.022 [0.020, 0.024] | 0.035 [0.031, 0.041] |
| sum of the stage timers | 19.4 [18.1, 20.9] | 24.9 [23.3, 26.9] |
| loading the procedure knowledge base (repeated at every call) | 13.5 [13.2, 13.9] | 13.7 [13.4, 14.0] |
| creating the HTTP client (repeated at every call) | 19.8 [19.7, 19.9] | 20.8 [20.3, 21.4] |
| **wall clock, graph input to recorded responses** | 52.7 [51.4, 54.3] | 59.4 [57.6, 61.5] |
| analysis of the new allocation, after the responses | 8.1 [7.2, 9.4] | 8.1 [7.3, 9.2] |
| wall clock of the whole call | 61.6 [59.9, 63.6] | 68.2 [66.1, 70.8] |

Takeaway: from the graph input to the recorded response one orchestration step takes 53 ms for a single procedure and 59 ms for three concurrent ones (95th percentile 63 / 68 ms); the pipeline stages account for 19 and 25 ms of it — analysis and request dispatch dominate, matching costs under 3 ms, extraction and payload construction are negligible — and the rest is start-up work that the implementation repeats at every call (14 ms to load the knowledge base, 20 ms to create the HTTP client).

Note: wall clock = one call of the pipeline's entry function, timed around the call; 'recorded responses' = the moment all responses are stored in the state. The remainder not listed (report assembly, event loop) is 0.6 ms. Without TCP (server in the pipeline's process) the single-procedure step takes 31 ms. On a host shared with two radio simulations and a training run the same measurement gave 152 ms for the whole single-procedure call and 40 ms for the sum of its stage timers (`loaded_host_2026-11-12/`).

## Table 2 — Outcome per flow when requests are rejected

| condition | flows | served by the preferred procedure | served by the fallback procedure | left for manual intervention |
|---|---|---|---|---|
| preferred procedure accepted | 60 | 100 % [94, 100] | 0 % [0, 6] | 0 % [0, 6] |
| preferred procedure rejected, alternative available | 60 | 0 % [0, 6] | 100 % [94, 100] | 0 % [0, 6] |
| both matched procedures rejected | 60 | 0 % [0, 6] | 0 % [0, 6] | 100 % [94, 100] |
| cell capacity exhausted (22 flows ask for guaranteed rates) | 660 | 39 % [36, 43] | 0 % [0, 1] | 61 % [57, 64] |

Takeaway: a rejection for which an alternative procedure is matched is always recovered automatically; flows are left for manual intervention only when every matched procedure is refused, which with admission control means that the cell has no capacity left — a planning problem, not an orchestration failure.

Note: proportions over flows (30 repetitions each) with 95 % Wilson intervals; fallback adds one sequential request per rejected flow. With the cell capacity exhausted the number of served flows depends on the order in which the concurrent requests arrive (8 to 12 of 22 per repetition; a second measurement gave 43 % [39, 47]).

**Figure 1** (`fig_orch_stages.pdf`) — Median latency per pipeline stage (whiskers: inter-quartile range). Graphical alternative to Table 1 — use one of the two.

**Figure 2** (`../scalability/fig_scalability.pdf`) — Scaling of the pipeline: (a) time of the local stages against the number of concurrent requests, (b) against the size of the model graph, (c) memory, (d) completion time of a batch of concurrent requests at the emulation server. Takeaway: the local stages take 17 ms for one request, 0.35 s for 50 and 24 s for 500 (11 s with cached matches); beyond about a hundred concurrent requests the allocation analysis, not the matching, is the bottleneck, and 500 concurrent requests complete in 1.4 s.

Note: synthetic topologies in the structure of the corpus (26 to 1517 nodes), 10 repetitions per point, medians with 95 % bootstrap intervals; measured on the idle 12-core host.
