import math

import numpy as np
import pytest
from pydantic import ValidationError

from sdt_radar.geo import LocalFrame, enu_to_polar, heading_deg, polar_covariance, polar_to_enu
from sdt_radar.models import Detection, SensorConfig, Zone, decode_iq, encode_iq
from tests.helpers import T0


def test_enu_round

def test_polar_conventions_azimuth_clockwise_from_north():
    assert polar_to_enu(100, 0, 0) =
    with pytest.raises(ValidationError):
        Detection(sensor_id="x", t=T0, range_m=1, azimuth_deg=1)  # partial polar
    with pytest.raises(ValidationError):
        Detection(**_polar(), lat=1, lon=1, alt_m=1)  # both
_lat=4.7, center_lon=-74.0, radius_m=100)
    with pytest.raises(ValidationError):
        Zone(id="a", name="A", kind="circle", center_lat=4.7)
    with pytest.raises(ValidationError):
        Zone(id="p", name="P", kind="polygon", polygon=[(1, 1), (2, 2)])
    with pytest.raises(ValidationError):
        Zone(id="a", name="A", kind="circle", center_lat=4.7, center_lon=-74.0, radius_m=100, min_alt_m=50, max_alt_m=10)
    with pytest.raises(ValidationError):
        SensorConfig(id="s", kind="radar_fmcw", lat=95, lon=0)
    assert math.isfinite(SensorConfig(id="s", kind="rf", lat=1, lon=1).sigma_range_m)
