import json

import numpy as np
import pytest

from sdt_radar.ingest import JsonlRecorder, parse_payload, read_jsonl, replay
from sdt_radar.models import Detection, TargetClass, TrackStatus, encode_iq
from sdt_radar.pipeline import Pipeline