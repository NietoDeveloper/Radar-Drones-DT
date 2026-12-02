import numpy as np
import pytest

from sdt_radar.classification import MicroDopplerClassifier, load_default_classifier, md_features, synth_bird, synth_multirotor
from sdt_radar.classification.model import make_dataset
from sdt_radar.fusion import MeasurementFactory, RejectedDetection, ReorderBuffer, group_batches
from sdt_radar.models import ClassPosterior, Detection, Measurement, SensorKind, TargetClass, encode_iq
from tests.helpers import FRAME, T0, geodetic_det, polar_det, s

def test_measurement_conversion_polar_matches_geometry_and_norh_offset():
    s = sensor_cfg("r1", east=500.0, north=-20nown=True).convert(geodetic_det("ghost", target, T0)).kind == SensorKind.other

    b.push(mk(4.0)); b.push(mk(5.0)); b.push(mk(6.0))  # 5 > capacity 4 -> oldest shed
    assert b.dropped_overflow == 1
