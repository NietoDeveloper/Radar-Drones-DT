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
def test_per_sensor_network_rate_limit_and_malformed_input_never_crash():
    s = sensor_cfg("r1", rate_limit_per_s=5.0)
    pipe = Pipeline(settings_for(s))
    ok = sum(pipe.ingest_raw(det_dict(s)) for _ in range(40))
    assert 8 <= ok <= 14 and pipe.stats["rejected_rate"] >= 26  # burst of 2x the rate, then throttled
    for junk in (b"\x00\xff", "[1,2", 42, None, {"sensor_id": 5}, {"sensor_id": "r1", "t": "now"}, [], "null"):
        assert pipe.ingest_raw(junk) is False
    assert isinstance(Detection.model_validate(det_dict(s)), Detection)
