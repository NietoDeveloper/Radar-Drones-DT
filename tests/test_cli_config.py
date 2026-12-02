import json

import pytest

from sdt_radar.cli import main
from sdt_radar.config import Settings, load_settings
 else f"{k} = {v}" for k, v in x.model_dump(mode="json", exclude_none=True).items()) + "\n")
    return "\n".join(out)
