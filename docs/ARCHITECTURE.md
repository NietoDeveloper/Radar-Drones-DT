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
| 5 hits to confirm | 4-seed test: false tracks 3.5 → 1.0 per run, accuracy unchanged |
| Hashed API keys, roles, lockout, WS tickets | No plaintext secrets at rest; least privilege; no keys in URLs |
| Drop-oldest back-pressure | A slow 
_lin` in `tracking/meas.py` and a conversion branch in `fusion/measurement.py` |
| A classifier (CNN) | Implement `practly this) |
