"""Usable Powerwall capacity: the single source for the agent, optimizer and model builder.

TEMPORARY, 2026-12-22: Tesla has limited this Powerwall 2 to 50% energy because of a cell
defect and will replace it (up to 12 months). It delivers ~6 kWh over a full cycle.
WHEN REPLACED: set USABLE_KWH back to NOMINAL_KWH (or the new unit's figure), and change the
matching `usable_kwh` values in config/configuration.yaml and config/automations.yaml, then
deploy those with ../deploy_ha_config.sh.
"""

NOMINAL_KWH = 13.5
USABLE_KWH = 6.0
