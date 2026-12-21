#!/usr/bin/env python3
"""Capacity wiring: every consumer uses battery_spec, and less capacity means faster drain."""
import re
from datetime import datetime
from pathlib import Path

import battery_spec
import build_models
import energy_agent as ea
import optimizer


def test_all_python_consumers_share_the_value():
    k = battery_spec.USABLE_KWH
    assert ea.USABLE_KWH == optimizer.USABLE_KWH == build_models.USABLE_KWH == k
    assert optimizer.OptParams().capacity_kwh == k


def test_ha_templates_match():
    cfg = Path(__file__).resolve().parent.parent / "config"
    for name, count in (("configuration.yaml", 2), ("automations.yaml", 2)):
        vals = re.findall(r"set usable_kwh = ([\d.]+)", (cfg / name).read_text())
        assert len(vals) == count, (name, vals)
        assert all(float(v) == battery_spec.USABLE_KWH for v in vals), (name, vals)


def test_projection_uses_capacity(monkeypatch):
    state = {"battery": {"soc_pct": 50, "reserve_pct": 5}, "home_load_kw": 0.0,
             "solar": {"current_kw": 1, "forecast_this_hour_kwh": 1, "forecast_remaining_kwh": 1.5},
             "is_peak_month": True}
    monkeypatch.setattr(ea, "_cycle_context", {"state": state})
    monkeypatch.setattr(ea, "USABLE_KWH", 6.0)
    assert ea._compute_projected_3pm(datetime(2026, 12, 22, 10))[1] == 75   # 3.0 + 1.5 of 6
    monkeypatch.setattr(ea, "USABLE_KWH", 13.5)
    assert ea._compute_projected_3pm(datetime(2026, 12, 22, 10))[1] == 61


if __name__ == "__main__":
    import sys
    import pytest
    sys.exit(pytest.main([__file__, "-q"]))
