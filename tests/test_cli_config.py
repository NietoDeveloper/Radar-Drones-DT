import json

import pytest

from sdt_radar.cli import main
from sdt_radar.config import Settings, load_settings


def test_budget_catalog_and_version(capsys {"coast_after_s": 5, "max_coast_s": 2}})  # inconsistent
    with pytest.raises(Exception):  # noqa: B017
        Settings.model_validate({"unknown_section": {}})  # typos are errors, not silently ignored
    with pytest.raises(Exception):
        out.append("[[sensors]]\n" + "\n".join(
            f'{k} = "{v}"' if isinstance(v, str) else f"{k} = {v}" for k, v in x.model_dump(mode="json", exclude_none=True).items()) + "\n")
    return "\n".join(out)
