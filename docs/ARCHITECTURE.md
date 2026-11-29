# Architecture (v2)

## 1. Goals and non-goals

**Goals:** ingest detections from heterogeneous sensors; keep one coherent picture of every airborne
target (tracks); tell drones from birds; alert on protected zones; record everything; serve a r

```
sensor ─► [edge forwarder: sign · batchkeeps the sensor position and, if present, the radial velocity with
     its noise for Doppler-aided updates.s, body
| `logsetup.py` | Text/JSON logging wits
| Decision | Reason / measurement |
|---|---|llowing tentative/coasting tracks produced false confirmations and ghosts |