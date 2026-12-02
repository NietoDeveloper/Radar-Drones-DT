import time

import numpy as np
import pytest
from fastapi.testclient import TestClient
def env(tmp_path):
    keys = {r: generate_key(Role[r], r[:1] + "1") for r in ("viewer", "operator", "admin")}
    s = sensor_cfg("r1
    def make(**api_over):ons", headers=h["operator"], json=big).status_code == 413
        assert c.get("/health", headers={"host": "evil.example"}).status_code == 400  # Host header allow-list
    with make(tls_certfile="/tmp/x.pem", tls_keyfile="/tmp/x.key") as c:
        assert "strict-transport-security" in c.get("/health").headers  # HSTS when TLS is terminated here

eaders=h["admin"], json=sensor_cfg("r9", east=10).model_dump(mode="json"))
        rows = c.get("/api/v1/audit", 


def test_sensor_registration_neveires_auth_unless_public(env):
    make, h, s, _ = env
        while time.time() < end and 'sdt_tracks{status="confirmed"}' not in c.get("/metrics", headers=h["viewer"]).text:
            time.sleep(0.1)
        text = c.get("/metrics", headers=h["viewer"]).text
        assert "# TYPE sdt_tracks gauge" in text and 'sdt_tracks{status="confirmed"} 1' in text
        assert "sdt_detections_received_total 8" in text and 'sdt_sensor_last_seen_age_seconds{sensor="r1"}' in text
        assert "sdt_uptime_seconds" in text and text.endswith("\n")
    with make(metrics_public=True) as c:
        assert c.get("/metrics").status_code == 200
