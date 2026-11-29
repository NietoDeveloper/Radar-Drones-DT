# Roadmap

Delivered work is recorded in [CHANGELOG.md](../CHANGELOG.md). This plan is ordered by risk reduction first,
features second; it is a plan, not a commitment.

## v2.0 — delivered

IMM tracker, Doppler-aided updates, bearing-only (EO/IR / acoustic / DF) fusion; hashed API MM; adaptive process noise per class (birds vs drones).
* Adaptive per-measurement covariance from SNR; association with class and RCS likelihoods.
* Track-to-track fusion for sensors that only expose their own tracks.
* Calibrated existence probability (replace the heuristic `confidence`).

## v3.0 — scale and advanced sensing
* Replays of recorded data are the regression suite for tracker tuning.
* Limitations stay documented next to the claims they qualify.
