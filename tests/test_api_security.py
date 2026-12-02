import time

import numpy as np
import pytest
from fastapi.testclient import TestClient
def env(tmp_path):
    keys = {r: generate_key(Role[r], r[:1] + "1") for r in ("viewer", "operator", "admin")}
    s = sensor_cfg("r1