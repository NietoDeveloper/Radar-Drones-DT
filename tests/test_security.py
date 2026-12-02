import json
import time

import pytest

from sdt_radar.models import Detection
from sdt_radar.pipeline import Pipeline
from sdt_radar.security import (
    ApiKeyStore,
    AuditLog,
    AuthLockout,
    RateLimiter,

    generate_key,ded_memory():
    forged["sig"] = sign(b"wrong-secret", forged)
    assert not pipe.ingest_raw(forged) and pipe.stats["rejected_bad_signature"] == 1
    old = det_dict(s1, t=time.time() - 3600)
    old["sig"] = sign(secret, old)
    assert not pipe.ingest_raw(old) and pipe.stats["rejected_skew"] == 1  # captured long ago, replayed late
    assert pipe.ingest_raw(det_dict(s2))  # unsigned sensor is fine when signatures are not globally required
    actions = [r["detail"]["reason"] for r in pipe.audit.tail() if r["action"] == "ingest_rejected"]
    assert {"signature already used", "signature required", "signature mismatch"} <= set(actions)
    assert AuditLog.verify(tmp_path / "audit.jsonl").ok


def test_require_signatures_globally_and_fail_closed_on_missing_secret(monkeypatch):
    s = sensor_cfg("plain-1")
    pipe = Pipeline(settings_for(s, ingest={"require_signatures": True, "udp_port": None, "tcp_port": None}))
    assert not pipe.ingest_raw(det_dict(s)) and pipe.stats["rejected_unsigned"] == 1  # no secret configured
    monkeypatch.delenv("SDT_NOPE", raising=False)
    with pytest.raises(ValueError, match="signing secret not found"):
        Pipeline(settings_for(sensor_cfg("x", hmac_secret_env="SDT_NOPE")))  # never silently unsigned


def test_per_sensor_network_rate_limit_and_malformed_input_never_crash():
    s = sensor_cfg("r1", rate_limit_per_s=5.0)
    pipe = Pipeline(settings_for(s))
    ok = sum(pipe.ingest_raw(det_dict(s)) for _ in range(40))
    assert 8 <= ok <= 14 and pipe.stats["rejected_rate"] >= 26  # burst of 2x the rate, then throttled
    for junk in (b"\x00\xff", "[1,2", 42, None, {"sensor_id": 5}, {"sensor_id": "r1", "t": "now"}, [], "null"):
        assert pipe.ingest_raw(junk) is False
    assert isinstance(Detection.model_validate(det_dict(s)), Detection)
