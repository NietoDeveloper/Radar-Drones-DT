# Operations guide

## 1. Deployment

| Option | Command | Notes |
|---|---|---|
| Virtualenv | `pip install . && sdt-radar serve --config /etc/sdt-radar/radar.toml` | Simplest; runs on one core of any Linux/macOS/Windows host with Python ≥ 3.11 |
| systemd | unit below | Restarts on failure, journald logs |-p 9100:9100/
   address without keys.
## 5. Storage, retention, backups

## 8. Upgrade and compatibility

The API is versioned under `/api/v1` 