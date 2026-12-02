import json

import numpy as np
import pytest

from sdt_radar.ingest import JsonlRecorder, parse_payload, read_jsonl, replay
from sdt_radar.models import Detection, TargetClass, TrackStatus, encode_iq
from sdt_radar.pipeline import Pipeline
from sdt_radar.radar import RADAR_rgetClass.bird and a.state == "open" for a in alerts if a.level.value == "critical" and a.risk > 0.5)
    for sc in scores:
        assert sc.detection_rate >= 0.97
        assert sc.false_track_ids <= 3=250.0)
    assert score.detection_rate > 0.95
    m = pipe.metrics()