# ns-3 / 5G-LENA radio and simulation parameters hard-coded in the authors' driver

Source: the simulation driver before the extensions of this work (1487 lines; see the separate driver repository). Line numbers refer to that file. Values marked *config* come from the INI file (`configparser`, **not YAML** as the paper says). The kit's patched copy (`work/ns3/.../xmlToNs3/xmlToNs3.py`, diff in `artifacts/ns3/driver_patch.diff`) keeps every value below; it only adds `flowmonOut`, `rndRun`, `appStop`, the `[Mobility]` section and multiple `Sensor-to-Server*` groups.

| parameter | value | line(s) |
|---|---|---|
| Simulator / bindings | ns-3.45 + 5G-LENA NR (contrib/nr, 5g-lena-v4.1.y branch, see header comment) | 19 (comment) |
| Random seed | `RngSeedManager.SetSeed(rndSeed)` from config `[DEFAULT] rndSeed` | 436 |
| Simulation length | `simTime` [s] from config (`Simulator.Stop(Seconds(simTime))`) — the paper's '10 ms' is a units typo, the shipped configs use `simTime=10` s | 1435 |
| Traffic start / stop | ping 2–3 s; sinks start 2 s, clients start 3 s, both stop at 40 s (hard-coded; patched to simTime in the kit copy) | 1062 |
| Carrier frequency | `centralFrequency` default 3.5 GHz (config `[5GNR] centralFrequency`) | 782 |
| Bandwidth | 100 MHz, single CC / single BWP | 786 |
| Numerology | default 1, config `[5GNR] numerology` | 770 |
| Channel model | 3GPP TR 38.901 UMa, LOS condition (`NrChannelHelper.ConfigureFactories("UMa","LOS","ThreeGpp")`) | 790 |
| Scheduler | OFDMA proportional fair (`NrMacSchedulerOfdmaPF`) | 801 |
| gNB TX power | 41 dBm | 773 |
| gNB noise figure | 5 dB | 806 |
| UE TX power | 23 dBm | 807 |
| UE noise figure | 7 dB | 808 |
| RLC | UM, MaxTxBufferSize 2 MB (`NrRlcUm::MaxTxBufferSize = 2000000`); EPS bearer→RLC mapping via `SetEpsBearerToRlcMapping(useUdp)` | 811 |
| gNB antenna | 8×8 `ThreeGppAntennaModel`, spacing 0.5λ horizontal / 0.8λ vertical, downtilt 0° | 818 |
| UE antenna | 1×1 `IsotropicAntennaModel` | 825 |
| Beamforming | `IdealBeamformingHelper` with `DirectPathBeamforming` | 833 |
| Core / backhaul | `NrPointToPointEpcHelper`, S1-U link delay 0 ms; remote host link 100 Gb/s, MTU 1000, 0 s delay; gNB–server CSMA 1000 Gbps / 10 ns | 844 |
| gNB position / height | (0,0,25 m), single gNB → no handover | 856 |
| UE positions | `RandomDiscPositionAllocator` around the gNB, ρ ~ U(10 m, 50 m), height 1.5 m, `ConstantPositionMobilityModel` (stationary; `[Mobility]` section added in the kit copy) | 900 |
| Attachment | `AttachToClosestGnb` | 951 |
| VR/camera traffic | 5G-LENA XR traffic mixer `VR_DL1` (3GPP TR 38.838 generic video), per-UE `DataRate` from `VRDataRate` [Mbit/s], `Fps` = vrFps; UDP. The driver activates one dedicated bearer `NGBR_LOW_LAT_EMBB` on the receiving UE with a packet filter on port 2001+i as *remote* port; the filter does not match the stream (the port is the receiver's local port), and the RLC statistics of the traced runs show all bytes of every UE on the default bearer (logical channel 3) | 1150 |
| Default VR rate / fps | 30 Mbps if not given; vrFps constant | 966 |
| Sensor (cyclic) traffic | `UdpClient` with `interval_ms`, `packetsize_byte`, `max_packet` from `[Sensor-to-Server]`; port 30000 | 1330 |
| TCP defaults (unused for UDP traffic) | NewReno, segment 800 B, buffers 131072×3, DelAckCount 1, ECN off | 447 |
| Checksums | disabled (`ChecksumEnabled=false`) | 445 |
| Mid-run events | `[LinkCapacityChange] linkAndCapacity=link;t;kbps` (P2P `DataRate`), `[AppRateChange] cameraApp/sensorApp=link;t;interval_ms` (UdpClient interval) | 1387 |
| KPIs | FlowMonitor (`InstallAll`): throughput = rxBytes·8/(tLastRx − tFirstTx), mean delay, mean jitter, Tx/Rx packets; XML `flowmon-results.xml` | 1368 |

Fps / vrFps and the XR traffic model parameters are those of the 5G-LENA `XrTrafficMixerHelper` preconfiguration `VR_DL1` (TR 38.838 Table 5.1.1.1-1 style video source).
Consequences: one cell, no handover; interference is intra-cell only (one gNB); line-of-sight channel condition fixed (3GPP UMa); antenna and beamforming as above; scheduler and the other settings of the revision in the next table.

## Settings added by the driver patch (configuration file options; defaults reproduce the values above)

| parameter | value used | option |
|---|---|---|
| Channel update period (3GPP channel coherence time) | none for static UEs (one channel realisation per run); **100 ms whenever a UE moves** (equal to the beam-update period of the ideal direct-path beamforming) | `[5GNR] channelUpdatePeriod_ms` |
| Beam update period | 100 ms (5G-LENA `IdealBeamformingHelper` default) | — |
| UE mobility | constant position; constant velocity (per-UE speed, tangential or radial to the gNB); random waypoint (uniform speed range, no pause, square area) | `[Mobility] model, speed_mps, speed_max_mps, speeds_mps, direction, area_m` |
| Independent replications | `RngSeedManager::SetSeed(1)`, `SetRun(k)`, k = 0…9 | `[DEFAULT] rndRun` |
| Traffic sources | 3GPP generic video (60 frames/s, one UDP datagram per frame) between UEs; constant-bit-rate UDP (1500-byte datagrams) in groups with their own rate; cyclic UDP groups (100-byte frames, 1–4 ms) | `[5Gtraffic]`, `[XRtraffic]`, `[Camera-to-UE*]`, `[Sensor-to-Server*]` |
| Per-second sampling of the flow counters | 1 s | `[Sampling] period_s` |
| UE drop | driver default: 10–50 m from the gNB, all around it (uniform in bearing and distance). With `ueSectorDeg=120`: inside the 120° sector in front of the antenna panel — the placement of the 28 GHz cells, of the moving UEs, of the range sweeps (0.9 d … d; d up to 5000 m at 3.5 GHz and 4000 m at 28 GHz; archived sweep up to 2000 m) and of the evaluation service; the static FR1 campaigns use the default drop, which gives the same results there | `[5GNR] ueSectorDeg`, `ueDistance_m` |
| UE motion | inside the sector: constant speed between random waypoints drawn in the drop region, no pause (`model=sector_waypoint`); coverage case: straight lines at constant speed from a drop all around the gNB (`model=velocity`) | `[Mobility]` |
| OFDMA symbols per beam | ns-3 default (load based) | `[5GNR] symPerBeam` |
| Carrier, channel bandwidth, subcarrier spacing | reported runs (3GPP-conformant TDD cells, `conformance.md`): n41 2.6 GHz / 50 MHz / 30 kHz; n78 3.5 GHz / 100 MHz / 30 and 60 kHz; n257 28 GHz / 100 and 200 MHz / 120 kHz. Closed-loop experiments: n78 / 100 MHz / 30 kHz. Mobility, request-versus-delivered and cyclic traffic: n78 / 100 MHz / 60 kHz. Archived grid: 100 MHz at 0.7 / 2.1 / 3.5 GHz with numerology 1–3 (the driver's bandwidth as submitted) | `[5GNR] centralFrequency`, `bandwidth_hz`, `numerology` |
| MAC scheduler | **TDMA proportional fair (`NrMacSchedulerTdmaPF`) in all reported campaigns, the closed-loop experiments and the capacity calibration.** The driver as submitted uses OFDMA proportional fair (`NrMacSchedulerOfdmaPF`); runs with it are archived as a sensitivity result (`ofdma_pf/`). Observation behind the choice (probe runs, 0.7 GHz, numerology 3, two UE drops): with the OFDMA scheduler and one direct-path beam per UE the uplink of 2–4 of the ten UEs received almost no grants although their SINR, MCS and path loss equalled those of served UEs; with the TDMA scheduler all ten UEs were served (100/100, 110/110 and 140/140 Mbit/s delivered) | `[5GNR] scheduler` |
| Beamforming method | `DirectPathBeamforming` (driver default) | `[5GNR] beamforming` |
| TDD pattern | 5G-LENA default: ten flexible slots (`F\|F\|F\|F\|F\|F\|F\|F\|F\|F\|`) | `[5GNR] tddPattern` |
