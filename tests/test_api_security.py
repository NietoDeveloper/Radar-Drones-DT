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
