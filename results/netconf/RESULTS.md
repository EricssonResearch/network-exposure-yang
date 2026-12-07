# NETCONF transactional configuration with rollback — paper-ready summary

Set-up: netopeer2 / sysrepo NETCONF server with the final YANG modules of the corpus; a client (ncclient) configures the camera device of the IP-camera model through the candidate datastore. n = 30 repetitions per row (10 for the timeout row).

## Table 1 — Transaction outcomes

| transaction | steps | result | time |
|---|---|---|---|
| complete three-layer model with its control loop | edit candidate → validate → commit | accepted, 1/1; the control loop is present in the running configuration | 21 ms |
| configuration change, confirmed | lock → edit candidate → validate → confirmed commit → confirming commit → unlock | applied, 30/30 | 30 ms (median, six operations) |
| configuration change, confirmation withheld | confirmed commit with a 2 s timeout, no confirming commit | previous configuration restored by the server, 10/10 | 2.04 s after the commit (median) |
| configuration change, cancelled | confirmed commit → cancel-commit | previous configuration restored, 30/30 | 8 ms for the cancel |
| invalid value (frame rate outside 1–90) | edit candidate | rejected by schema validation, running configuration unchanged, 30/30 | 4 ms |

Takeaway: device configuration is transactional — a change is validated against the model before it takes effect, and a change that is not confirmed, is cancelled, or is invalid leaves the previous configuration in place without any action by the orchestrator.

Note: times are medians on the loopback interface with the client library's send-polling interval set to 2 ms (`txn_fastpoll_long.csv`); a single operation takes 3–8 ms at the server (edit 4.6, validate 4.6, confirmed commit 8.4 ms). With the library's default interval of 0.1 s every operation appears to take about 0.10 s (`txn_long.csv`, same outcomes), which is waiting time in the client, not server processing; latencies measured on hardware additionally contain the devices and the links between them.
