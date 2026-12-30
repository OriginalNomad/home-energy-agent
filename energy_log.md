# Energy System Control Log

## 2026-12-30 (session — can a full Powerwall 3 replace the failing SolarEdge inverter?)

- **Inverter:** user reports it stopped generating again (30 Dec). Service requested from the original solar installer. Not checked in HA.
- **Supplier reply:** Tesla's warranty replacement is a 3AC by default; the supplier says it can get the full Powerwall 3 (with solar inverter) at no extra cost, plus $500 to rewire the solar into it. States a 5 kW export limit.
- **Finding: viable, conditionally.** AU datasheet for the full Powerwall 3: 20 kW DC solar input, 3 MPPTs, 60–550 V DC, 26–30 A. Tesla lists third-party optimisers wired to it as not compatible, so the 17 SolarEdge optimisers must come out of circuit. 17 panels in one string would be ~700 V (Voc ~41.5 V, from sibling LG models), so at least two strings are needed. Whether the $500 covers this is unconfirmed.
- **SolarEdge:** closed its Australian operation (SolarQuotes, 5 Nov 2026); warranty support continues remotely. Quoted inverter warranty runs to ~Sep 2029.
- **Rebate:** CER bases it on installation date. Factor 5.7 from 1 Jan 2027 (matches the quoted $2,812); further cuts announced for 1 Mar and 1 Apr. The supplier's answer covers earlier batteries, not the clause's wording about other PV.
- **Open:** Ausgrid's single-phase export limit (secondary sources say up to 10 kW; the standard could not be opened); 5 kW or 10 kW configuration.
- **Inverter fault identified (user photos, 30 Dec): error 2x19, isolation fault, still present after a restart.** R iso 274.9 kOhm; SolarEdge's guide trips single-phase inverters below 600. Location 100% = DC- end of the string, i.e. around the last optimiser/panel (#17 from DC+, accuracy +/-1) or the DC- cable run. 8 of 17 optimisers reporting; meaning unclear so soon after a restart.
- **Correction to the above:** the fault may be in the panels, optimisers or DC wiring, not the inverter (the guide also lists an internal inverter fault). A Powerwall 3 has its own isolation monitor, so a roof-side fault would carry over. Find and fix it first, or make it part of the rewire scope.
- April 2026 zero output was invoiced as a Wi-Fi service call; no evidence it was this fault.
- **Supplier's second reply (30 Dec):** the full Powerwall 3 is now a *request* to Tesla (allocated to select warranty customers), not secured; buying the Expansion only "may" help. $500 rewire "at this stage", assumes no roof work; optimiser removal still to be confirmed, restringing not addressed. No fault finding or commitment on insulation testing; wants the solar installer to fix the fault first. 10 kW export possible if solar is wired into the Powerwall 3, subject to network approval. Offers a quote line item locking the ~$2,810 rebate whatever the install date, for customers who proceed "over the break" (no end date given). Says clause 12(b) does not apply, by email only.
- **Warranty check:** supplier says a fresh 10 years. Tesla's AU/NZ warranty (effective 6 May 2026) gives a replaced unit the remainder of the original period, subject to local law. Needs Tesla's written confirmation; the Expansion is a new purchase. Tesla's own Powerwall 2 replacement page refused automated access, so not read.
- No decision made. No rule, config or agent changes.

## 2026-12-29 (session — Powerwall 3 replacement: is a second unit worth $7,000?)

- **Offer (user):** free Powerwall 3 for the faulty Powerwall 2, or two units for $7,000. No decision made. Read-only session: no rule, config or agent changes.
- **Demand window:** on 146 recorded peak-month days, house need net of solar 3–9pm was median 3.0 kWh, p90 5.2, max 7.4. About 10.8 kWh is available from one healthy unit at 85% down to 5%, so it covers every day; at today's ~4.8 kWh, 19 days would fall short. EV excluded.
- **Value of unit 2 (replay of half-hourly data 6 Jun–29 Dec, perfect foresight, so an upper bound):** ~$15–22 with no battery export; ~$67–103 with export at 5 kW; up to ~$215 with 10 kW export and Oct's spikes. Roughly $25–40 / $120–180 / up to ~$380 a year, scaled by 12/6.8. Assumes 89% round trip, 2c/kWh wear, EV excluded; Jan–May not observed.
- **Models (Tesla AU datasheets):** 3AC = 5 kW in/out, no solar input; 3AC + Expansion = 27 kWh but still 5 kW; two 3AC = 10 kW; full Powerwall 3 up to 11.04 kW out, 5 kW charge. An installer bulletin says the 3AC is the default replacement.
- **Control:** community projects report local mode/reserve writes and direct charge/discharge power commands on Powerwall 3, but firmware 27.x reportedly refuses the power command locally (Tesla cloud only). Not tested here.
- **Quote received 29 Dec (installer email):** the paid item is a 13.5 kWh **Expansion pack** fitted with the Powerwall 2 replacement (27 kWh total), not a second Powerwall. An Expansion adds no power, so on a 3AC the system stays 5 kW; the replay's best case for that is ~$25 a year without battery export, ~$120 with. The email describes a 10 kW Powerwall 3; the replacement model is not confirmed in writing.
- **Quote PDF (valid to 28 Jan 2027):** $10,812 less $2,812 federal rebate = **$8,000 payable at completion**; $6,992 only after a separate $1,008 NSW VPP rebate. Installer's own model: **$4.63 a year saving, NPV −$6,881** (flat 35c/2c tariff, not Amber). The replacement model is not named. Estimated install 8–24 weeks from acceptance, not guaranteed; rebate changes before install are passed on to the owner. Clause 12(b)(iii) has the owner warrant that no STCs were ever created for any other PV at the property, which the 2017 solar may breach (liability: the $2,812). Amber's VPP rebate route requires SmartShift onboarding, which conflicts with own control.
- **Planned heat pump (user):** hot water plus winter underfloor heating. Replay with assumed loads (3 kWh/day hot water at midday all year; 10/20/30 kWh/day heating Jun–Aug; prices capped at 60c; perfect foresight; Jan–May filled from similar months). Extra value of the Expansion per year:
  - Heating kept out of 3–9pm: ~$35–48 without battery export, ~$115–165 with; roughly the same as with no heat pump.
  - Heating run mornings and 3–9pm at 20–30 kWh/day: ~$155–185 without export, ~$235–305 with. Mostly avoided demand charges.
  - So the control priority is keeping the heat pump off 3–9pm. Real heat load, cold snaps and any Daikin heating it replaces are not modelled. It should be wired on the house side of the Powerwall CT (unlike the Zappi) and have a local control interface.
- **Gas heating demand (hydronic slab, currently a gas boiler; replaces the assumed loads above):** 19 billing periods, Nov 2016–May 2025 with gaps; no winter bill found after Aug 2023. Winter quarter (May–Aug) 350–486 MJ/day, summer 22–45. Fit to Sydney daily temperature: ~30 MJ/day base + ~99 MJ/day per °C below 16.5 (R² 0.97).
  - At an assumed 80% boiler efficiency and COP ~4: a typical Jun–Aug needs ~96 kWh heat/day, ~23 kWh electricity/day; ~2,900 kWh electricity a year. Coldest days ~155–200 kWh heat. 2026 was mild (~17 kWh/day modelled).
  - Expansion value, today's control, 2026 weather / 1.5°C colder (near typical): 3–9pm lockout $41 / $46 a year; flat 24 h running $45 / $90; mornings + 3–9pm $182 / $177. One battery covers most of the window even without a lockout.
  - Modelled heat pump running cost ~$500 a year against roughly $1,700 of heating gas at 2023 prices (~3c/MJ, estimated from the bill's average daily cost).
- **Tesla email 22 Dec:** offers reimbursement for savings lost to the 50% limit until replacement.
- **Checked:** `./deploy_ha_config.sh --check` shows no drift, so the 22 Dec capacity templates are live.

## 2026-12-27 (session — EV held on Eco+ at 5.7¢ with the fast threshold at 14¢)

- **Symptom (user):** import ~5¢, fast-charge threshold 14¢, but the Zappi reverted to Eco+.
- **Observed:** 13:00 (5.8¢, FIT −1.7¢, battery 92%, EV 71%) and 13:30 (5.7¢, FIT −1.8¢, battery 100%, EV 72%, target 90%) both fired `ev_case6_negative_fit_solar_dump`. At 13:30 the Zappi was on Fast and the agent put it back to Eco+. Settings were read correctly.
- **Cause:** the negative-FIT rule (Rule 19) was evaluated before the fast threshold. The battery-full Eco rule had the same ordering fault.
- **Fix:** `ev_ultra_cheap` now runs before both solar rules, only while EV SoC < target. Demand window and below-minimum rules still come first. Above the threshold or at target, the solar rules are unchanged. Rule 4 table and Rule 19 updated; the table had also been missing the battery-full rule.
- **Tests:** decision 300 passed (8 new checks) + the known Rule 37 failure. Optimizer suite not run (no numpy on this Mac; optimizer unchanged).

## 2026-12-22 (session — fast overnight drain: not the EV; Powerwall may be holding ~6 kWh, not 13.5)

- **Question (user):** battery drained 7pm–midnight on 21 Dec with the EV plugged in; was it feeding the EV?
- **EV ruled out (HA history screenshots; no direct Pi access):** EV drew ~1.38 kW from 21:02 (Zappi Eco+ → Eco). Battery output stayed equal to house load with no step when the EV started; Powerwall grid CT ~0. Mode self_consumption, SmartShift off. The EV ran on grid power.
- **Finding:** SoC fell ~91% → 5% (Tessie) from 19:00 to 23:42 while delivering only ~5 kWh. Implied full capacity by segment, read by eye off graphs: ~5.5–6.5 kWh. Charging agrees: 15:00–15:09 at ~3.5 kW took SoC 91 → 100% (~0.5 kWh for 9%).
- **Possibly recent:** autonomous charges at a nominal 5 kW gave ~14–15% per 30 min on 30 Jul and 4 Dec, which fits ~13.5 kWh or more. Power on those dates is assumed, not measured. Not yet confirmed from `energy_log.db` or the gateway's capacity sensor.
- **Tesla app check (user):** 6.6 kWh discharged on 21 Dec, a day it went 100% → 5%; most other recent days ~7.5 kWh; 14 kWh on 22 Feb 2026. Strongly supports real capacity loss since February. Onset date unknown, so the "possibly recent" inference above is weak. Daily totals are not capacity by themselves (partial or multiple cycles).
- **Impact if confirmed:** `USABLE_KWH = 13.5` (agent, optimizer, build_models, configuration.yaml) overstates stored energy about 2x, so survival and overnight projections are optimistic. Not changed.
- **Correction:** "EV physically cannot draw from the battery" is too strong. It holds while the battery is not exporting past its CT; an exporting battery could feed the EV.
- **Resolved (Tesla app notice, user screenshot):** this Powerwall 2 is in a subset that may have a cell defect. Tesla has applied a **50% energy limit** and will replace the unit free; may take up to 12 months. Contact PWNoticeANZ@tesla.com. Date the limit began is unknown.
- **Capacity change (merged to main 22 Dec; HA templates still need `./deploy_ha_config.sh`):** `USABLE_KWH` 13.5 → 6.0 in new `agent/battery_spec.py`, used by the agent, optimizer and build_models; matching `usable_kwh` in 2 HA templates and 2 automations. Rule fixtures stay pinned to 13.5. Tests: decision 292 passed + the known Rule 37 failure, optimizer 34, build_models 11, new capacity tests 3.
- **Not solved by it:** the pre-3pm target is a percentage (85%), now ~5 kWh rather than ~11.5. High-use or low-solar peak days can run out before 9pm. Rule 38 also asks for up to 85% (was ~78% in simulation) on nights with no cheaper slot ahead.

## 2026-12-17 (session — Wi-Fi reset: Powerwall and Zappi access re-verified)

- **Outage:** home Wi-Fi devices dropped ~12:50 on 16 Dec. Zappi telemetry froze at 12:50 until 09:57 today; the local Powerwall gateway was unavailable until ~09:03 (brief drop 09:06–09:09). The Pi is wired and kept its reserved address.
- **Powerwall, verified:** gateway back on its reserved address, local sensors live. Agent commanded a 39% reserve at 10:00; Tessie read back 39% and the battery charged at ~1.65 kW. `connected_to_tesla: off` predates this (known unreliable).
- **Zappi, verified but slow:** Eco+ → Eco → Eco+ confirmed by reading myenergi's cloud directly (car unplugged). Commands took ~110 s and ~220 s to land. Left in Eco+. HA history suggests ~1–2 min delays before the outage too.
- **Incident:** every Eco+ command from 15:00 on 16 Dec was lost because the Zappi was offline. Polestar reported charging until 17:57; session energy rose 9.47 → 17.48 kWh over the gap. The EV therefore charged ~3 h inside the demand window (~1.4 kW, Eco). Grid share unknown: the Zappi/Harvi readings were frozen.
- **Lesson:** the myenergi integration sets HA's mode optimistically after sending. A mode shown in HA straight after a command is not proof; `zmo`/`cmt` in the cloud status is (`cmt` 254 = no command pending). Frozen telemetry also still looks live in HA.
- **Not recovered:** Meross hub, both Meross thermostats and the presence sensor did not answer on their reserved addresses; Sonos unavailable. The Pi's own Wi-Fi is disconnected, and `sonos.advertise_addr` in `configuration.yaml` points at that Wi-Fi address.
- No config or rule changes.

## 2026-12-12 (session — battery entered demand window at 59%; Rule 43)

- **Symptom (user, 14:41):** dashboard "Goal by 3pm: 59%", equal to SoC and reserve, "on track"; no grid charge to 85% before 3pm.
- **Card (display only):** the Battery Forecast & Control card (storage dashboard `lovelace.energy_dashboard`, not in repo) sets `goal_soc = reserve if reserve > 20`. Since Rule 31 the reserve chases SoC + 6, so the "goal" always looks like current SoC. It also reads `sensor.solaredge_current_power`, which no longer exists (SolarEdge ONE migration), hence "solar unreliable — 0 kW". The agent's own goal_3pm_soc was 85 all day and it read solar correctly (2.67 kW at 13:30). Card not yet fixed.
- **Real cause:** `peak_solar_will_cover` counted the whole day's remaining solar (10–14 kWh), most of it after 3pm, so kwh_needed_85 = 0 from 11:30 and the deadline escalation never fired. At 14:00 its hold branch cleared reserve to 5% and the battery discharged before the window. Shadow LP said charge to 100% four times.
- **Fix (Rule 43):** peak deadline maths count only corrected solar forecast before 3pm (`forecast_before_deadline_kwh`); in the sponge window `peak_solar_will_cover` keeps a gentle charge instead of clearing reserve. Replay tests of the 11:30 and 14:00 cycles now charge (14:00 → autonomous).
- **Tests:** 292 passed, 1 pre-existing Rule 37 failure (also fails on main). Optimizer 34/34.
- **Not done:** no live charge today (inside the window it would set the month's demand peak).

## 2026-12-11 (session — Rule 42 broadened: solar surplus soak)

- **Incident:** Battery stalled at 88% again, exporting 2 kW surplus solar at FIT = 7¢ while demand-window prices were 25¢. Rule 42 (deployed yesterday) didn't fire because FIT was positive (threshold was ≤ 0¢).
- **Root cause:** The FIT ≤ 0 threshold was too narrow. At FIT = 7¢ with forward prices at 25¢, storing surplus solar (free energy) to avoid 25¢ import is clearly better than exporting at 7¢.
- **Fix:** Broadened Rule 42 from `fit_price ≤ 0` to `fit_price < next_expensive` (max forward price in 6h lookahead). Renamed `NEGATIVE_FIT_SOAK` → `SOLAR_SURPLUS_SOAK`, rule fired `negative_fit_solar_soak` → `solar_surplus_soak`. Added whitelist `_RULE42_OVERRIDABLE` = {target_met, peak_target_met, peak_on_track} to avoid overriding legitimate holds (wait_for_cheap, solar_will_cover, etc.). Also works around Tesla firmware "Optimized Charging" which prevents solar absorption in self_consumption mode.
- **Tests:** 282 passed, 1 pre-existing Rule 37 failure. 7 Rule 42 tests (3 new: positive FIT fires, high FIT doesn't fire, existing updated).
- **Also noted:** HA security advisory — update to 2026.12.2 for critical orjson vulnerability.

## 2026-12-10 (session — Rule 42 negative FIT solar soak)

- **Incident:** Battery stalled at 85% from 9am to 3pm while exporting solar surplus at FIT = −1¢. Agent fired `target_met` → hold because SoC equalled `grid_target_pct` (85%). Five+ hours of ~3.5 kW surplus exported at a loss.
- **Root cause:** No rule to charge the battery above the demand floor when FIT is at or below zero. The EV already had `ev_case6_negative_fit_solar_dump`, but nothing equivalent for the battery.
- **Fix (Rule 42):** Post-verdict override — when FIT ≤ 0 and solar exceeds home load, override any hold to charge to 95% (`PRACTICAL_MAX_PCT`) in self_consumption mode. Kill-switch: `NEGATIVE_FIT_SOAK = False`.
- **Also noted:** Solcast "actual" reading showed 0 W at 14:53 despite 4.28 kW at 14:30 and clear grid export of −3.54 kW. Likely a Solcast HA integration sensor issue, not agent-related (agent reads `sensor.solar_power_w` from Powerwall gateway directly).
- **Tests:** 281 passed, 1 pre-existing failure. 5 new Rule 42 tests added.
- **Deployed:** Pending.

## 2026-12-10 (session — Billing tab broken after HA restart; data extended to Nov 2026)

- **Symptom (user):** every card on Energy Agent → Billing showed broken sensors.
- **Cause:** `sensor.billing_monthly_data` is push-only (REST `POST /api/states` from `billing_data.py`),
  so it vanishes on every HA restart. HA restarted 07:38 for PR 2; the only cron was daily 02:15, so the
  tab would have stayed broken until the next morning. Not related to PR 2's grid sensors or any entity
  rename; the view references only `sensor.billing_monthly_data` + the `billing_*` input helpers.
- **Fix:** `billing_data.py --if-missing` exits if the sensor already exists; Pi cron now runs it hourly
  (daily 02:15 full run kept), so the tab self-heals within an hour of any restart.
- **Data:** `HISTORICAL_BILLS` extended Aug–Nov 2026 from the Amber bill PDFs (each month reconciles to
  the bill total to the cent). Aug $130.95, Sep $88.06, Oct $60.65, Nov $90.15 (Nov demand $15.40 @ 1.30 kW).
- **Estimate fix:** current-month demand estimate used $5.15/kW; bills show $11.85–12.25/kW. Now 11.85.
- **Still manual:** each new month's bill must be added to `HISTORICAL_BILLS` (Dec 2026 arrives ~4 Jan).

## 2026-12-10 (session — Rule 41 overnight grid charge)

- **Incident:** battery grid-charged from 00:05 to ~02:00 at ~70% SoC (user noticed; new behaviour).
- **Cause:** yesterday's Rule 41 change (`0ff146a`, live via the Pi's git pull). `peak_solar_will_cover`
  became a self_consumption charge to 80% with no daylight gate. After midnight Solcast "remaining today"
  resets to the full sunny day → rule fires → reserve = SoC+6 → ~1.7 kW grid charge to 80%. Reproduced in
  simulation: new code charges from 00:05, pre-Rule-41 code holds every cycle. Real grid import (no solar,
  Zappi can't feed the battery); unrelated to PR 2's sensor fix. Storm Watch/TBC not checked (no app access)
  but not needed to explain timing, rate or the 80% stop.
- **Fix:** charge only while `solar_now > home_load_kw`, else hold. Rule 37 top-up still applies to the
  solar-soak charge. Tests updated for Rule 41's intended daytime behaviour; regression test added.
  273 pass, 1 pre-existing Rule 37 failure.

## 2026-12-09 (session — energy flow display showed EV-bound solar as grid export)

- **Symptom (user):** Power Flow card showed EV 1.6 kW *and* grid export 1.6 kW; "Grid Charging" graph
  also showed export. Reality: solar surplus → EV, nothing exported.
- **Root cause:** every grid figure on the dashboard comes from the Powerwall grid CT
  (`sensor.tesla_powerwall_2_site_power`, and the Energy dashboard's `site_import`/`site_export`). The Zappi
  is wired upstream of that CT (topology established 2026-07-31), so solar leaving the Powerwall branch to
  feed the EV crosses the CT and is reported as export. The meter sees ~0. Same blind spot in reverse
  for EV grid import (already known). Not a sensor fault — wrong sensor for a whole-site question.
- **Fix (PR, not yet deployed):** new template sensors `sensor.site_grid_power_w` (= Powerwall CT + Zappi
  `power_charging`), `site_grid_import_w` / `site_grid_export_w`, `site_total_load_w` (house + EV); `integration`
  kWh sensors `site_grid_import_energy`, `site_grid_export_energy`, `ev_charging_energy` for the Energy
  dashboard. Card reference in `dashboards/energy_flows_card.yaml` (grid → `site_grid_power_w`,
  `home.subtract_individual: true`). Agent control logic untouched.
- **Deploy notes:** `integration` YAML sensors need an HA **restart** (deploy script only reloads); restart
  outside 3–9 pm. Energy dashboard grid source + EV device must be switched in the UI; new stats start
  from zero (old Powerwall history stays under the old sensors).
- **Seen in the retired Mac HA's energy config (Jul snapshot):** solar source listed twice — would
  double-count solar in the Energy dashboard. Check on the Pi.
- Entity IDs taken from the retired Mac HA's entity registry (Jul) — confirm they match the Pi.

## 2026-12-09 (session — Rule 41: firmware Optimized Charging workaround)

- **Incident: Powerwall exporting 4 kW solar at 77% SoC, battery idle.** Clear summer day, 4.5 kW solar, `self_consumption` mode, reserve 5% — but `charging: off`, `battery_power: 0 kW`. User reported 0W into battery.
- **Diagnosis:** Tesla firmware update introduced "Optimized Charging" (visible in Tesla app: "Powerwall will finish charging later"). No toggle to disable. Firmware also capped `backup_reserve_percent` at 80% (was unlimited).
- **Immediate fix:** Manually set reserve to 80% via Tessie API → battery started charging at ~1.67 kW from solar, export dropped from 4.08 kW to 2.07 kW. Battery reached 80% within ~20 minutes.
- **Code fix (Rule 41):** `peak_solar_will_cover` changed from hold to gentle self_consumption charge with `target = min(deadline_target, 80)`. Added `MAX_BACKUP_RESERVE_PCT = 80` constant. `set_powerwall_reserve()` now caps client-side.
- **Known gaps:** 80→85% relies on Powerwall absorbing solar above reserve naturally. Autonomous export guard weakened (reserve=100 → capped to 80). Both to be monitored.
- **Connected_to_tesla: off** was also observed but was not the cause (confirmed by user: not thermal, not connectivity — it was the firmware feature).
- Deployed to Pi, committed and pushed.
- **Post-fix observation:** Powerwall charged past 80% reserve to 87%+ from solar — Optimized Charging firmware caps the API setpoint at 80% but does not block self_consumption solar absorption above it. The 80→85% gap concern is a non-issue.
- **Demand window analysis (all months Jun-Dec):** Solar covers demand window load until ~18:30 in Dec (summer) down to ~15:30 in Jun/Jul (winter). Even at p95 worst-case, no month needs more than 65% SoC at 3pm — the 85% target has 20%+ headroom every month. Worst single day: Aug 9 (6.7 kWh deficit, 65% needed). Decision: **keep 85% target** — solar fills it for free on good days, and the data will improve through Jan/Feb before any change.
- **EV as solar soak:** User manually set Zappi to Eco+ to absorb surplus after battery fills. Summer profile makes this the primary value play — every kWh to the EV beats 1¢ FIT export.

## 2026-12-04 (session — Rule 40: home load floor + deadline charge latch)

- **Incident: battery 63% at 3pm, target 85%.** Partly cloudy day — strong sun (4+ kW) one moment,
  cloud (0.8 kW) the next. Two root causes identified:
  1. **Net solar projection used overnight baseline load** (0.67 kW at 7am vs ~1.5 kW daytime average),
     overstating net solar by ~7 kWh → `kwh_needed_85=0` → agent held all morning.
  2. **No hysteresis on autonomous charge.** At 13:30 cloud triggered `peak_deadline_autonomous`
     (SoC 31→45%), but 14:00 sun returned → `peak_solar_will_cover` cancelled it. Never charged again.
- **Fix A — `MINIMUM_DAYTIME_LOAD_KW = 1.2`** (Rule 40): floor the home load used in net solar
  projection at 1.2 kW (p10 daytime load). Prevents the overnight baseline from concealing a deficit.
  Actual sensor value still used for drain calculations. Kill-switch: set to 0.0.
- **Fix B — `DEADLINE_CHARGE_LATCH = True`** (Rule 40): once an autonomous deadline charge fires,
  latch it (`peak_deadline_latch_active`) until SoC ≥ 85% or demand window starts. Prevents
  transient sunny cycles from cancelling the charge. Kill-switch: set to False.
- **Tests:** 6 new tests for Rule 40; 7 existing tests updated for the load floor's effect on
  net solar arithmetic. All pass (269 passed, 1 pre-existing failure in rule37).
- **Demand charge note:** 6¢ grid price inside the demand window is NOT a reason to import —
  the charge is a kW ratchet (~$11.55/kW/month), not per-kWh. Any import sets the peak.


## 2026-12-03 (session — watchdog fixed, weather sensors restored, Meross IPs)

- **Watchdog alert "SolarEdge inverter: unknown"** — `sensor_watchdog_morning` still read the deleted
  `sensor.solaredge_current_power`; now `sensor.solaredge_one_current_power`. Deployed, zero drift (`dc11ff7`).
  The long-feared `push_virtual_sensors` drift was moot: the HA container has no python and no `agent/`,
  so that shell_command (and the startup restore automation) never worked on the Pi.
- **Weather sensors missing** (`sensor.weather_*`, 404) — only pushed when the LLM called the weather tool.
  Agent now refreshes them every cycle (`32c4df1`); dry-run on Pi → 506 W/m², 0.0 mm/h, tomorrow "good".
  Same dry-run confirmed Rule 24: 41% at 09:34, `peak_solar_will_cover` hold, no grid charge.
- **Meross:** irrigation battery sensors stuck unavailable after battery swap → reloaded Smart Hub entry,
  all 100%. Mushroom Lamp (.53→.62) and Lamp 01 (.68→.56) had moved IPs; meross_lan was addressing the
  wrong plugs. Hosts updated; DHCP reservations recommended (todo).
- **Dashboards (Home Status):** Security section (4 cameras, quarter-width: Online/Battery/Motion today
  via History Stats helpers `sensor.arlo_motion_today_*` — clips are local on the SmartHub so Aarlo's
  cloud-library sensors are always 0); Irrigation section moved from Garden.
- **SolarEdge ONE "connected but no data"** (stale since 07:38, flat graph): HA's home location was still the
  install default (Amsterdam, 52.3/4.8) with the timezone set to Sydney, so `sun.sun` said night at noon. The
  integration's adaptive scheduler applies ×3 at night → it polled every ~4.9 h all day instead of ~95 min.
  Set HA lat/lon from the agent's `SITE_LATITUDE/LONGITUDE` (not written to any tracked file). Nothing else in
  HA used the location (no Met.no, no sun automations; Solcast has its own site). Manual refresh straight
  after hit SolarEdge's 10/min rate limit (the location change reloaded the entry) → 60 s backoff.
- **Price-spike export analysis (discussion only, nothing changed).** Amber forecast at 11:50: FIT $17.83
  18:30–19:00 (in demand window) and $21.16 / $24.09 21:00–22:00 (just after it; buy $23–27). Maths: full battery
  at 18:00 covers ~5 kWh window load, then ~3.3 kW net export for the spike hour ≈ $75 (+≈$29 if the 18:30 slot is
  used too) vs ~$1–2 replacement + wear. Break-even sell price ≈ 40¢ (20¢ buyback ÷ 0.9 + ~15¢ wear); practical
  trigger ≈ $1/kWh given forecast-spike volatility. **Not executable today**: self_consumption never exports battery;
  autonomous would, but `battery_autonomous_export_safety_net` reverts it in 30 s and the "autonomous only with
  reserve=100%" rule forbids it. Battery-export control (Tessie grid-export endpoint, unverified) + Rule 10 needed.
  Side finding: `get_price_forecast()` labels slots by Amber `nem_date` = AEST interval *end*, so in DST the labels
  read ~1 h early vs local time — check what consumes the labels (todo).
- **SmartShift handoff MVP built (Rule 39)** for tonight's 21:00–22:00 spike: handoff switch + armed switch + start/end
  times; agent Tessie setters no-op while handed off; 19 Powerwall-writing automations gated (tag `# SMARTSHIFT-MVP`),
  `battery_pre_demand_window_reset` deliberately not; refuse inside 3–9pm; 3 h cap; phone prompts to toggle SmartShift
  in the Amber app. Tests 259 + the known Rule 37 failure; handoff check unit-tested (on/stale/off/unavailable/HA down).
  Deployed (backup `20261203-122450`), zero drift. Deploy script now also reloads `input_datetime`. Not yet exercised
  live — first run tonight. 4 orphaned `unavailable` automation entities noticed (long-removed automations; harmless).

## 2026-12-01 (evening — Arlo cameras into HA; non-energy)

- **Integration:** HACS `hass-aarlo` (core Arlo integration was removed in 2023). Logs in as a dedicated
  Arlo account with access granted from the main one (avoids session kick-outs). 2FA = IMAP via a
  Fastmail app password (IMAP read-only) on that account. **Gotcha:** the IMAP login kept failing with
  `Incorrect username, password or access token` until the app password was **typed by hand** —
  pasting was the problem. Tested outside HA with a one-line `imaplib` check first.
- **Devices:** SmartHub VMB4540 + 4× VMC4041PB (Front Porch, Balcony, EV Parking, Courtyard). Created
  one area per camera so they populate HA's built-in Security dashboard. Hid the two Arlo *location*
  alarm panels (`aarlo_location_home`, `aarlo_user_location_home` — both "Aarlo for bills@…" devices,
  not leftovers); SmartHub panel is the one that reflects mode (Armed Away).
- **Home dashboard → Overview:** one section per camera — Online, Battery, Signal (0–5), Clips today,
  Last recording. Backups on Pi: `~/lovelace.dashboard_lights.bak`, `.bak2`.
- **Observed:** a live camera card streams while the Security page is open (Balcony 75→74% in the
  session). `sensor.aarlo_last_*` "unknown" until the first clip after connecting — unverified.
- **Not done:** low-battery alert automation (needs notify-target choice + the `configuration.yaml`
  drift resolved before any deploy). Arlo password was exposed in a screenshot → rotate.

## 2026-12-01 (cont. — unwanted morning grid charge → Rule 24 rewritten)

**Symptom (user, 08:06).** Powerwall grid-charging ~1.3 kW at 23% SoC on a ~19 kWh solar day.
**Cause.** 08:00 cycle fired Rule 24 `peak_solar_cover_survival`: a 20-min 2.4–2.8 kW load (07:37–07:56)
lifted `home_load_30min_average` to 1.45 kW (real load back at 0.4); gross projection 23 − 1.45×2h/13.5 =
1.5% < 5% → charge toward 85% at Rule-31 gentle rate (reserve 29%). Rule 25 wait missed by 1¢
(fwd min 5¢ vs 9¢−5). MPC said hold. Cost ≈ 0.6 kWh ≈ 10¢.
**Fix 1 (646964e).** Pre-10am drain projection nets current solar. Pulled to Pi, ran one cycle 08:11 →
hold, reserve 29→5% (overnight value), grid import ≈ 0.
**Fix 2 (0b2f3c4) — user decision "never grid-charge".** On a solar-covered day (`kwh_needed_85 ≤ 0`)
Rule 24 now always holds (`peak_solar_cover_ride_floor` when it will hit the floor); Rule 25 retired;
Rule 30's ≤12% floor exempted for these holds (`SOLAR_COVERS_HOLDS`). Dry-run on Pi: hold, no commands.
**Found on the way.** `test_decision.py` had crashed at startup since 2026-08-21 (two Rule 37 Phase 2
test names left in the runner) — the suite hadn't run for 3 months. Fixed; 259 pass, 1 pre-existing
failure: `rule37 winter+cheap above floor: top-up toward 95` (returns peak_target_met) — not investigated.

## 2026-12-01 (session — SolarEdge ONE replaces the dead SolarEdge integration)

**Why.** The built-in `solaredge` integration (old monitoring API) had been failing every 10 min
(`Could not retrieve details from SolarEdge API`, config entry `setup_retry`); all `sensor.solaredge_*` unavailable.

**Done.**
- Installed **SolarEdge ONE** (CathalOConnorRH/ha-solaredge-one 0.4.0, already in the default HACS store —
  adding it as a custom repo is refused as a duplicate). OAuth via the Cloudflare tunnel; redirect URL
  `https://agent.sol.io/auth/solaredge_one/callback`. Loaded fine: 17 optimisers, inverter connected.
- Renamed device "Simon Monk" → **SolarEdge ONE**; entity IDs `simon_monk_*` / `services_monk_inverter_*`
  → **`solaredge_one_*` / `solaredge_one_inverter_*`** (inverter device keeps the user's name "MONK - Inverter").
- New **Solar** view on the Energy Agent dashboard (storage-mode, not in repo): today's power, Powerwall
  (5-min avg) vs SolarEdge ONE (stepline), live glance, 14-day daily kWh bars, SolarEdge ONE status/credits.
  Pre-change backup: `~/lovelace.energy_dashboard.bak` on the Pi.
- **Deleted** the old `solaredge` config entry. Agent unaffected — verified it reads `sensor.solar_power_w`
  (Powerwall), not SolarEdge; only a stale warning string and comment named SolarEdge (fixed). CONTEXT.md
  wrongly said the forecast-accuracy check used `solaredge_current_power` (corrected).

**Observed / open.**
- Credit burn: 11 → 20 credits in ~30 min right after setup (~2,000/month budget). Re-check once settled;
  if it stays >~65/day, lower the integration's polling/credit setting.
- SolarEdge ONE consumption/grid sensors just equal production (no SolarEdge meter) — ignore.
- Main Dashboard view still has 5 cards on the deleted `sensor.solaredge_*` entities (now "entity not found").
- `sensor_watchdog_morning` still lists `sensor.solaredge_current_power` → will report it as unknown daily.
  Not changed: deploying would also push pre-existing `configuration.yaml` drift (repo scrubbed the
  `push_virtual_sensors` shell_command path to relative `agent/…` on 2026-08-21; live still has the old
  absolute **Mac** path — likely broken either way). Needs a decision before the next deploy.
- Pre-existing: agent log shows `dashboard helper update failed: 400 … input_number/set_value` each cycle.

**Later the same session.**
- Copied Solar-view cards onto the main Dashboard view; dropped `grid_options: columns: full` from the copied
  apexcharts card (main-view sections span 4 columns, so "full" filled the page). Backup `~/lovelace.energy_dashboard.bak2`.
- "Demand Charge Estimate empty" on 1 Dec = month rollover, not a fault (Nov data intact; Nov final 1.288 kW
  on 11-03 ≈ $14.87, marginal).
- `demand_window_summary.py` now publishes `previous_months` (last 3 calendar months: peak kW, date, status,
  off-peak flag); the card shows a "Previous months" line from it (c216a89). Backup `~/lovelace.energy_dashboard.bak3`.
- Card tweaks: previous months as a list (Sep: $0 / Oct: $0 / Nov: $14.87, oldest first); fixed a strikethrough
  bug — `(~cents) … (~$17+)` was parsed as Markdown `~strike~`, now `≈`.
- Open items moved to `todo.md` → "Finish SolarEdge → SolarEdge ONE cleanup".

## 2026-11-29 (session — Polestar integration auth fix, 1.24.3 → 1.25.0)

**Symptom.** Dashboard EV Charge % unavailable; all `sensor.polestar_7853_*` unavailable since
~2026-11-26 23:15. Entity IDs unchanged — the config entry itself failed to set up:
`PolestarAuthException: Unable to acquire initial token` / `Error getting resume path`.

**Cause.** Polestar migrated Polestar ID login to Keycloak (~26 Nov); pypolestar 1.12.7's auth flow broke.
Fixed upstream in polestar_api **1.25.0** (2026-11-28, pins pypolestar 1.13.0; upstream PR #457).
HACS hadn't refreshed so still showed 1.24.3 as latest.

**Fix.** Installed the 1.25.0 tag manually on the Pi (`custom_components/polestar_api`), backup of 1.24.3 at
`~/homeassistant/config-backups/polestar_api-1.24.3-20261129-100327`. Restarted the HA container ~10:04
(outside demand window). Verified: pypolestar 1.13.0 loaded, no auth errors, `battery_charge_level` = 67%,
`api_connected` = on. HACS may still show the old version until its next repo refresh.

**While it was down:** EV notification templates render "EV at 0%" (`int(0)` default); numeric_state
triggers don't fire on unavailable, so no spurious Zappi → Fast.

## 2026-08-15 (session — Rule 38 price-aware deferral)

**Morning brief.** Last 3 demand windows passed (Aug 12–14). Solar consistently 49% of Solcast forecast
(winter pattern). LP sweep fidelity 100% on 682 cycles; `solar_quantile_k` still inert (mid-winter);
`exec_charge_derate=0.3` still the winter lever but not worth enabling (gains land on easy days).

**Rule 38 made price-aware.** User reported a "weird blip" — overnight insurance charged at 22:30 on Aug 14
with SoC 62% at 19–20¢, when the morning sponge was 9–10¢. The insurance projection was correct (SoC would
have reached ~7% at sponge start), but the rule was price-blind — it charged at the current price regardless
of whether cheaper energy was coming.

Fix mirrors Rule 30's approach: before charging, check `forward_min < price − SURVIVAL_DEFER_MARGIN_C`. If a
cheaper slot exists ahead, defer the insurance (keep the hold) and buy at the cheaper slot. The 5% physical
reserve is the backstop. Kill-switch: `OVERNIGHT_INSURANCE_PRICE_AWARE`.

This closes the most frequent divergence class in the last 48h — all 10 DET↔LP disagreements were Rules 37/38
charging at evening prices while the LP correctly held for the morning sponge. The overnight insurance
instances (6 of 10) will now defer to the cheaper morning slot.

**Impact estimate.** Aug 14's two insurance cycles (22:30–23:00, 62→68% at 19.5¢ avg) cost ~0.8 kWh × 19.5¢ =
16¢. With the fix, the insurance would have deferred to the ~10¢ sponge: same 0.8 kWh × 10¢ = 8¢. Saving ~8¢
per night, or ~$2.40/month.

3 tests added → **265 decision + 25 optimizer + 11 build_models, 1 pre-existing failure** (the
`rule37 winter+cheap above floor` test — separate from this change).

## 2026-08-12 (session — Rule 37 Phase 1+2 live, Rule 38 overnight insurance)

**Rule 37 Phase 1 enabled** (`SEASONAL_DEADLINE_TARGET = True`). First live confirmation at 1:50pm: agent
fired `peak_opportunistic_topup` at SoC 62%, deadline_target=88% (post-3pm solar ≈ 0.9 kWh → high winter
target). Control actions correct despite the LLM narrative claiming "well past 85% cost-target" at 62%
(narrative-only bug, `DETERMINISTIC_AUTHORITATIVE = True` means no control impact).

**Rule 37 Phase 2 built + enabled** (`FRONTLOAD_CHEAP_FLOOR = True`). Post-processing override: when the
verdict is a gentle self_consumption charge and energy is cheap, upgrades to autonomous (5 kW) toward the
seasonal `deadline_target` (95% in winter, 85% in summer). Also upgrades Phase 1's `peak_opportunistic_topup`
from gentle to fast. 6 tests.

**Rule 38 built + enabled** (`OVERNIGHT_INSURANCE = True`). Overnight insurance for peak-day eves: when
projected SoC at sponge start (10am) < 15%, gently charges to a survive-to-sponge target. Prevents the
"5% at dawn → expensive emergency slam" pattern. Price-capped at 22¢. Overrides `wait_for_cheap_go_hard`,
`peak_early_morning_hold`, and `survival_floor_defend` (upgrades target if Rule 30's 20% isn't enough).
Rule_fired: `overnight_insurance`. 8 tests.

**HA sensor alignment done.** The revert automation (`battery_autonomous_revert_target_reached`) now reads
`input_number.battery_decision_grid_target` (written by the agent each cycle with its computed
`deadline_target_pct`) instead of the old `sensor.battery_grid_charge_target` template sensor. This means
Phase 2 front-loads to the full seasonal target (95% in winter) — the automation reverts at 95%, not 85%.
The old template sensor remains for dashboard reference. The `log_decision` function now writes the agent's
computed target (from `decision_context["deadline_target_pct"]`) instead of reading the HA sensor's value.

**Total: 262 tests, 0 failures** (247 existing + 15 new, 0 regressions).

**Export investigation.** User noticed battery exporting during the demand window (19:10–19:46 Aug 11,
-1.5 kW peak). Cause: Powerwall firmware load-tracking overshoot in self_consumption mode — battery
discharges ~0.1–0.5 kW more than house load, excess exports. Not agent-caused. Grid services was OFF.
Impact: ~0.3 kWh/day export, ~2¢ FIT. Harmless, no fix needed.

**Phase 2 solar gate — confidence-scaled.** Phase 2 originally had no solar check, so it would front-load
5 kW from grid in summer even when afternoon solar would fill the gap for free. Fixed by scaling expected
solar by `confidence_factor` (good=1.0, poor=0.5, unreliable=0.0) instead of a binary solar_unreliable gate.
`_confident_solar = raw_net_remaining × confidence_factor`. In summer with reliable forecasts, solar gets
full credit → grid gap < 1 kWh → no front-load. In winter with poor accuracy, solar gets 50% credit →
grid gap large → front-load fires. Continuous seasonal transition, not binary. 1 additional test (mid-season
partial credit). **Total: 262 tests, 0 failures** (after solar gate fix).

**Billing dashboard.** Created `agent/billing_data.py` — fetches monthly usage data from Amber API
(`/sites/{id}/usage`), aggregates monthly totals (energy cost, export credit, peak demand), and pushes
`sensor.billing_monthly_data` to HA with per-month attributes. Historical bill data (Jan–Jul 2026)
extracted from PDF bills and hardcoded as baseline. Current month estimated from API (requires Amber API
key on the Pi — not yet added; historical data works without it). Created 4 ApexCharts dashboard cards:
monthly bill total, network demand charges, solar export credits (FIT), and stacked bill breakdown.
**Demand charge story:** $88.59 (Jan, pre-agent) → $89.35 (Mar) → $31.11 (Jun, agent live but early) →
$6.49 (Jul, agent mature). The agent crushed demand charges ~92%.

**Live agent observation (2:40pm).** Agent ran at 87% SoC, fired `peak_opportunistic_topup` → reserve 89%
in self_consumption mode. EV plugged in at 90%, Zappi in Eco mode (15¢ < 18¢ threshold). System in good
shape 20 minutes before demand window.

## 2026-08-01 (session — Amber/SolarEdge export-script keys moved out of source; .env + gitignore)

Spotted while reviewing secrets: the Mac-side data-export tools in `Amber Electric Data/` **hardcoded
their API keys inline** (`fetch_amber_data.command`, `probe_amber_history{,2,3}.command` — Amber `psk_`;
`fetch_solaredge_data.command` — SolarEdge). The dir was untracked (never committed) but also **not
gitignored**, so a stray `git add .` would have committed the keys + the 99 MB usage CSV. During review two
key *values* were also surfaced in session tool output (an over-broad grep), so both need rotating.

**Architecture clarified first (important):** a hash-compare proved the exposed Amber `psk_` token is the
**same token HA's `amberelectric` integration uses for the live price feed** — i.e. it is load-bearing for
the whole control path, not just billing. So Amber-key rotation is a *coordinated* change: revoking the old
token without updating HA kills the price feed, and because the agent then falls back to
`insufficient_forecast`/hold (doesn't crash), the **Healthcheck heartbeat would NOT catch it** — a silent
blind-into-the-demand-window failure. The token is read-scoped (usage/prices/site, no control), so low
severity and no emergency.

**Done this session:**
- Created gitignored `Amber Electric Data/.env` (`AMBER_API_KEY`, `SOLAREDGE_API_KEY`); added
  `Amber Electric Data/` to `.gitignore` (keys + bills + bulk CSVs can never be committed now).
- Rewired all 5 `.command` scripts to read the keys from that `.env` (shell sources it + validates;
  Python reads `os.environ`). No key literal remains in any script (grep clean).
- User generated a **new Amber token "Amber-Billing-Key-2026"** for the scripts and pasted it into `.env`;
  verified live: `GET /v1/sites` → **HTTP 200**.

**Outstanding (user actions):**
1. **Close the Amber exposure fully** — the OLD exposed token still powers HA's live feed. Safe sequence:
   generate a *second* new token ("home-assistant"), switch HA's Amber integration to it and confirm
   `sensor.…_general_price` goes fresh, **then** revoke the old exposed token. (Separate tokens per consumer
   going forward, so an exposed export key never touches the control path again.)
2. **Rotate the SolarEdge key** (also surfaced) and paste into `.env` `SOLAREDGE_API_KEY` — currently blank,
   so the SolarEdge script errors until filled (intentional, forces the rotation).

## 2026-08-01 (session — Family-A: LP input-logging + plan-execution derate knob)

Addressed the **Family-A** divergences (deterministic charges as insurance / LP holds `mpc_hold`)
after Rule 35. Re-examining the code + the 2026-07-31 replay corrected the naive framing: on the
replayable Family-A cycles (07-30 daytime) **both layers had solar zeroed** — the shadow block passes
`solar_unreliable` into the LP ([energy_agent.py:2714]) and the optimizer zeroes solar on it
([optimizer.py:209-210]). So the LP wasn't trusting a solar forecast that cratered; it rationally
**deferred grid-charging to the cheaper 10am–3pm sponge** and its plan *did* reach ~85% by 3pm. The
replay confirmed: risk knob → 0 flips (solar already zeroed, so the *forecast*-risk knob is inert),
entry-SoC floor → 0 flips, only a conservative **charge-rate** cap flipped the genuinely-tight cycles.
So Family-A is a **plan-execution-margin** problem (rate / cheap-slot arrival), not a solar-trust one —
for the cases we can replay.

Two changes, both in `optimizer.py`, both **off/additive by default so live shadow is unchanged**:

1. **LP input-logging (`LOG_LP_INPUTS`, default on).** `optimize_battery()` now attaches the per-slot
   series it solved on to its result under `inputs`: `slot_times`, `price_c`, `solar_eff_kw` (the
   corrected + risk-scaled + unreliable-zeroed series the LP actually used), `solar_raw_kw` (raw Solcast
   aligned to the grid — so an offline replay can re-apply *any* quantile: `raw × (ratio − k·uncertainty)`
   from `model_params` `solar_correction`, which already carries per-hour `uncertainty`), plus `load_kw`,
   `risk`, `exec_charge_derate`, `p_charge_max_kw`, `solar_unreliable`. This is the exact unblocker the
   07-31 replay named — the per-slot solar the LP consumed was never logged, so the one class where solar
   *trust* differs (solar trusted on a marginal day) couldn't be replayed. The shadow block's generic
   `optimizer_context` copy logs it automatically — **no agent change needed.** Starts collecting on the
   next Pi cron pull. (Set `LOG_LP_INPUTS=False` if record size becomes a concern.)

2. **Plan-execution margin knob (`OptParams.exec_charge_derate`, default 1.0 = off).** A multiplier on the
   assumed charge rate, **separate from the existing forecast-`risk` knob** — the "risk models forecast
   risk, not plan-execution risk" gap the replay named. Derating the rate forces a deferred fill to start
   early enough to finish before the demand window even if the real rate runs slow. Prototype for offline
   replay against the existing 07-30 cratered-day data (the replayable Family-A class); default-off means
   **zero live effect** until deliberately swept. Verified it flips a genuinely-tight peak deferral
   hold→charge (SoC 50%, load 3.5 kW, solar zeroed: base holds, derate 0.3 charges to 82%), and is a
   no-op at 1.0.

Tests: 9 new checks in `test_optimizer.py` (**25 total**), covering the logged input series, raw-vs-
effective solar under `solar_unreliable`, the derate flip, and the derate=1.0 no-op. Full suites green:
108 decision + 25 optimizer + 11 build_models. **Not deployed — needs `git push`** (Pi auto-pulls on the
30-min cron). Next: run the offline replay with `exec_charge_derate` swept against 07-30/07-31 to pick a
setting, and once input-logging accumulates some solar-*trusted* marginal days, test a conservative solar
quantile on the class that only now becomes replayable.

### `exec_charge_derate` sweep result — the rate lever is weak, and it mostly VINDICATES the LP

Ran the offline sweep on the Pi (`/tmp/lp_derate_sweep.py`, non-invasive; energy_log.db PF +
decisions.jsonl state; solar zeroed via `solar_unreliable`). **Reproduction 41/41** (derate=1.0 matches
every logged `optimizer_verdict` — harness faithful). Swept derate ∈ [1.0…0.25] over **29 Family-A**
(det-charge/LP-hold, 07-29→08-01) cycles and a **12-cycle control** (both-hold, peak daytime):

| derate | assumed rate | Family-A flips hold→charge | Control spurious flips |
|---|---|---:|---:|
| 1.0–0.7 | 5.0–3.5 kW | 0/29 | 0/12 |
| 0.6 | 3.0 kW | 1/29 | 0/12 |
| 0.5 | 2.5 kW | 1/29 | 0/12 |
| 0.4 | 2.0 kW | 2/29 | 0/12 |
| 0.35 | 1.75 kW | 5/29 | 1/12 |
| 0.3 | 1.5 kW | 10/29 | 1/12 |
| 0.25 | 1.25 kW | 16/29 | 1/12 |

**Findings.** (1) At *realistic* derates (0.6–0.7, i.e. planning against 3–3.5 kW instead of 5 kW) the
lever flips essentially **nothing** — the LP's Family-A deferrals are, on this data, genuinely defensible:
it defers to the cheap sponge and reaches the window target in time (07-30 passed at min-SoC 38%, 07-31 at
53%). To flip a meaningful fraction you need derate ≤0.3 (pretend autonomous charges at self_consumption
speed) — physically unrealistic, and it starts causing spurious control flips. (2) The cycles that DO flip
first are the **late-morning/midday** ones nearest the deadline (07-29 13:00 flips at 0.6; 07-30 12:30 at
0.35), while early-morning cycles never flip even at 0.25 — i.e. the derate correctly bites only when the
slow fill genuinely stops fitting, and leaves ample-time holds alone. That's the receding-horizon property
working as intended, not a bug. (3) The lone control flip is 07-30 14:00 (SoC 85%, 1h pre-window) → C100 —
a mild over-charge, not dangerous.

**Conclusion — a negative-ish result that redirects effort.** The conservative charge-rate derate is a
*weak, correctly-late* lever; the data says the LP's daytime Family-A holds are mostly RIGHT (the det
layer's early insurance was cost-suboptimal), so there is **no case for adopting a standing derate as a
control setting.** A mild 0.6–0.7 could be kept purely as crater-tail insurance (costs nothing here) but
its value isn't demonstrated on this data. The real remaining Family-A levers are **not** the rate: (a) the
**solar-*trusted* marginal-day class** (LP trusts corrected-Solcast, det zeroes it) — the only place solar
trust actually differs, and the class the new `LOG_LP_INPUTS` will finally make replayable going forward;
and (b) **cheap-slot-arrival / sliding-forecast risk** (the deferred sponge slot never materialises).
NB the auto-selected Family-A set also swept in early-morning `survival_floor_defend` cycles (e.g. 08-01
04:30 @8%) — the derate correctly leaves those untouched; they belong to the separate survival-floor
price-blindness item, not the deadline-fill class.

## 2026-08-01 (session — Rule 35: peak-eve run-up fixes the 9pm–midnight time-gate hole)

Implemented the fix for the root cause diagnosed on 2026-07-31 (below): on a peak-month day the
peak-deadline block was gated `now_h < DEMAND_DEADLINE (2:55pm)`, so the **9pm–midnight** window fell
through to the non-peak escalation chain (no `_cheapest_go_hard_slot()` look-ahead, no Rule 33
damping) — the chain that slammed 5 kW autonomous at 19¢ on 2026-07-30 23:00 while the LP correctly
held for the 12¢ morning sponge. (The demand window 3–9pm is handled first by `in_demand`; the early
hours midnight→2:55pm already ran the peak block via the `hours_to_2_55` day-wrap. So the exposed hole
was precisely **9pm–midnight**, narrower than "overnight.")

**Changes (`energy_agent.py`, all behind `PEAK_EVE_RUNUP = True`):**
1. **Gate extended.** `peak_eve = is_peak and PEAK_EVE_RUNUP and now_h >= DEMAND_DEADLINE`; the block
   gate is now `is_peak and soc < 85 and (now_h < DEMAND_DEADLINE or peak_eve)`. With the flag off it
   collapses to the exact old condition. The evening now holds for the cheap morning slot
   (`wait_for_cheap_go_hard`), matching the LP's `mpc_hold`.
2. **`peak_deadline_quickcheck` guarded `now_h < DEMAND_DEADLINE`.** Its absolute-hour thresholds
   (`now_h ≥ 12.5 and soc < 40`, etc.) are trivially true at 11pm and would have re-created the same
   autonomous slam under a different rule name. Guarded to the real afternoon run-up only.
3. **`hours_to_sponge` made day-boundary-aware** (Rule 24 survival projection): hours to the *next*
   10am (0 while in the 10am–3pm sponge, tomorrow's 10am in the evening) instead of `max(10−now_h, 0)`
   which read 0 after 3pm. Only reachable when net solar already covers the gap — never at night in
   practice — but kept correct for the boundary.

**Tests:** 3 new (`test_peak_eve_holds_for_cheap_morning_slot` reproduces the 07-30 23:00 shape and
asserts `wait_for_cheap_go_hard`; `test_peak_eve_killswitch_off_reverts`; `test_peak_eve_no_quickcheck_
slam_at_low_soc`). Full suite green: **108 decision + 16 optimizer + 11 build_models**.

**Not deployed yet** — needs `git push`; the Pi's agent cron auto-pulls on the next 30-min cycle.
Verified against the standing `PEAK_EVE_RUNUP` kill-switch pattern. **Does not fix** the related
`survival_floor_defend` price-blindness on the midnight–2:55pm cycles — that's a separate change
(forward-price-aware survival, or hand spike timing to the LP), and the 07-31 LP replay (below)
argues the deeper lever there is the charge-*rate* / cheap-slot-arrival assumption, not a
conservative-solar term. Rule 35 written up in `energy_rules.md`; todo overnight-strategy item's
gate-fix portion marked done.

## 2026-07-31 (session — EV threshold bands widened; LP risk-knob/entry-floor replay = negative result)

### EV threshold bands were tighter than the dashboard sliders (control fault, fixed + deployed)

User set `ev_ultra_cheap_c` (Fast-charge threshold) to **15¢** — the top of its HA slider — and got a
"1 control input out of band" notification: the agent substituted 11¢ for the cycle and left the helper
at 15. Root cause: Rule 28's `SETTINGS_SPEC` band for that helper was `(0.0, 12.0)`, **tighter than the
slider's own `max: 15`**. So the dashboard offered a value the agent silently rejected — the exact
opposite of the dashboard's purpose.

Audit of all seven helpers (`SETTINGS_SPEC` band vs `configuration.yaml` slider max): **four were too
tight** — ultra_cheap 12<15, standard 25<30, min_charge 45<60, min_soc 50<80 (charge_target/departure/
insurance_floor were fine). New **invariant** (documented in Rule 28 + a code comment): *a band and the
helper's slider min/max must agree* — the slider range IS the engineering limit; a second, tighter number
in code is the very anti-pattern Rule 28 exists to prevent. **Resolve each mismatch in the direction that
matches intent** — widen the band where the higher values are wanted, lower the slider where they're
pathological.

**Fix (per user's request):** the two EV price thresholds retargeted to the user's willingness-to-pay —
**Fast ≤ 30¢, Eco/slow ≤ 50¢** (both above the old slider maxes, so sliders widened too):
- `SETTINGS_SPEC` (energy_agent.py): ultra_cheap 12→30, standard 25→50, min_charge 45→60.
- `configuration.yaml` sliders: ultra_cheap max 15→30, standard max 30→50.
- **Staged deploy (peak-day timing):** the CODE (bands) was pushed at ~14:40 07-31 (Pi pulled on the
  15:00 cron) — this alone stopped the out-of-band rejection. The **HA config deploy** + **setting the
  30/50 values** were held until after the 3–9pm demand window (no HA-config changes near the 14:55
  pre-window reset on a peak day). **DONE 2026-08-01 09:18:** `deploy_ha_config.sh` deployed the two
  slider maxes (drift was exactly those 2 lines, zero else), reloaded input_number; values set via HA API.
  Verified live: `ev_ultra_cheap_threshold_c`=30 (max 30, **Fast ≤30¢**), `ev_standard_price_c`=50
  (max 50, **Eco/slow ≤50¢**).

This is a legitimate willingness-to-pay control (the EV has exogenous value — "I'll pay up to X¢ to
charge the car"), exactly the class Rule 28 says the user should own. Note the 3–9pm demand-window guard
still forces the Zappi to Eco+ (solar-only) regardless of these thresholds.

**Held back — `ev_min_soc_pct` (band 0–50, slider 0–80):** widening its band to 80 would silently
re-enable the 2026-07-23 failure (min_soc drifted to 80 → forced the EV to Fast at 60% SoC), which five
tests guard against — including `test_settings_drifted_ev_min_soc_no_longer_forces_fast`. The correct fix
is to **lower its slider to 50**, not widen the band. Left as a pending user decision (slider still 80),
so that one mismatch is knowingly outstanding. Band reverted to 50; no test changes needed.

### EV energy-flow investigation — topology corrected + demand-window guard verified live

User questioned an apparent "battery discharging while EV charging" read (my earlier analysis). Pulled
live CTs and **corrected two of my errors**:
1. **Battery was CHARGING, not discharging** — SoC climbing 82→88% is the proof; `battery_power` −1.0 kW
   = charging in this integration (I'd read the sign backwards). Solar was going into the battery, as the
   user thought.
2. **The EV/Zappi is on a SEPARATE circuit the Powerwall CT does not see.** Powerwall grid CT ≈ 0 W and
   `load_power` 0.57 kW (house only), while the myenergi **Harvi** CT (main incomer) read **7.68 kW** —
   the EV Fast-charging **7.09 kW** (Polestar: 6989 W / 29 A / 1-phase) straight from grid. So the EV is
   wired **upstream of the Powerwall CT** → it physically cannot draw from the battery ("EV never from
   battery" holds by the wiring), and **the Powerwall dashboard understates true grid import by the EV
   load.** My earlier "EV drains the battery" conclusion was wrong and is retracted (todo item corrected).

**Demand-window guard VERIFIED working live (the user's real worry).** The EV was Fast-charging 7 kW at
14:56; `automation.ev_demand_window_guard_instant_eco_at_3pm` (entity_id slugified from its alias — a 404
on the id was a red herring) is enabled and armed on `binary_sensor.…_demand_window → on`. At 15:00 it
fired: Zappi → **Eco+**; EV wound down 7 kW → **0 W by 15:02**; Harvi grid 34 W (~0). Demand window
protected. Belt-and-suspenders: the 15:00 agent cron also sets Eco+.

**Consequence flagged (todo):** the demand-window pass/fail metric records peak-30min-import of only
~0.06–0.18 kW — **verify that figure comes from the true meter (Harvi/utility), not the Powerwall CT**,
which is blind to the EV circuit. Guard prevents EV-in-window in practice, so it's a measurement-integrity
check, not a live breach.

### User request — a manual EV control, mirroring the Powerwall's manual override (TO BUILD)

Today exposed that there's no clean "agent, hands off the Zappi" switch like the battery's Rule 27
override. Designed (not yet built): `input_boolean.ev_manual_override` (agent stops setting Zappi mode
while ON; 12h auto-expire like the battery override, TBC with user) + a dashboard card (the Zappi mode
`select` already exists + the toggle + live status). **Hard rule: the 3pm demand-window guard stays
un-overridable** (like Rule 2) so a manual Fast can't bleed into the window. Open question to user: 12h
auto-expire vs persist-until-off. Deploy with a future config change.

### Close-out note (2026-08-01 09:18): battery at 12% this morning

`sensor.tessie_powerwall_charge` = 12% at 09:17 — rode the overnight floor again (the "revisit overnight
strategy" item). Not acted on; noted as another data point for that todo.

### LP replay — risk knob, entry-SoC floor, conservative rate all FAIL to flip the dangerous holds

Ran an offline, non-invasive replay (`/tmp/lp_replay.py` on the Pi; imports the live optimizer read-only,
reconstructs inputs from `energy_log.db` price_forecasts + `decisions.jsonl` state). Reproduction of the
logged `risk=0` verdicts: 90% (solar-unreliable cycles) / 94% (trusted) — harness is faithful.

Swept the 10 dangerous daytime det-charge/LP-hold divergences (07-30 09:00–12:30, 07-31 09:30–10:00):
- **Entry-SoC floor @ window-start (30→85%): 0 flips.** Non-binding — the LP meets any window-entry
  target by charging *later* at the cheap sponge; the slot-0 verdict stays hold. The divergence is charge
  *timing*, not window-entry SoC (both layers reach ~85% by 3pm in-plan).
- **Risk knob (load inflation, 0→0.8): 0 flips.** Solar is already zeroed on these cycles
  (`solar_unreliable=True`), so lever 1 is structurally inert; load inflation alone doesn't tip them.
- **Conservative charge-rate cap: only 2 flips**, and only at ≤2 kW *and* late-morning (11:00, 12:30) —
  i.e. only when the slow fill genuinely no longer fits before 3pm.

**Interpretation (pending user agreement):** on this evidence the LP's deferral to genuinely-cheaper
sponge slots is *defensible* — its plan reaches the window target; the deterministic layer's early charge
is insurance the LP rationally declines on expected cost. The real lever is the **charge-rate assumption**
(what rate will the fill actually run at), and the deeper gap is that the current `risk` knob models
*forecast* risk (solar/price), not the *plan-execution* risk (rate / cheap-slot arrival) that actually
drives these divergences. Redirects the "LP to control path" roadmap away from a conservative-solar term.
Also: per-slot solar forecast is not logged anywhere, so lever 1's one relevant class (solar *trusted* on
a marginal day) can't be replayed on existing data — would need input-logging added to the shadow block.

## 2026-07-31 (morning — 23:00 overnight autonomous-slam diagnosed; root cause = peak block time-gated to before 2:55pm)

User asked why the agent slammed hard grid charging at **23:00 on 2026-07-30** (a peak day) with
SoC only ~23%, then stopped one cycle later. Reconstructed from `decisions.jsonl` on the Pi:

| time | SoC | price | rule fired | LP shadow |
|---|---:|---:|---|---|
| 22:00 | 32% | 29¢ | `overnight_hold_wait_for_sponge` (hold) | `mpc_hold` |
| 22:30 | 26% | 22¢ | `overnight_hold_wait_for_sponge` (hold) | `mpc_hold` |
| **23:00** | **23%** | 19¢ | **`nonpeak_solar_unreliable_autonomous`** → autonomous, target 50% | `mpc_hold` |
| 23:30 | 38% | 24¢ | `overnight_hold_wait_for_sponge` (hold) | `mpc_hold` |
| 00:00 | 40% | 20¢ | `wait_for_cheap_go_hard` (hold) | `mpc_hold` |

**What triggered the slam (23:00):** SoC dipped **26→23%**, below the `overnight_hold` SoC>25 gate,
so the wait-for-sponge hold dropped out. On the 07-30 zero-solar washout (`solar_unreliable=True`,
`zero_solar_day=True`) with the price forecast at that one cycle showing the cheap window ending in
**2.5 h** (`hours_to_cheap_end`), self_consumption couldn't refill to the 50% cost-target in time, so
the solar-unreliable branch escalated to **autonomous (~5 kW)**. (The ~8 kW the user saw at the meter
= the ~5 kW pack slam + overnight house load served from grid simultaneously.)

**Why it stopped (23:30):** the slam pushed SoC 23→38% (back over 25, `overnight_hold` re-qualified)
**and** the Amber forecast refreshed — `hours_to_cheap_end` jumped **2.5→7.0 h**, a fresh cheap window
reappeared → `overnight_hold_wait_for_sponge` re-fired. A single-cycle whipsaw off a transient
sliding forecast (`sliding_forecast=True` throughout; the real cheap slot `go_hard_slot` was 12¢ @
~11:30am the whole time).

### ROOT CAUSE — not a peak-detection bug; the peak block is time-gated to `now_h < 2:55pm`

`is_peak_month` was correctly **True**. The `nonpeak_*` rule name is a **misnomer** — those rules run
in peak months every evening/overnight. The decision-tree peak branch is gated (line ~1798):

```python
elif is_peak and now_h < DEMAND_DEADLINE and soc < 85:   # DEMAND_DEADLINE = 14:55
```

At 23:00 `now_h = 23.0`, not `< 14.92`, so the **peak block is switched off after 2:55pm for the rest
of the calendar day**, and the cycle falls through to the shared escalation chain (`overnight_hold`,
`wait_for_cheap_go_hard`, `nonpeak_solar_unreliable_autonomous`). Correct in that "reach 85% by 2:55pm
*today*" is moot once today's window has passed — but it means the **overnight run-up to the *next*
peak day runs a chain written for genuinely non-peak days**, which lacks two peak-block protections:
1. **No cheapest-go-hard-slot check** — the peak block calls `_cheapest_go_hard_slot()` *first*
   (`wait_for_cheap_go_hard`); the overnight `nonpeak_solar_unreliable_autonomous` (line ~1907)
   escalates straight to autonomous with no such check, even though `go_hard_slot` (12¢ @ 11.5 h) was
   in-context.
2. **No Rule 26 / Rule 33 damping** (`peak_early_morning_hold`, gentle-lead) — those live only inside
   the peak block, so nothing absorbs a transient sliding forecast overnight.

Combined with the hard `overnight_hold` SoC>25 cliff, that's the whole whipsaw. **Fix direction (not
yet built): extend the peak block's go-hard-slot check + damping to the peak-day-eve overnight run-up,
rather than only `now_h < 2:55pm`.** More surgical than touching the 25% gate.

### What the LP would have done

The **LP held (`mpc_hold`) on every one of these cycles** — `grid_charge_now_kw = 0.0` throughout. Its
`soc_trajectory` shows it planned to **sit at the current SoC and defer the charge to the cheap morning
slot** (at 08:30, SoC 11%, it held with a trajectory of 11→28→45% starting ~2.5 h out). So the LP would
**not** have fired the 23:00 autonomous slam, and in hindsight — overnight prices 19–29¢, morning sponge
12–14¢ — that was the cheaper play (the slam bought ~2 kWh at ~19–24¢ that the morning delivered at ~12¢,
≈30¢ wasted). **Caveat (unchanged):** the LP achieves this by riding to its 5% floor with **no
demand-charge insurance margin** — it only looks good here because the sponge arrived; on the 07-30
washout an LP-in-control would have been dangerously late to 85%. This is the same reason the LP isn't
yet trusted for control (needs the conservative solar quantile / `risk` knob first).

## 2026-07-24 (session 19 — 8am over-charge diagnosed; solar-accuracy + asymmetric-rate fixes)

### The 8am over-charge, dissected

User asked why the battery was fast-charging at 8am on a peak day with a full day of solar ahead
(9.5 kWh even by our own corrected estimate = 48% of Solcast's 18.5). Reconstructed from
`energy_log.db` + `decisions.jsonl`:

| time | SoC | price | rule fired | LP shadow |
|---|---:|---:|---|---|
| 03:00→07:30 | 30→11% | 11–15¢ | `wait_for_cheap_go_hard` (hold) | `mpc_hold` |
| **08:00** | **8%** | 14¢ | `wait_for_cheap_go_hard` (hold) | `mpc_hold` |
| 08:30 | 23% | 9¢ | `peak_charge_now` → set_reserve(85) | `mpc_hold` |
| 09:00 | 25% | 9¢ | `peak_deadline_selfcons` → set_reserve(85) | `mpc_hold` |

The 8→23% jump in 30 min (~4 kW) was the `battery_low_soc_emergency_charge` automation firing at
SoC<20 — the "fast charge at 8am" the user saw. Then the rule layer committed to grid-charging to
85%. **Three compounding causes, all pre-existing open items:**
1. **Charge-rate 3× pessimistic** (believes 1.67 kW; reality ~5 kW since 07-22). At 1.67 kW the
   8.1 kWh gap needs ~4.85 h → from 09:00 that just fits 14:55 → `peak_deadline_selfcons` = "no
   slack, charge now". At the real 5 kW it needs ~1.6 h and could wait to ~1pm. **Dominant cause.**
2. **`solar_unreliable=True` zeroed the solar credit** — `kwh_needed_85` = the full 8.1 kWh with
   none of the 9 kWh corrected solar deducted, because raw actual/forecast at 9am reads ~14% =
   "unreliable" on a *normal* winter morning.
3. **Overnight drain to 8% + emergency charge** dug the hole (the survival-floor contradiction:
   rule layer holds to 5% projected, automation fires at <20% — they fought at 08:00→08:30).

The **LP shadow held every cycle** including 08:30/09:00 — exactly the trickle-and-wait the user
advocated, and the only LP↔deterministic divergence in 60 cycles. (Nuance surfaced to the user:
9.5 kWh of solar sounds ample but ~7 kWh is eaten by house load, so only ~2–3 kWh reaches the
battery — solar alone can't fill 8 kWh; a *short cheap-slot grid top-up* is still needed. Strategy
is right in shape, wrong to commit the whole grid charge at 09:00/9¢.)

### Priority 2 — solar accuracy vs the corrected forecast (control path, went live this morning)

`_solar_accuracy()` now judges actual output against the **bias-corrected** this-hour forecast
(raw Solcast × that hour's measured ratio), not raw Solcast. New `_hour_solar_ratio()` reads the
ratio from `model_params.json["solar_correction"]`; falls back to raw when uncalibrated or Solcast
attrs are missing. On a normal winter morning the label flips from `unreliable — 13% of forecast`
to `good — 95% of corrected`, so `expected_solar` is no longer zeroed and `kwh_needed_85` counts
real solar. Genuine cloud/rain (actual below even the calibrated expectation) still flags
`poor`/`unreliable`; a near-zero (<0.1 kW) corrected expectation returns `not_applicable` rather
than condemning the day off noise. 6 unit tests (`test_solar_accuracy_*`, `_hour_solar_ratio`).
energy_rules.md Rule 11 updated. **Note this is a control-path change that makes the agent charge
*less* eagerly on a peak day — deployed with the user's sign-off, watch today's demand window.**

### Priority 1 — asymmetric charge-rate window (offline model builder)

Extracted the aggregation into a pure `_aggregate_charge_rates()` and made the headline
`kw = min(median over 10 days, median over last 2 days)`: **falls within ~1 day, rises only on
sustained evidence.** On a rise the 2-day median jumps first while the 10-day lags, so `min()`
holds the pessimistic value until the long window is itself majority new-regime (≈ same timing as a
plain median — no upside delayed); on a fall the 2-day median drops first and `min()` follows.
Rationale: believing 5 kW when it's really 1.67 risks a ~$30 demand charge; the reverse costs
cents. **Run against 07-24 data it keeps `self_consumption` at 1.67** (intended — 2 new days can't
outvote 8); its value is a *safe* flip to 5 kW once the regime sustains (~07-27) with fall-fast
protection. It does **not** change tomorrow morning — priority 2 is the 8am lever, not this.
`kw_long`/`kw_short` recorded for transparency. New `test_build_models.py` (11 tests). energy_rules
charge-rate section updated.

### Priority 1.5 — overnight survival floor reconciled (Rule 30, deployed live)

Root cause of the whole cascade: the system had two survival floors that disagreed by 15 points
and fought. The **rule layer is designed to ride to the 5% reserve floor** — `peak_early_morning_hold`
explicitly holds "at any SoC ... let the battery drain toward the 5% floor if needed — grid covers
home load there, then Solar Sponge deadline logic catches up cheaply." But
`battery_low_soc_emergency_charge` triggered at **SoC < 20%**, pre-empting that intent every low-SoC
morning: it set reserve high → the next HOLD verdict cleared reserve to 5% → battery discharged →
oscillation.

User's call: **trust the projection, ride lower.** Lowered the automation's trigger + matching
condition **20% → 10%** (`config/automations.yaml`), aligning the safety net with the rule layer's
operating floor. Chose 10 not 5: home load ~1.2 kW drains ~4–5 points per 30-min cycle, so 10%
keeps ~one cycle of margin above the physical 5% reserve; exactly 5% would be zero-margin and
redundant with the reserve floor. Unchanged: still targets 85% in peak months before 3pm, still
never fires during the demand window / above 20¢ / outside 07:00–22:00. This finishes session 10's
migration (which moved the *rule layer* to 5% but left the *automation* at 20%). Rule 30 added to
energy_rules; deployed via `deploy_ha_config.sh`, zero drift confirmed. Verified no other *active*
low-SoC charger exists (overnight top-up automations remain disabled; the 25%/10% entries at
lines 589/613 are demand-window *warnings*, not chargers).

### Priority 2 — nightly model rebuild + deploy-hazard defused (Pi infra)

Two intertwined problems in the Pi's deploy path, both fixed:

1. **Models never retrained on their own** — `build_models.py` was only ever run by hand, so the
   asymmetric window (above), the ~07-27 rate flip, and the solar corrector's seasonal drift all
   depended on someone remembering. Added a **nightly cron at 02:00**:
   `0 2 * * * cd ~/home-energy-agent && source agent/venv/bin/activate && python3 agent/build_models.py >> /tmp/build_models.log 2>&1`.

2. **The armed pull-hazard** — `build_models.py` writes `agent/model_params.json` into the working
   tree, and that file was *tracked*. Once locally modified, any commit pushed from the Mac that
   touched it made the Pi's cron `git pull` abort; because the cron is a `git pull -q && … && python
   energy_agent.py` chain, **the agent would silently stop running entirely**. Fixed two ways
   (belt + braces):
   - **Untracked `model_params.json`** (`git rm --cached` + `.gitignore`, commit cfe7cfc). It is
     derived, machine-local state — same category as the already-ignored `decisions.jsonl` /
     `daily_energy.jsonl` / `energy_log.db`. The agent loads it with a graceful `{}` fallback
     (`energy_agent.py:1124`), so absence degrades to hardcoded charge rates + raw Solcast, never a
     crash. Transition on the Pi: backed up the file → pulled the delete commit → restored it as an
     ignored file, so no degraded window. **Consequence for the workflow:** the Mac's copy is now a
     stale snapshot; read the *live* model via SSH (consistent with how `/morning` already reads
     decisions.jsonl). `ssh energypi.local "cat ~/home-energy-agent/agent/model_params.json"`.
   - **Decoupled pull from run** — agent cron line changed to
     `cd … && { git pull -q || true; } && source … && python3 agent/energy_agent.py`. Now a failed
     or conflicted pull can *never* stop the agent; it runs on whatever code is checked out. This is
     the real safety fix — even a future hazard of any kind can't silently kill the agent.

   Diagnosis note: the todo warned the hazard was "currently armed" (uncommitted model_params.json),
   but the Pi tree was actually **clean** — HEAD was merely behind by timing (10:21, next cron 10:30).
   A cron-equivalent pull (`env -i … BatchMode=yes git pull`) confirmed the Pi authenticates to
   GitHub via a passphrase-less ed25519 key with no agent forwarding, so cron auth was never the
   issue. Priority-2 (solar accuracy) code went live on that pull.

**Validated end to end** by running `build_models.py` on the Pi: it completed, wrote
`model_params.json`, and **`git status` stayed clean** (hazard defused). Output confirmed the
asymmetric window — `self_consumption` buckets tagged `[power_10d_asym2d]` with `long=1.67
short=5.00` → held at 1.67; autonomous now populated from real data (n=72–258, was n=2–5 fallback):
5.0 kW to 70%, 2.92 at 80%, 1.84 at 90%. (Aside: `self_consumption` SoC=20% reads 4.96 — that
bucket's 10-day median is already majority new-regime due to sparse old-regime samples there, n=111;
not introduced by the asymmetric change, and self-heals as the regime sustains.)

Crontab backup for rollback on the Pi: `/tmp/cron.bak`. Still open: ARCHITECTURE.md's call for a
model-accuracy section in the nightly summary (not built).

### Charge-rate control RECOVERED — the reserve−SoC gap is a rate dial (major finding)

Investigated the 5 kW `self_consumption` regime with the user. Read the gateway firmware via
Tessie `site_info`: **`version: 26.18.3`** — the exact version hypothesised as the 07-22 push.
The user found forum reports that 26.18.3 made reserve-override charging "binary 0 or 5 kW" and
removed the 1.7 kW trickle. **A controlled experiment disproved the binary claim for our gateway** —
the firmware still tapers as SoC approaches reserve; 26.18.3 just widened the fast zone.

Experiment (`/tmp/gap_experiment.py` on the Pi, manual-override-protected, auto-restored
reserve=85 + override off): held `self_consumption`, stepped reserve, measured `battery_power`:

| reserve − SoC gap | grid charge rate |
|---:|---:|
| 37 | 5.01 kW |
| 20 | 5.00 kW |
| 10 | 3.96 kW |
| **5** | **1.67 kW**  (= the old trickle) |
| ≤0 | idle / holds |

**So we have a charge-rate dial back:** `reserve = SoC + 5` → ~1.7 kW, `+10` → ~4 kW, `+20` → 5 kW.
We lost it only because we always set reserve = fixed 85, a 40-point gap from low SoC = permanent
5 kW. Caveat: it's a **chase**, not set-and-forget — a fixed small-gap reserve tapers to 0 as SoC
climbs into it (gap-3 test charged 3 points then idled), so holding ~1.7 kW means re-setting
`reserve = SoC + 5` each cycle. The 30-min cadence roughly matches a 5-point chase. Failure mode is
safe (miss a cycle → charges a few points, stops). See todo for the proposed reserve-offset rate
controller. **Answer to "Tesla or Tessie?": Tesla firmware — Tessie is a dumb reserve/mode proxy
with no rate parameter; no cloud/Fleet/local API exposes a kW setpoint, so the forum "re-auth for
LAN rate control" workaround is a dead end.**

### Tests

219 total, all green: 192 decision (was 183, +9), 16 optimizer, 11 build_models (new file).
Rule 30 is a config-only change (HA automation threshold) — no Python tests affected.

---

## 2026-07-23 (session 18 — 5 kW regime confirmed; slider drift investigation)

### `build_models.py` re-run — the 5 kW regime persisted

User ran the rebuild from the terminal (`built_at: 2026-07-23`, `obs_days: 46`, 10:39).
`self_consumption` still reported **1.67 kW**, which taken at face value says the 5 kW day was a
one-off. That reading is wrong, and the aggregate cannot show why.

Split the same filtered power samples per day (mirroring
`build_charge_rate_model_from_power()`'s filters exactly — `batt < -0.3`, `grid >= 0.5`,
`MODE_SETTLE_S` respected):

| dates | mode | n/day | median | samples >3 kW |
|---|---|---|---|---|
| 07-13 → 07-21 | self_consumption | 114–311 | 1.66–1.67 | 0–7 (0–4%) |
| **07-22** | self_consumption | 111 | **5.00** | **102 (92%)** |
| **07-23** | self_consumption | 69 | **5.00** | **66 (96%)** |

By SoC bucket the new regime is 4.99–5.01 kW across 10–60%, p25 within 0.04 of the median — a
clean step change, not outlier contamination. **Below 70% SoC `self_consumption` and `autonomous`
are now indistinguishable.** Two consecutive days; "anomaly" should be read as "regime change".

**Why the model didn't move, and won't until ~07-27**: `POWER_DAYS = 10` and `kw` is the *median*,
so 9 old-regime days outvote 2 new ones. A rolling median is robust to outliers but by
construction slow to a genuine step change — the model's own design guarantees four more days of
telling the agent that charging is 3× slower than it is.

**The error is in the cheap direction**, which is the only good news: over-estimating fill time
makes the agent start early, arriving ahead of the deadline but buying at whatever the price is
then rather than at the cheapest slot. Safe for the demand charge, wasteful on cost.

**It also retroactively explains the 2026-07-22 LP divergences.** The rule layer charged 47%→80%
between 10:00 and 12:30 at 12–13¢ while the LP held with projected cost going negative. The LP was
right, and we can now name the reason the rule layer was wrong: it was budgeting 3× the charging
time it actually needed. Logged as a divergence *cause* we had not previously identified — not
(a) a metric mis-firing, (b) LLM caution, or (c) the LP trusting a point forecast, but a stale
calibration model feeding the rule layer.

**Recommended, not yet implemented**: make the window asymmetric rather than merely shorter —
fall fast (slower charging is the safe direction), rise only on sustained evidence. The risk is
asymmetric (~$30 vs cents), so the model should be too. A low quantile does not substitute:
new-regime p25 is 4.96–4.99, so quantiles hedge within-regime variance, not regime change.

### Rule 28 — control inputs are now range-checked (validate-and-warn)

Built after establishing that the drifted helpers **had already changed control
behaviour**, not just the UI. `compute_decision_context()` reads them at
`energy_agent.py:1414` and `:1502`, and it has been authoritative since Phase 5.

Evidence the drift was live, from today's `decisions.jsonl` — same EV SoC, same price,
different rule:

| time | ev_soc | price | rule fired | Zappi |
|---|---|---|---|---|
| 09:00 | 60 | 11.0¢ | `ev_standard_price` | Eco |
| **09:30** | 60 | 11.0¢ | **`ev_case3_below_minimum`** | **Fast** |
| 10:00 | 63 | 11.0¢ | `ev_case3_below_minimum` | Fast |

`ev_case3_below_minimum` is `ev_soc < ev_min and price < min_charge_price_c`, so `ev_min`
crossed above 60 between those cycles — the drifted 80 the user found. At the intended 30
it would have fallen through to Eco. **The EV was grid-charging on Fast on a peak morning
while the house battery sat at 30% and falling toward the 2:55pm deadline.** Caveat: the
09:00→09:30 flip could have been the user adjusting the slider, and `ev_min` is inferred
rather than read — nothing logged it. That gap is exactly what the new logging closes.

**Both existing fallback idioms were inert**, which is why this went unnoticed:

```python
ev.get("min_soc_pct") or 20                    # 80 is truthy → never fired
settings.get("max_insurance_floor_pct", 70)    # key exists as 0.0 → 0.0 won
```

`x or default` and `dict.get(k, default)` express "if absent", not "if wrong". A control
layer needs the second.

**Implemented**: `SETTINGS_SPEC` (intended + sane band for all 8 helpers),
`_validated_setting()` / `_read_validated_settings()`, a persistent-notification warning,
and per-cycle `settings_used` + `settings_violations` in `decisions.jsonl`. In-band values
pass through untouched so legitimate tuning is never overridden; out-of-band values are
substituted for that cycle only and nothing is written back to HA. Full semantics in
`energy_rules.md` Rule 28.

**Verified against live HA on the Pi** (read-only dry run, before the cron picked it up):
7 of 8 helpers in band and used as-is; `max_insurance_floor_pct` correctly flagged
(found 0.0 → used 70.0, out_of_band). **Rule 15's insurance floor is live again.**

147 decision tests (was 118) + 16 optimizer tests, exit 0 both — exit codes captured
explicitly rather than piped, per the 2026-07-22 lesson.

**Intended values need confirming.** They were seeded from the live helpers after the
user's reset this morning, except `max_insurance_floor_pct` (seeded 70, not the live 0).
The bands are deliberately generous and catch only pathological values.

### Rule 29 — corrected solar wired into the control path (`USE_CORRECTED_SOLAR`)

`compute_decision_context()` now reasons from the bias-corrected Solcast figure instead of raw.
`_corrected_solar_breakdown()` was extracted from `push_corrected_solar_forecast()` so the
control path and the dashboard card share one code path, cached per cycle. Falls back to **raw,
never zero**, if Solcast's `detailedHourly` is unavailable — zero would be the dangerous choice,
making the agent grid-charge hard on any cycle where an attribute happened to be missing.
Kill-switch `USE_CORRECTED_SOLAR = False`. Logs `solar_remaining_raw/corrected/used` per cycle.

**Scope, honestly**: this was proposed as the fix for the overnight drain to 17%, and the replay
disproved that (see the retraction under Morning brief observations). It changes which rule fires
on 18 of 21 cycles and the *action* on none. What it buys is a rule layer whose `kwh_needed_85`
and `net_expected_solar` are honest, which will matter on days where solar genuinely decides the
outcome. Verified live on the Pi: 7.75 kWh raw → 5.15 corrected, ratio 0.664.

### "No hardcoded targets" — SETTINGS_SPEC rebuilt at the user's direction

The user's instruction: *"I'd prefer not to hardcode targets anywhere other than use what is set
and displayed in the console."* This landed hours after I had shipped Rule 28 with an `intended`
value per helper — itself exactly the antipattern.

The sweep proved the point better than the argument did:
- `energy_rules.md` gave **the same helper two different "defaults" in one document** (5¢ at one
  line, 6¢ at another).
- Both docs described **`ev_eco_gap_c`**, which no longer exists. (Later corrected: it *was* real
  — the retired Mac HA's `core.restore_state` has it at 1.0 on 2026-06-02 — so a stale doc, not
  a fabricated entity. My "never existed" claim was overstated.)
- The `todo.md` item "Verify HA slider values" *was itself* four hardcoded values, three wrong
  against the live console. Deleted rather than corrected.

`SETTINGS_SPEC` now holds `(alias, lo, hi)` — **bands only**. A band is an engineering limit
("outside this the rule stops meaning what it should"); validation is impossible without one.
A target is a preference and lives in HA. Substitution order for an out-of-band value:
1. the last **genuinely observed** in-band value HA reported (`settings_used` in decisions.jsonl);
2. the bad value clamped to the nearest band edge;
3. omit the key, so the caller's own `.get(key, default)` applies — correct for a *genuinely
   absent* value, which was never the bug.

EV helpers fall back to the conservative extreme (0) when nothing can be established, so losing
sight of a setting sends the car solar-only rather than starting a grid charge.

### Two bugs in my own work, both caught by verifying against the Pi rather than by tests

1. **last-known-good never fired.** I wired the history lookup to `get_recent_decisions(20)`,
   which returns a *formatted string* for the prompt, not records. `_last_known_good()` iterated
   its characters, hit `AttributeError` on each, and returned `None` every time — so every
   out-of-band value silently fell through to the clamp. The unit tests passed because they
   inject history directly. Fixed to `get_recent_records(20)`; regression test pins the string case.
2. **last-known-good laundered its own substitutions.** `settings_used` logs the value *used*,
   which may itself be a substitute — so the fallback read its own earlier output back as
   evidence. Concretely: a hardcoded 70 written by the 12:00 cycle (from the build that still had
   `intended`) was picked up an hour after the hardcoding was removed and **reported to the user
   as though HA had supplied it**. `_last_known_good()` now skips any record carrying a violation
   for that key.

Both are the same lesson as 2026-07-22's: when a quick check contradicts tested code, verify
against the live system — the tests were passing throughout.

### The EV stayed on Fast at 11¢ — Amber publishes **5-minute** prices

User asked why the 12:00 cycle left the Zappi on Fast when the threshold is 10¢ and the dashboard
showed 11¢. The record shows the agent sampled **9.0¢** at 12:00:05; `9 ≤ 10` → `ev_ultra_cheap`
→ Fast. Correct given the input.

Root cause: `sensor.1a_wigram_road_glebe_general_price` carries **`duration: 5`** — it is a
5-minute settlement price, and the agent samples one per 30-minute cycle and treats it as the
price for the whole interval. It crossed the 10¢ threshold six times in twenty minutes:

```
11:40:14 → 7¢    11:45:14 → 7¢     11:56:16 → 9¢
11:41:14 → 11¢   11:46:14 → 10¢    12:00:17 → 11¢
```

**Every threshold comparison in the system is being made on what is effectively a sampled
coin-flip** — both EV thresholds, the spread, and `forward_min_c`. Also explains why the
dashboard and the agent can disagree about "the price" at any instant: same class of problem as
the sliders. Logged HIGH in `todo.md` with three options; not fixed today because choosing
between them is a design decision. Recommendation: use the current 30-minute forecast slot, which
the agent already fetches.

### Rule 15 scope: the insurance floor is dormant eight months a year

While helping the user relabel the control, found the historical price model is gated on
`not is_peak`. So `battery_max_insurance_floor_pct` does nothing in Nov–Mar or Jun–Aug — active
only **Apr, May, Sep, Oct**. Verified live (July → gate False).

Correct by design: in peak months Rule 13 drives the battery to 85% by 2:55pm regardless of
price, a far higher floor than any insurance value, so it could never bind. Rule 15's heading
already said "(non-peak)" and a bullet listed "or peak month" — my claim that it was undocumented
was wrong — but the practical consequence was easy to miss, so it is now stated plainly along
with the two properties the name hides (it is a *maximum* scaled by price position, not a fixed
buffer; and it can only raise the target, never discharge).

Consequence for the user: the 30% they set today has no effect until April.

### `binary_sensor.peak_month` — new template sensor for dashboard visibility

Lets cards show/hide on demand-charge months without embedding the EA116 month list in a
`mode: storage` dashboard, where it could not be version-controlled and would drift silently.
Carries `peak_months`, `off_peak_months` and a `yes_no` attribute (entities-card rows render a
binary_sensor as On/Off, which reads oddly for a month).

**Deliberately not referenced from `battery_grid_charge_target`**, which carries the 85% peak
floor and must not depend on another template entity resolving first — that floor's absence made
autonomous mode self-cancelling on peak days (2026-07-22). Self-contained is worth one duplicate.

The price of that duplication is a test: `test_peak_months_agree_across_agent_and_ha_config()`
parses `configuration.yaml` and asserts all three copies of the month list match
`energy_agent.PEAK_MONTHS`. **Verified it fails on deliberate divergence** (dropping December)
with a readable diff, so it is not a test that proves nothing.

### The test for whether a control deserves to exist — stated, then corrected by the user

First version: "market fact → derive; preference → control". The user rejected it for the EV
price sliders: *"I might want to charge fast for a particular day because I need the EV tomorrow
and that value might be 20¢ and that's a conscious decision."* They were right, and the corrected
test is **whether the control encodes information the agent cannot obtain**:

- **Instrumental, fully-known objective** → derive. Battery grid-charging has no intrinsic value;
  the agent already knows the objective completely.
- **Exogenous value the agent has no access to** → keep the control. The EV has to be *driven*.
  No amount of percentile modelling produces "I need the car tomorrow".

**The failure modes settle it.** A stale market-fact threshold becomes **wrong** and misleads
*silently*. A stale willingness-to-pay threshold becomes **non-binding but stays true** — and
non-firing is self-evident, because the car isn't charged. Third factor: situational controls are
*meant* to be touched, so staleness only threatens set-and-forget ones.

Outcome: all five EV sliders keep, unchanged. Only the dead battery threshold was deleted.

### `battery_charge_price_threshold_c` deleted — it never did anything

Traced with `git log -S`: the helper was added in **13297f8 (Session 4, 2026-05-31), the same
commit that introduced `HISTORICAL_PRICE_MODEL`**. It was plumbed into `ENTITIES` and
`state["settings"]` and then never read by anything — no rule, no automation, no optimiser,
and `energy_rules.md` never even mentioned it. Rule 15's rolling p25/p75 already answers "is
this price cheap?" *and self-calibrates*, so a fixed cent threshold was redundant on arrival
and would have gone stale exactly as `CONTEXT.md`'s "6¢" did.

Its one visible effect was appearing in the LLM's state block, so narratives asserted a
threshold was being respected that nothing enforced ("…hit the battery charge threshold of
10.0¢").

The user reached this conclusion unprompted — "if its only purpose is job 1, is it needed at
all; the agent should be able to work that out" — which is precisely what Rule 15 does.

**Generalisable test for whether a control deserves to exist** — first stated as "market fact
vs preference", then **corrected by the user the same session**, because that version wrongly
caught the EV price sliders. The accurate test is *whether the control encodes information the
agent cannot obtain*:

- **Instrumental, fully-known objective** → derive it. Battery grid-charging has no intrinsic
  value; it is a cost-arbitrage device whose objective (minimise cost, with demand-charge
  protection handled separately and price-insensitively) the agent already knows completely.
  Any fixed cent threshold is a stale approximation of something Rule 15 computes better.
- **Exogenous value the agent has no access to** → keep the control. The EV has to be driven.
  "I need the car tomorrow, so I'll pay up to 20¢ today" exists nowhere in the price data,
  solar forecast or battery state. Willingness-to-pay is the user's only channel for it.

**The failure modes differ, which is what settles it.** A stale market-fact threshold becomes
**wrong** — "12¢ is cheap" is simply false once the market moves, and it misleads *silently*.
A stale willingness-to-pay threshold becomes **non-binding but stays true** — "I won't pay
above 10¢ to fast-charge" is still an accurate preference in a month where 10¢ never occurs;
it just doesn't fire, and the user notices because the car isn't charged. Silent wrongness vs
visible non-firing; only the first is a defect.

Third factor: these EV sliders are **meant to be touched**. Staleness only threatens
set-and-forget controls; adjusting a situational control *is* the intended interaction.

By the corrected test: `battery_charge_price_threshold_c` deleted; the insurance floor stays
(risk appetite — user has now set it to **30%**, in band, giving zero violations for the first
time); all five EV sliders stay, `ev_min_charge_price_c` at 40¢ being the clearest case of the
category — nearly 3× median price, intelligible only as a statement about the cost of being
stranded.

### Incident: I deployed the config deletion before pushing the code — one cycle lost

**Sequence:** removed the helper from `configuration.yaml` and deployed at 14:58; pushed the
matching code change after 15:00. For one cycle HA no longer had the entity while the agent
still asked for it.

**Effect:** `ha_state()` raises on a 404 rather than returning None, so `get_current_state()`
threw and the **15:00 cycle produced no state and no verdict** — `soc`, `price_c`,
`computed_verdict` all `None`, `actions` empty. On a peak day, at the exact moment the demand
window opened.

**Why it cost nothing:** the layered design held. `battery_pre_demand_window_reset` (Layer 0)
had already fired at 14:55 and set reserve to 5%, and the Rule 2 pre-flight guard runs before
`get_current_state()`. Verified live at 15:05 — SoC 100%, reserve 5%, self_consumption,
battery discharging 0.34 kW, grid **−0.028 kW (exporting, not importing)**. The failure hit the
reasoning layer; the safety layer beneath it was untouched. That is exactly what the three-layer
architecture is for, demonstrated involuntarily.

**Two fixes, both now in:**
1. `_validated_setting()` catches the read failure — a helper deleted from config (or not yet
   created) is the "unreadable" case it already handled, and must never take down a cycle.
2. `deploy_ha_config.sh` never reloaded `input_number`/`input_text`, so the first deploy removed
   the YAML but left the live entity answering with a stale value; a manual `input_number/reload`
   was needed. Both domains added to the reload list.

**Ordering rule for next time: push code that tolerates the change *first*, let the Pi pull,
then deploy the config.** Code is forward-compatible with an entity that still exists; config
is not backward-compatible with code that still references it.

### Slider drift — investigated, not yet diagnosed

User reports the EV/battery threshold `input_number` helpers are repeatedly found higher than
left, needing manual reset most mornings (this morning: "minimum charge target" 80% vs 30 set,
"minimum price" 70¢ vs 40 set).

**Ruled out — nothing in this repo writes them.** `energy_agent.py` only *reads* these entities
(lines 147–153); its only `input_number` writes are the `battery_decision_*` dashboard helpers
(875–892). No `input_number` writes in `automations.yaml`, none in any other `agent/*.py`. No
`initial:` on any of the helpers, so an HA restart restores the last value rather than resetting
to a default — **restart is not the mechanism**. The writer is therefore outside the repo.

**Real blocker: there is no audit trail.** A 6-day history query returned exactly one row per
entity (all timestamped Fri 17) and those values disagree with the live states, which carry
`last_changed` from today. The logbook is near-empty for them. The `recorder:` block excludes only
5 Polestar sensors, so these should be recorded and are not — that discrepancy needs explaining
before any theory is falsifiable. Recorded in `todo.md` as a daily-review item with a readings
table, since the pattern across mornings is the diagnosis.

One usable constraint: `ev_min_charge_price_c` has **max 60**, so a reading of 70¢ cannot be that
helper — different entity or misread, worth pinning next occurrence. `ev_min_soc_pct` has **max
80** and 80 was exactly the reported value, so "pinned to max" is a live hypothesis.

### Found while investigating — Rule 15's insurance floor is inert

Read from live HA, not from a doc: `battery_max_insurance_floor_pct` is **0** (CONTEXT and the
"Verify HA slider values" item both expect 70). At 0 the Rule 15 insurance floor never binds, so
the agent has been running without its guard against a cheap window closing early. Also drifted:
`battery_charge_price_threshold_c` **10** (expected 12), `ev_ultra_cheap_threshold_c` **10**
(expected 6). Not changed yet — the intended values are the user's call.

### Operational hazard flagged

The Pi's agent cron is `git pull -q && … && python3 agent/energy_agent.py`. `build_models.py`
writes `model_params.json` into the working tree, so the Pi always carries a locally-modified
tracked file. The moment a commit touching that file is pushed from the Mac, the Pi's pull fails,
the `&&` chain short-circuits, and **the agent silently stops running**. Currently armed (the Pi
has an uncommitted `model_params.json`). Options in `todo.md`.

### Morning brief observations (2026-07-23)

- Overnight the rule layer fired `peak_solar_will_cover` for 17 consecutive cycles while SoC
  drained 49% → 17%. `battery_charge_when_critically_low_price_cheap` fired at 08:00 (confirmed
  via `last_triggered`), the 08:30 HOLD cleared reserve back to 5%, and SoC drifted to 26% before
  the 10:00 `peak_deadline_autonomous` escalation. Recovered — 40% and charging at 4.98 kW by
  10:30, comfortably ahead of the 14:55 deadline — but the safety net was load-bearing.
- **My "probable root cause" this morning was WRONG — retracted.** I claimed the overnight drain
  was caused by `compute_decision_context()` reading raw Solcast instead of the corrected figure.
  Replaying all 21 of today's cycles through the rule layer with raw vs corrected solar shows
  **18 of 21 change which rule fires, but 0 change the action** — every cycle still holds,
  just via `peak_early_morning_hold` / `wait_for_cheap_go_hard` instead of
  `peak_solar_will_cover`. Those rules hold on *price* grounds (overnight 13–16¢ vs an 11¢
  Solar Sponge reachable in time), and that reasoning was sound. The corrected forecast would
  not have prevented the drain.
- **The actual cause is a threshold mismatch between two layers.** The `peak_solar_will_cover`
  branch runs a survival projection: `projected_soc_at_sponge = soc − home_load × hours_to_sponge
  / 13.5 × 100`. At 00:00 that gave `49 − (0.5 × 10 / 13.5 × 100) = 12%`, above the layer's **5%**
  survival floor, so it held — and the projection was accurate, the battery tracked to ~17% by
  08:00 and would have reached ~12% at 10:00 without intervention. Meanwhile
  `battery_low_soc_emergency_charge` (Layer 0) triggers at **SoC < 20%**. So the rule layer was
  deliberately steering to a trough the safety automation is configured to treat as an emergency.
  Both behaved exactly as written; they simply disagree by 15 points. **That disagreement, not
  the solar forecast, is what to fix** — decide the intended floor and make both layers use it.
  Logged as a todo; not changed today, because picking the number is a judgement call about how
  much demand-charge risk to carry overnight.
- Three-way clean window starts **2026-07-22T10:00**, not 00:00: `optimizer_context.
  soc_trajectory_pct[0]` reads the hardcoded 50% through the 09:30 cycle and tracks real SoC from
  10:00. 49 clean cycles so far — LP↔det 84%, LLM↔det 100% (tautological post-Phase-5).
- Verified clean: `deploy_ha_config.sh --check` zero drift; 31 automation entities = 15 on / 12
  off / 4 orphans, matching CONTEXT; `energy_log.db` 2242 obs rows, 1 undecided.

---

## 2026-07-22 (session 17e — dashboard sensors: remaining-to-full, bias-corrected solar)

### `sensor.battery_remaining_to_full`

Template sensor in `configuration.yaml`: kWh still needed to reach 100% SoC. Uses
**13.5 kWh usable** — the same `USABLE_KWH` the agent uses — so the dashboard and the
agent can never disagree about how much is left. Deliberately kWh, not kW: it sits
directly beneath `battery_power` on the card, which is power, and mixing the two would be
easy to misread. Deployed via `deploy_ha_config.sh`; `--check` reports zero drift.

### `sensor.solar_forecast_corrected` — Solcast weighted by measured site bias

The Solar Forecast dashboard card was showing raw Solcast, which over-forecasts this
flat-roof site badly in winter. Whole-day ratios measured over 12 days: **0.26–0.53,
median 0.42**.

**A single flat scalar would have been wrong in both directions**, because the error is
strongly hour-dependent (0.143 at 08:00, 0.164 at 09:00, 0.736 at 13:00). Applied to
"remaining today" it is far too harsh in the morning, when the good midday hours are still
ahead, and far too generous late in the day. So `push_corrected_solar_forecast()` weights
**each remaining hour by its own measured ratio**, using Solcast's `detailedHourly`
breakdown — verified to sum to the headline figure (18.70 vs 18.7011).

Pushed to HA each cycle (same REST pattern as `sensor.demand_window_monitor`) with
attributes: `solcast_raw_kwh`, `effective_ratio`, `hours_corrected`, `today_total_kwh`,
`tomorrow_kwh` and their raw counterparts. Ratios are read from `model_params.json`
rather than hardcoded, so re-running `build_models.py` updates the card automatically.
Hours with fewer than `min_samples` observations stay uncorrected rather than guessing.

First live values: remaining **6.08 kWh** (raw 9.21, effective ratio 0.661), today
**8.75** (raw 18.70), tomorrow **8.46** (raw 18.35).

**Tomorrow is the consequential number** — it drives the card's "overnight top-up likely
needed" advice, and had been read off a forecast running ~2× optimistic.

### Card thresholds recalibrated

The Solar Forecast card's bands (<10 cloudy / <20 partly / ≥20 good) were tuned on *raw*
Solcast; against corrected values every winter day would have read "Cloudy". Rebuilt from
56 days of **actual** output (p33 = 5.1 kWh, median 6.3, p67 = 6.8) → **<5 / 5–7 / ≥7 kWh**.
Card also gained a live accuracy line: actual inverter watts vs Solcast's, as a percentage
(2043 W vs 3132 W = 65% at midday, matching the model's 0.613 ratio for that hour).

Both dashboard cards are `mode: storage` (UI-managed), so the card YAML is supplied to the
user to paste rather than committed here — only the sensors behind them are in the repo.

### Bug caught in my own work

`push_corrected_solar_forecast()` was first written with a `float | None` return
annotation (PEP 604), which needs Python 3.10. The Pi runs 3.13 so production was fine,
but it broke module import on the Mac, where the test suites run. **It was pushed before
the failure was noticed** — the verification command piped test output through `tail`, so
the `&&` chain saw `tail`'s exit code rather than the test's and committed anyway. Fixed
by quoting the annotation. Lesson: capture the exit code explicitly when gating a commit
on a test run.

### Observed behaviour — the anomaly did not recur at 12:00

The 12:00 cycle raised reserve with SoC at 74% (gap 6 points) and drew only **0.5 kW**
from grid, with the battery's 2.0 kW made up mostly of solar surplus. Contrast with the
three morning events (gaps of 48, 12, 11 points) which all pulled 3.7–5.0 kW. That hints
at the Powerwall throttling as it closes on the *reserve target* rather than on full — a
hypothesis, and one my earlier gap analysis could not have detected because it bucketed
gaps as "1–20", averaging exactly this effect away. Left running to gather more evidence;
the user is leaving the override off for the rest of today and tomorrow.

---

## 2026-07-22 (session 17d — 5 kW self_consumption anomaly; charge rate model rebuilt from power)

### The anomaly: reserve > SoC now pulls 5 kW in self_consumption

User observed the battery grid-charging at ~5 kW while the agent's narrative described
a "~1.7 kW self_consumption slow drip". **Three events today**, all identical in shape:

| time | trigger | shape |
|---|---|---|
| 09:31–10:23 | agent `set_reserve(85%)` | 0 → 1.67 → 5.0 kW in ~60 s, **sustained 52 min** |
| 11:30–11:32 | agent `set_reserve(85%)` | same ramp, stopped by manual override |
| 11:40–11:42 | **user set reserve manually** | same ramp — agent not involved at all |

The 11:40 event is the important one: it reproduces with the agent entirely out of the
loop, so this is Powerwall behaviour, not ours.

**Confirmed**: the trigger is raising `backup_reserve_percent` above SoC. Energy balance
closes each time (solar + grid = battery + load), so it is genuine grid import.
`default_real_mode` stays `self_consumption` throughout — that field is the *configured*
mode, not what the inverter is doing this second.

**Eliminated** (each tested, not assumed): a mode switch (Tesla API), any HA automation
(`last_triggered` re-checked after each event — nothing since 00:57), Storm Watch
(`storm_mode_active: False`), Amber SmartShift (user confirmed deactivated), the
reserve−SoC gap (**median 1.67 kW in every gap bucket including >40 points**), SoC level,
and every measurement artefact considered (averaging, truncation, mid-interval cut-off).

**Unexplained**: why 10 days of 30-second data show a median of **1.67 kW** for what
appears to be the same operation — 07-12→07-21 has 115–317 slow samples/day and 0–9 fast;
07-22 has 6 slow and 98 fast. A clean date boundary with no configuration change on our
side. Leading hypothesis is an overnight Powerwall firmware push (site runs `26.18.3`),
unverifiable — HA exposes no version entity and Tessie reports only the current version.
**Recorded as a hypothesis, not a finding.** Watch whether it persists tomorrow.

### Retraction (my third and fourth wrong calls today)

I claimed mid-session that `self_consumption` "really is 5 kW" and the model was 3× too
pessimistic, and proposed rebuilding it upward. **Wrong.** Instantaneous data shows
`self_consumption` is a very tight 1.67 kW (p10≈p25≈median) at every SoC bucket — the
original model and the agent's own narrative were right, and the user's reading of the
commentary was right. Acting on my version would have told the agent charging is 3× faster
than it is, causing it to start too late and risking the demand charge. Earlier the same
day I had also wrongly claimed a "long right tail" in the same model.

### Charge rate model rebuilt from instantaneous power

`build_charge_rate_model_from_power()` replaces the SoC-delta method, which measured *SoC
gained per 30-min cycle* — conflating rate with duration — and gated on
`sensor.powerwall_backup_reserve`, a Tessie-polled sensor with ~2 min lag (caught logging
5% while the true value was 80%; this is why `reserve_before` in `decisions.jsonl` misled
us repeatedly today).

Now reads `sensor.tesla_powerwall_2_battery_power` at ~30 s resolution, excluding samples
within 3 min of a mode change (that lag is why 5 kW autonomous charging previously appeared
as `self_consumption` outliers). Stores p10/p25/median/mean/max/n; `kw` is the **median**.

**The material fix is the autonomous taper.** `model_params.json` had n=2–5 for autonomous,
below `MIN_SAMPLES`, so `_avg_charge_rate_kw()` fell back to a flat **5.0 kW** across the
whole range. Measured: 5.0 kW to 70%, **2.92 at 80%, 1.84 at 90%** — the agent was
optimistic precisely where the 2:55pm deadline is decided.

| scenario | before | after |
|---|---|---|
| 80→95% autonomous | 5.0 kW / 0.41 h | **2.44 kW / 0.83 h** |
| 70→85% autonomous | 5.0 kW / 0.41 h | **4.04 kW / 0.50 h** |
| 45→85% autonomous | 5.0 kW / 1.08 h | **4.59 kW / 1.18 h** |

Every change increases estimated fill time — the deadline-protecting direction.

Merge is deliberately conservative: legacy SoC-delta values are retained for any bucket
with fewer than 20 power samples, so `self_consumption` 80%/90% keep their old, slower
0.96/0.71 kW. 118 decision + 16 optimizer tests pass against the new params.

**`self_consumption` deliberately left at 1.67 kW** pending tomorrow's data. One day is not
enough to bet the demand charge on. If 5 kW persists, fill times drop ~3× and holding for
cheap windows becomes the correct default — which is what the user's instinct has been
saying all day.

### Dashboard

`input_boolean.agent_manual_override` existed but was on no dashboard. The Energy Agent
dashboard is `mode: storage` (UI-managed), so the card must be pasted via the UI rather
than committed here. Card YAML supplied: the toggle, live SoC/reserve/target/mode/battery
power/price, and two buttons calling `rest_command.powerwall_set_backup_reserve` at 85%
and 5%.

---

## 2026-07-22 (session 17c — TWO HA instances found; live config 7 weeks stale; consolidated)

**Found while deploying the manual-override kill-switch.** There were two Home
Assistant instances running, and the repo's `config/` was a copy that neither read.

| | Mac Studio | Raspberry Pi |
|---|---|---|
| Config dir | `/Users/simonmonk/homeassistant/config` | `/home/simonmonk/homeassistant/config` |
| `configuration.yaml` | Jun 4 | Jun 8 |
| `automations.yaml` | Jun 4, 25 automations | Jun 4, 25 automations |

**The Pi is the live one** — it is what the agent talks to (`HA_URL` defaults to
`localhost:8123` and the agent runs on the Pi) and what the browser dashboard at
`http://energypi.local:8123` shows. The Mac container is vestigial, left over from
starting on the Mac and moving to the Pi for deployment without consolidating.
(The Cloudflare tunnel still points at the Mac — Phase 3, not yet done.)

**Consequence: fixes recorded as "deployed" had never run.** Live was 7 weeks behind
the repo (27 automations vs 25; 20 identical, 5 changed, 2 missing).

**The serious one — autonomous mode was unusable on peak days.** `battery_grid_charge_target`
was missing its 85% peak-month floor (the Jun 5 fix), so it read **16%** against a
SoC of 66%. `battery_autonomous_revert_target_reached` triggers on
`tessie_charge >= grid_charge_target` — permanently true — gated only by its
`mode == autonomous` condition. Any escalation to autonomous would therefore have been
reverted to self_consumption with reserve dropped to 5% within 30 seconds. On a peak
day with unreliable solar, autonomous escalation *is* the demand-window protection.
This is exactly the failure the Jun 5 floor fix was written to prevent; it had simply
never reached the running system.

Also never deployed: the Jun 23 emergency-charge hardening (20¢ ceiling + 85% peak
target), the 1-minute demand-window warning debounce, `sensor_watchdog_morning` (the
watchdog meant to catch stale sensors was itself not running), and `ev_demand_window_guard`.

**Deployed 10:41, before the 15:00 demand window.** Backup to
`~/homeassistant/config-backups/20260722-1041`, `check_config` clean, then targeted
reloads (`input_boolean`/`template`/`automation`) — no HA restart, no control gap.
Verified after: `battery_grid_charge_target` **16 → 85**, `input_boolean.agent_manual_override`
present and off, `sensor.grid_export_kw` live, both new automations loaded and on.
`./deploy_ha_config.sh --check` now reports zero drift.

**Phase 2 — `deploy_ha_config.sh` added.** Backs up, copies, validates with
`check_config`, rolls back automatically on failure, then reloads and verifies.
`--check` diffs without touching anything. `CLAUDE.md` corrected — it had described
`config/automations.yaml` as "the actual running automations", which is what allowed
this drift to go unnoticed for seven weeks.

**Phase 3 — done, same session.** Before touching anything, checked what actually pointed
at the Mac: **nothing did.** cloudflared on the Pi already routed `agent.sol.io` →
`http://localhost:8123`, i.e. the Pi's own HA — so CONTEXT's "→ `192.168.68.70:8123`"
was stale and no tunnel change was needed. The agent's `HA_URL` is `localhost:8123` on
the Pi, and the browser dashboard is `energypi.local:8123`. No cloudflared on the Mac.
No `influxdb:` in the deployed config.

Retired with `docker stop homeassistant` + `docker update --restart=no` (reversible via
`docker start`, but two instances is the bug). Verified after: `agent.sol.io` **200**,
`energypi.local:8123` **200**, nothing listening on Mac:8123, and all agent sensors
reading normally (SoC, grid charge target 85, price, Solcast, the override helper).

**One thing I could not explain**: earlier in the session the *Mac* HA logged my two API
calls (`/api/services/input_boolean/reload`, `/api/states/input_boolean.agent_manual_override`)
from a Cloudflare source IP, even though both the tunnel and the agent point at the Pi.
Recorded rather than rationalised. It does not change the conclusion — and an HA instance
reachable by a route nobody could account for is an argument for retiring it, not against.

**Also surfaced (pre-existing, not fixed)**: `shell_command.push_virtual_sensors` points at
a Mac path *and* the script sits outside the container's `/config` mount, so
`restore_virtual_sensors_on_startup` cannot work on the Pi. Self-heals via the hourly
`demand_window_summary.py --post` cron. Added to todo.

**Resolved**: the reserve=5%-after-setting-85% anomaly was the user manually overriding via
`rest_command.powerwall_set_backup_reserve` — not a system fault. Dropped from the todo.

---

## 2026-07-22 (session 17b — manual override kill-switch)

**Built at the user's request** after they watched the agent grid-charge at ~5 kW at
10:12 while 7¢ was visible at 13:00, and asked whether anything let them intervene.
Nothing did — the only `input_boolean` was `ev_schedule_active`.

`input_boolean.agent_manual_override`: while ON the rule layer still computes and logs
its verdict (shadow/divergence data keeps accumulating, cycles tagged `manual_override`
in `decisions.jsonl`) but sends no commands, leaving whatever reserve and mode the user
set in place.

Design decisions:
- **Rule 2 is never suppressed.** The demand-window reserve guard runs earlier in
  `run_agent()` and is untouched, as are the HA safety automations. Manual override can
  cost money; it cannot cause a demand-charge breach.
- **Auto-expires after 12h** (`MANUAL_OVERRIDE_MAX_HOURS`) so a forgotten toggle can't
  silently disable the agent for days. Expiry is loud.
- **Fails open** — if HA is unreachable the agent keeps control rather than going passive
  on a peak day. A 404 (helper not defined) is treated as off, silently.
- **Hold verdicts are suppressed too.** A hold otherwise drives reserve back to 5% and
  would undo the user's manual setting.

9 tests covering off/on/expiry/fail-open, charge and hold suppression, and resumption.
118 decision + 16 optimizer tests pass.

---

## 2026-07-22 (session 17 — LP optimiser was blind to SoC for 7 weeks)

**Found via `/morning` three-way analysis.** `optimizer_context.soc_now_pct` was **50.0 on all 196 recent cycles** while real SoC ranged 4–95%. Not a tuning artefact — the LP never saw the battery.

**Root cause**: `optimize_battery()` read `state.get("soc_pct", state.get("soc", 50.0))`, but `energy_agent.py` passes the full state dict, where SoC lives at `state["battery"]["soc_pct"]`. Neither top-level key existed, so it silently took the 50.0 default every cycle from the 2026-06-01 wire-in until today. `is_peak_month`, `home_load_kw` and `solar_unreliable` are all genuinely top-level, so only SoC was affected — and only SoC had a plausible-looking default that never raised.

**Why the 12 unit tests never caught it**: they construct a *flat* state dict (`{"soc_pct": 40, ...}`), which is not the shape production passes. The tests and the call site disagreed about the contract and nothing checked.

**This explains the divergence pattern exactly:**
- 13× `peak_deadline_autonomous` → `mpc_hold`: Jul 21 09:00, real SoC **8%**, LP assumed 50% → saw no urgency and held on a peak day with unreliable solar.
- 7× `target_met` → `mpc_charge_grid`: Jul 21 14:00, real SoC **87%**, LP assumed 50% → proposed charging *to 73%*, below where the battery already sat. Incoherent output, same cause.

**Fix (two parts):**
1. `energy_agent.py` now flattens SoC explicitly before the call: `_opt_state["soc_pct"] = (_opt_state.get("battery") or {}).get("soc_pct")`.
2. `optimizer.py` gained `_require_soc_pct()`, which reads top-level `soc_pct`/`soc` and **raises `ValueError` if absent** rather than defaulting. The caller's try/except logs the failure and skips the shadow verdict — recording no verdict is strictly better than recording a confident one computed from a fictional battery.

**Tests**: 4 regression tests added (nested state raises, absent state raises, LP distinguishes 8% from 95%, reports real SoC). 16 optimizer + 109 decision = **125 pass**.

**Consequence — prior LP conclusions are void.** Every three-way divergence finding from 2026-06-01 to today was computed against a constant-SoC solver:
- The `todo.md` blocker "LP defers to cheapest slot; det charges at first acceptable slot" was never validated.
- Session 13's "divergences predominantly cause (c), LP trusts the Solcast point forecast" does not hold.
- The 2026-06-23 `solar_unreliable` LP fix was tuned against corrupted comparisons — it is probably still correct on its own merits, but it was not the cause of the divergences it was credited with fixing.

**Phase 4 divergence clock restarts today.** Need a fresh week of clean three-way data before the LP-to-control-path question is discussable.

**First clean observation**: with real SoC wired in, at 33% SoC / peak month / zero solar / flat 12¢, the LP holds for 4.5h then charges 33%→55% immediately before the demand window — economically indifferent under flat prices, but it takes *zero* margin against forecast error. That is a genuine cause-(c) robustness question (the `risk` knob / conservative solar quantile), and now for the first time it is actually measurable.

**Live confirmation, 10:00 cycle**: `soc=47`, `lp_sees=47.0`. Fix verified in production. First clean divergence immediately followed — det `solar_sponge_floor/charge` vs LP `mpc_hold` with `grid_charge_now_kw=0.0`, i.e. exactly the "defer to the last feasible slot" behaviour predicted above.

---

### RETRACTED: "charge rate model is mis-specified"

**I claimed earlier today that the self_consumption charge rate model was mis-specified, with a long right tail to p90 ~4 kW. That was wrong, and the error was mine.**

The trigger was real: SoC went 33% → 47% in one 30-min cycle where both endpoint records read `self_consumption`. I queried the DB for self_consumption charging intervals and found mean 1.94 / median 1.62 / **p90 4.05** / max 5.13 kW, and concluded the model's ~1.4 kW point estimates hid a fat tail.

**The query was wrong.** It filtered on `battery_mode` at the *start* of each interval only, never checking the mode at the end. Re-running with `a.mode == b.mode` enforced:

| Query | n | mean | median | p90 | max |
|---|---|---|---|---|---|
| mode at start only (mine, wrong) | 166 | 1.94 | 1.62 | **4.05** | 5.13 |
| mode same at both ends (correct) | 139 | 1.51 | 1.61 | **1.89** | 3.78 |

Listing every interval above 3 kW under the bad query: **23 of 24 are `self_consumption → autonomous` transitions.** The battery escalated to autonomous mid-interval and charged at ~5 kW; I attributed that to self_consumption. `build_models.py` had this right all along — its SQL requires `a.battery_mode = b.battery_mode`.

**The existing model is accurate.** self_consumption is genuinely ~1.35–1.68 kW with a tight spread (p25 1.35 / median 1.61 / p90 1.89). No systematic tail exists. The three covariate tests (reserve−SoC gap, reserve-raise transient, cheap-window state) were run on the same contaminated sample and carry no weight either way.

**Consequences of the retraction:**
- The claim that this morning's "deadline is marginal" warning was a model artefact is **withdrawn**. The model was not being pessimistic.
- Today's deadline does look fine, but for the plain reason that SoC reached 47% by 10:00 — from there 85% is ~3.4h at ~1.5 kW, i.e. ~13:25, inside the 2:55pm deadline.
- Today's 33%→47% jump remains **unexplained**. One genuine same-mode interval above 3 kW exists in 45 days (2026-07-08, 33%→45%), so it is a rare outlier rather than a tail. A SoC sensor glitch at the 09:30 reading (which broke an otherwise smooth decline) is at least as likely. Not worth chasing on one data point — note and move on.
- The percentile fields added to `build_models.py` are kept, but as cheap visibility rather than the fix I argued for. The distribution is tight; the mean is a fair summary today.

**Lesson**: I trusted an ad-hoc query over a reviewed script that disagreed with it, and wrote the conclusion into three files before checking which was right. When a quick query contradicts existing tested code, the query is the likelier suspect.

---

### `build_models.py` had never run — three bugs on first execution

Attempting the Phase 2.5-B activation surfaced that the script (written in a cloud session, commit `fc77fea`) had never once been executed.

1. **SyntaxError, line 180** — backslash-escaped quote inside an f-string expression. Invalid on *every* Python version: PEP 701 (3.12) permits quote reuse, but the expression is still parsed as real Python where `\"` is a line continuation. Fixed by hoisting the date out.

2. **Solar correction keys shifted 10 hours (critical)** — `ts` is stored offset-aware (`+10:00`) and SQLite's `strftime('%H', ts)` normalises to UTC. Local 09:30 → `"23"`, local 10:00 → `"0"`. The first run emitted ratios only under hours 00–06 and 22–23 — Sydney daylight seen from UTC. `optimizer._build_solar_series()` looks up local `"09"`…`"16"`, would have found nothing, and applied no correction at all during daylight. Inert rather than dangerous, but the corrector would silently never have worked. Now uses `datetime.fromisoformat(ts).hour`, which respects the stored offset and is DST-correct.

3. **Solar keys not zero-padded** — wrote `str(9)` = `"9"`; the optimizer looks up `key[11:13]` = `"09"`. Hours 00–09 would miss even after the UTC fix. Now `f"{hour:02d}"`.

4. *(latent)* **Charge rate joined `b.id = a.id + 1` and divided by a hardcoded 0.5h.** Table adjacency is not time adjacency — restarts, cron misses and the 141 rows deleted in session 12 leave id-consecutive rows far apart in time. Now measures real elapsed time and keeps only ~30-min intervals. In practice 0 pairs were skipped, so this was latent, but the guard stays.

**The solar corrector is the headline result.** Solcast over-forecasts systematically and hugely in the winter morning:

| Local hour | actual/Solcast | n |
|---|---|---|
| 08:00 | **0.143** | 55 |
| 09:00 | **0.164** | 76 |
| 10:00 | 0.215 | 83 |
| 11:00 | 0.407 | 90 |
| 12:00 | 0.613 | 88 |
| 13:00 | 0.736 | 87 |
| 14:00 | 0.682 | 88 |
| 15:00 | 0.608 | 88 |
| 16:00 | 0.437 | 24 |

Solcast is out by ~7× at 8am, ~6× at 9am, converging to ~1.4× at 1pm. Consistent with flat-roof panels and a low winter sun angle. All hours far exceed `MIN_SAMPLES=5`. This also reframes this morning's "solar at 7% of forecast" alarm: at 09:30 in July that is **normal**, not a sensor fault.

Autonomous buckets now populate (~5 kW at 20–50% SoC, tapering to 0.97 kW at 90%) but n=2–5, mostly below `MIN_SAMPLES`, so most buckets still fall back.

**`model_params.json` not committed** — the Pi copy was restored from backup pending review of the numbers above, per the instruction in `todo.md` to check them before committing.

---

## 2026-06-27 (session 16b — remote access, overseas)

**Remote access attempt**: tried SSH to Pi (192.168.0.67) from iPad via Terminus while overseas on home VPN. VPN only routes 192.168.68.0/24 (TNAS/Mac subnet); Pi is on 192.168.0.x — unreachable directly. TNAS jump host attempt failed: Pi uses key-only SSH auth, key lives on Mac. Mac Studio (192.168.68.70) would work as jump host but Remote Login status unknown. Deferred to next month when back home.

**Outstanding action**: run `build_models.py` on Pi to complete Phase 2.5-B activation. Commands captured in todo.md under "Immediate — DO FIRST when back at home".

---

## 2026-06-27 (session 16 — Rule 26: physics-based overnight hold, 3× refinements)

**Root cause investigation**: Battery charged at 5am at 24¢ despite cheaper prices at 4am and 6am (realized: 19¢ → 24¢ → 19¢). Root cause: in peak months, the peak block intercepts all decisions before `overnight_hold` (Rule 20) can fire. Inside the peak block, `_cheapest_go_hard_slot()` found no cheaper feasible slot — Amber's ~6h forecast window likely showed the spike continuing at 5am. `peak_charge_now` fired.

**Rule 26 — three design iterations:**

**Version 1** (`is_night AND hours_to_2:55 ≥ 6h AND overnight_hold`): time-based, with 25% SoC floor inherited from overnight_hold. Catches the 5am case.

**Version 2** (`is_night AND hours_to_2:55 ≥ 6h AND price > 10¢`): removed the 25% SoC floor — battery should be allowed to drain toward 5% while waiting for Solar Sponge, not forced to charge just because SoC is below 25%.

**Version 3 — final** (`fill_fast_85 < hours_to_2:55 - 2h AND price > 10¢`): replaced `is_night` time-boundary with physics. Key insight: at 7am when `is_night` flips False, `peak_deadline_selfcons` fires if `fill_slow_85 ≥ hours_to_2:55 - 1h`. At 7am, SoC=5%: fill_slow_85≈7.4h ≥ 6.9h → fires and starts slow charging at 24¢. But fill_fast_85=2.16h: autonomous mode can reach 85% from 5% by 12:10pm. The agent should hold, wait for Solar Sponge (10am), then go hard cheaply. The condition `fill_fast_85 < hours_to_2:55 - 2h` means "autonomous has ≥2h of margin" — no point charging at elevated prices when Solar Sponge will be cheaper and we have ample time.

**`peak_charge_now` semantics after Rule 26**: now fires primarily when price ≤ 10¢ (already at Solar Sponge floor, no point waiting). For above-threshold prices, Rule 26 intervenes whenever autonomous has ≥2h of margin.

**Unit tests**: 3 Rule 26 tests added; 1 existing test (`test_peak_charge_now_when_no_cheaper_slot`) updated from 17¢/8:30am scenario (which Rule 26 now correctly intercepts) to 10¢/8:30am (at Solar Sponge floor — charge now). 109 tests, all pass.

**decisions.jsonl / daily_energy.jsonl not available** in this remote session (Pi-only, gitignored). Three-way shadow analysis and daily energy journal review could not be completed. Run `/morning` from Pi or Mac for those.

## 2026-06-10 (session 13 — LLM narrative prompt fixes: FIT/EV confusion, spread definition, Rule 10 deprioritised)

**Morning review**: three demand window passes Jun 7–9 confirmed on Pi (daily_energy.jsonl synced via SSH — Mac copy stale at Jun 5 due to Pi cron not pushing data back to git). Jun 6 recorded as borderline fail (0.56 kW peak, below billing threshold) during the Phase 5 cutover day. data_logger healthy: 178 rows Jun 6–10, 0 undecided rows. Phase 2.5-A (charge rate model) buildable ~2026-06-13.

**Three-way shadow analysis**: LLM↔det 82.3%, LLM↔opt 80.6%, opt↔det 88.5%, three-way consensus 76.6% (252 records). LP divergences predominantly cause (c) — trusts Solcast point forecast and holds while det correctly charges as insurance. Two LP bugs confirmed: (1) charges when target already met (`mpc_charge_grid` at soc=84–100% when det says `target_met`), (2) `solar_sponge_floor` rule not implemented in LP. LP not ready for control path.

**LLM narrative fix 1 — FIT/EV confusion**: at 7:30am LLM cited FIT price (feed-in tariff) as the reason for Zappi mode selection, which is wrong — FIT has no bearing on EV charging except Case 6 (negative-FIT solar dump). Fixed in `SYSTEM_PROMPT`: EV cases block now explicitly labels FIT as relevant *only* to Case 6, and instructs the LLM never to cite FIT for standard Eco/Fast/Eco+ selections.

**LLM narrative fix 2 — spread definition**: at 8:30am LLM defined `spread_c` as `import_price − FIT` (buy vs sell), which is wrong. `spread_c` is `current_import_price − forward_min_c` (buy now vs buy later). Fixed in `SYSTEM_PROMPT`: added explicit CRITICAL block defining spread as the "buy now vs buy later" saving, and explicitly prohibiting the import-minus-FIT definition.

Root cause of both errors: Phase 6 prompt slim removed all arithmetic context but left `fit_price_cents_kwh` visible in state. LLM had no definition of spread and latched onto FIT as the nearest available price variable.

**Rule 10 deprioritised**: decided not to build price spike arbitrage as a manual rule. In peak months, spikes almost always occur inside the 3–9pm demand window — discharging to sell risks a demand charge breach (~$100/month) that dwarfs any FIT revenue. Outside the demand window, spikes are rare on EA116. Revisit only if LP becomes authoritative (it can model the trade-off explicitly). `energy_rules.md` Rule 10 and `todo.md` updated to reflect this decision.

## 2026-06-09 (session 12 — race condition fix, peak_deadline_autonomous fix, sensor watchdog, data_logger dedup, Phase 6 prompt slim)

**Race condition: `battery_low_soc_emergency_charge` automation vs det layer HOLD.** HA automation fired seconds before agent cycle, setting reserve=20%. Det layer then ran HOLD verdict but only cleared reserve when `reserve > SoC` — sensor lag (slow Tessie poll) meant agent read stale reserve=5% and left 20% in place, causing grid charging. Two-part fix: (1) removed 20% minimum floor from automation action (now uses `grid_charge_target` directly, capped at 95%), (2) HOLD verdict now unconditionally sets reserve=5% when reserve > 5%, regardless of stale SoC sensor. Root cause: HA automation existed to protect against running down to 0% on a genuinely cloudy day — but the det layer already handles this via `overnight_hold` and `solar_sponge_floor` rules. 20% floor was vestigial and conflicting.

**`peak_deadline_autonomous` firing unnecessarily.** When current price was already the cheapest in the forecast horizon (Solar Sponge price), the deadline rule was still escalating to autonomous because `fill_slow_85 >= hours_to_2_55`. Fixed with price check: if `price <= forward_min` (cheapest upcoming price), use `self_consumption` (no need to rush to autonomous when we're already in the cheapest window).

**SolarEdge sensor stuck at 27W for 3 days.** Not a code bug. Router WiFi port was turned off (firmware update?). Inverter reconnected after WiFi restored. HA integration was silently returning stale data. Diagnosis: `sensor.solaredge_energy_today` enabled as daily validation metric.

**Sensor watchdog automation added** (`sensor_watchdog_morning`). Fires at 09:30 daily and on HA start. Checks 8 sensors (SolarEdge, Tessie, Solcast ×2, Amber ×2, Powerwall ×2) for `unavailable`/`unknown` state or >2h staleness. Sends persistent HA notification if any sensor is stale.

**data_logger double-insert bug fixed.** `get_current_state()` was called twice per cycle (once by `run_agent()`, once by LLM tool) — each call inserted a new row via `log_cycle_start()`, leaving the first row permanently undecided. Fix: `_cycle_context["db_cycle_id"]` guard — only inserts on first call per cycle. 141 orphaned rows cleaned from Pi DB via SQL (VACUUM had to run in separate connection outside transaction).

**Phase 6 — system prompt slimmed.** Prompt reduced from ~470 lines to ~65 lines (86% reduction). All deadline maths, spread tables, fill-time calculations, wait-and-go-hard strategy, deferral limits, Solar Sponge floor implementation, and escalation rules removed — the deterministic layer handles all of these. LLM prompt now states its role explicitly: narrative logger only, `set_*` calls are no-ops, summarise what the rule layer did from the shadow block.

## 2026-06-07 (session 11 — Tesla app reserve fix, hold+reserve bug fix, git cleanup)

**Root cause of reserve=80% drift during demand window — confirmed and fixed.**

June 6 JSONL review showed `reserve_before=80%` at every demand window cycle despite the pre-flight guard setting 5% each cycle. Investigation found: the **Tesla app had backup reserve set to 80%**. When Tessie's cloud command to set 5% didn't fully persist to Powerwall hardware (e.g. Tessie session lag or brief disconnection), the Tesla firmware fell back to its app-stored value of 80%.

Fix: Tesla app backup reserve manually set to **5%**. Now the firmware fallback is safe — agent/guard commands always override upward as needed, but any missed command defaults to 5% (harmless) rather than 80% (causes demand window breach).

This explains the full chain:
- Session 9 (Jun 5): reserve_before=80% throughout demand window — Tesla app at 80%.
- Session 10 (Jun 6): same pattern, corrected manually at 18:48 by LLM narrative.
- Session 11 (Jun 7): Tesla app reset to 5%. Pre-flight guard + `_guarded_set_reserve()` should now hold clean.

Also identified: 12 automations listed as "disabled" in CONTEXT.md have no `enabled: false` in automations.yaml — HA UI enable/disable state is not reflected in the YAML. Confirmed via HA UI: `battery_winter_overnight_precharge` and `battery_cloudy_day_topup` are disabled. Remaining 10 need verification. Most critical to confirm disabled: `battery_cheap_window_autonomous_charge` (sets reserve=100% when cheap window opens — directly conflicts with agent).

**Hold + reserve > SoC bug fixed.** `_execute_deterministic_verdict()` was doing nothing on hold verdicts. If reserve was above SoC (e.g. 80% reserve, 28% SoC), the Powerwall would grid-charge at whatever price was current even while the agent was holding for a cheaper slot. Fix: any hold verdict now actively sets reserve=5% if reserve > SoC. 94 tests pass.

**EV price thresholds changed to `<=`** — slider value is now inclusive. "EV Standard Price = 12¢" now charges at exactly 12¢, not only below it.

**Operational data files untracked from git** — `decisions.jsonl`, `daily_energy.jsonl`, `agent_decisions.log` now gitignored and Pi-only. Standard Pi command: `git pull && agent/venv/bin/python agent/energy_agent.py`

**5% battery floor vs 0%**: 5% is conservative choice. Tesla firmware has its own cell-protection floor regardless. 0% would give ~0.67 kWh more discharge during demand window. Not changed — low priority.

**Solar forecast inaccuracy**: Solcast overestimates by ~2.5× in June (actual/forecast ratio 0.39–0.45 all week). `solar_unreliable` flag fires correctly and det layer ignores solar forecast when set. Simple scalar correction (~0.4×) could be applied to `remaining_today` now using existing decisions.jsonl data. Proper Model 1 (OLS per-hour correction) buildable ~2026-06-20.

**Phase 5 cutover verified clean.** All June 6 charging decisions driven by deterministic layer. LLM correctly narrative-only throughout. Pre-charge: autonomous from 09:31 (SoC 21%→82%), reverted to self_consumption at 12:00, target reached by 13:30. Demand window entered at 100% SoC.

---

## 2026-06-06 (session 10 continued — demand window reserve bug, Phase 5 cutover, data logger)

**Demand window reserve stuck at 80% — 7 consecutive cycles (18:30–21:00).**
Agent was confusing the pre-charge target (reach 85% SoC by 2:55pm) with a floor to maintain during the demand window. Pre-flight guard dropped reserve to 5% at cycle start, but LLM then overrode it back to 85% reasoning "SoC < 85%, I should charge." Battery couldn't discharge; all home load came from grid.

Two fixes deployed:
1. `_guarded_set_reserve()` in TOOL_MAP — blocks any set_reserve(N > 10) during 3–9pm peak months. Returns error string without API call.
2. Explicit system prompt instruction: 85% target is a pre-charge goal, NOT a floor during the window. Reserve must stay at 5% during demand window.

**Phase 5 cutover — deterministic layer now authoritative.**
Root cause of the demand window bug: LLM reasons from first principles and can construct valid-sounding wrong answers. Rule tree cannot. `DETERMINISTIC_AUTHORITATIVE = True` added. `compute_decision_context()` now executes all set_* actions before the LLM runs. LLM runs narrative-only; its set_* calls are no-op'd. `log_decision()` unchanged — JSONL written per cycle. Kill-switch: `DETERMINISTIC_AUTHORITATIVE = False`.

**data_logger.py wired into energy_agent.py.**
`energy_log.db` now created on startup. Three call sites added (all guarded by `_HAVE_DATA_LOGGER`): `log_cycle_start` after state read, `log_price_forecast` after forecast read, `log_agent_decision` inside `log_decision`. Phase 2.5-A clock started — charge rate model buildable after ~1 week (target ~2026-06-13).

## 2026-06-06 (session 10 — premature charging bug, Tessie SoC guard, hold ≠ arming)

**Bug identified: agent charged battery at 8:30am while intending to wait for Solar Sponge.**

At ~07:45am battery was at 18% SoC with Solar Sponge (7–11¢) starting at 10am, ~2.25h away. The agent correctly reasoned "wait for Solar Sponge" but executed `set_reserve(85%)` as a "preparation" step — not understanding that `backup_reserve_percent > current_soc` is the Powerwall's charging trigger. The moment reserve was set to 85%, the Powerwall started pulling from grid at 14¢ — exactly the price we were waiting to avoid.

Root cause: the 20% "emergency charge" threshold was incorrectly being used as a floor to top up before a cheap window. The right behaviour: if the battery can survive to the cheap window above the Powerwall's 5% absolute floor, take no action at all.

**Fix 1 — Hold ≠ arming (system prompt CRITICAL block).**

Added explicit guidance: *"Do NOT raise reserve while waiting for a cheaper window."* Reserve should only be raised above 5% if `projected_soc ≤ 5%` — i.e., the battery will hit the absolute floor before the window opens.

Formula: `projected_soc = current_soc − (hours_to_window × home_load_kw / 13.5 × 100)`

- `projected_soc > 5%` → leave reserve at 5%. Battery survives; charge cheap.
- `projected_soc ≤ 5%` → set reserve to `drain_to_window + 8%` — survival minimum only.

Example from the bug: SoC=18%, load=0.6kW, 2.25h to Solar Sponge → projected = 18 − 10 = 8% → above floor → **no action**.

Updated Rule 1 (Low SoC survival check) and Rule 7 Step 1 in `energy_rules.md` to match.

**Fix 2 — Tessie SoC=0 sanity guard (`_build_battery_state()`).**

Overnight log showed Tessie returning SoC=0% at 06:30am while gateway correctly read 27%. Old code likely panicked and set reserve=80%, causing unnecessary 14¢ grid charging for the 07:00 and 07:30am cycles (logs missing — confirms old code ran). The 08:07am manual run found reserve=80% with SoC=26%, diagnosed the false alarm, and correctly dropped reserve to 5%.

Fix: new `_build_battery_state()` function. If Tessie returns 0%, or gateway reads more than 15% above Tessie when gateway is reliable (`gateway > reserve`), substitute gateway and set `tessie_soc_failed=True`. The `gateway > reserve` guard correctly excludes cases where reserve is high and gateway is floor-clipped — it only fires when gateway is genuinely above the reserve floor and therefore trustworthy.

Three new fields in battery state dict: `soc_tessie_pct`, `soc_gateway_pct`, `tessie_soc_failed`. System prompt updated to explain these fields and when `soc_pct` may differ from Tessie.

**Overnight observation (Jun 5/6 midnight–06:30am):** 12 consecutive correct overnight holds (Rule 20 — overnight hold). Agent correctly deferred charging to Solar Sponge each cycle. SoC drained from ~75% to 27% overnight without grid charging. All 12 cycles showed `deferral_detected=True` but correctly overridden by confirmed-cheap-window logic — correct behaviour.

**Manual Pi run (08:07am):** venv path issue surfaced — `python3 agent/energy_agent.py` fails with ModuleNotFoundError; must use `agent/venv/bin/python agent/energy_agent.py`. Agent correctly found reserve stuck at 80% (from Tessie=0 panic), dropped it to 5% via Tessie API. Solar Sponge then charged correctly.

**08:10am escalation to autonomous — discussed:** the agent escalated to autonomous at ~08:10am (manual run). User flagged this was too early — autonomous should only be warranted when we're 3h from the demand window and short of target. Noted as expected behaviour: graduated solar underdelivery response logic (self_consumption first, autonomous only near the deadline) is already implemented in Rules 22/23 but may need threshold tuning as June data accumulates.

**Discussed: LLM commentary is the dominant Anthropic cost (~$97/month).** Re-architecture Phase 7 (selective narrative — skip LLM on routine hold/overnight cycles, call LLM only on high-stakes decisions) would reduce this to near-zero. Phase 5 cutover is the prerequisite.

**Committed: 5 commits (8c01c1f, 045a074, 2eaf092, 04cc062, 854893c + 88cc39a gitignore).** All 86 tests pass. Pi picks up changes on next cron cycle.

**Second bug cluster discovered — premature charging again at 09:25am.**

Despite the hold≠arming CRITICAL block, agent charged at 11¢ at 09:25am. Root cause: **decision tree ordering bug** in `compute_decision_context()`. `peak_deadline_selfcons` was evaluated before `wait_for_cheap_go_hard`. At 09:25am `fill_slow_85=5.24h ≥ deadline-1h=4.5h` → `peak_deadline_selfcons` fired and the LLM followed it, setting reserve=85% at 11¢ when Solar Sponge (7¢) was 35 minutes away.

**Fix 3 — Decision tree reorder (3957e8c):** moved `wait_for_cheap_go_hard` and Solar Sponge cases (`peak_sponge_go_hard`, `peak_sponge_selfcons`, `solar_sponge_floor`) before `peak_deadline_selfcons`. `peak_deadline_selfcons` now only fires if no cheaper go-hard slot exists AND there's no Solar Sponge window available.

**Fix 4 — `_detect_zero_solar` false positive suppression (00fac85):** On the same morning (clear sky), agent declared `zero_solar_day=True` before 10am because the lagged SolarEdge sensor showed ~27W throughout the morning ramp. Fix: if `solcast_remaining > 2.0 kWh AND now_h < 10.0`, suppress zero-solar. At 10am+ actual zero readings become valid evidence.

**Fix 5 — Solar sensor switch (9a67c27):** Root cause of the 27W reading: agent was reading `sensor.solaredge_current_power` (SolarEdge cloud API, ~15-min lag). Real-time sensor is `sensor.solar_power_w` (template wrapping Powerwall gateway `sensor.tesla_powerwall_2_solar_power`, real-time). Changed ENTITIES dict to use `sensor.solar_power_w`. At the time of detection: lagged sensor = 27W, real-time sensor = 354–412W.

**Fix 6 — `_detect_zero_solar` stale history override (073a6e2):** After the sensor switch, stale JSONL records from the old sensor still showed ≤0.1 kW, keeping `zero_solar_day=True` for several cycles. Fix: if current reading > 0.1 kW and sensor is available, return False immediately regardless of history.

**Dashboard card fix — Solar Forecast vs Actual (apexcharts):** Card second series was using `sensor.tesla_powerwall_2_solar_power` (kW = 0.412) with `transform: return x / 1000` → displayed 0.000412, rounded to "0 W". Fixed by switching to `sensor.tesla_powerwall_2_solar_power` without transform (native kW scale) and removing `* 1000` from the Solcast `data_generator` — both series now in kW. Using the Powerwall sensor rather than `sensor.solar_power_w` because the Powerwall sensor has recorder history; `solar_power_w` is a template sensor that may not be recorded.

## 2026-06-05 (session 9 continued — Pi deployment, Cloudflare Tunnel, repo consolidation)

**Raspberry Pi 5 deployment — agent now running on Pi.**

Pi details: `simonmonk@energypi.local` / `192.168.0.67`, running Raspberry Pi OS Lite 64-bit on a 1TB SSD (confirmed `/dev/sda2`, not SD card). Python 3.13.5 installed.

Steps completed:
- SSH key auth set up (Mac → Pi)
- Pi SSH key added to GitHub (`energypi` key)
- Cloned `home-energy-agent` repo via SSH to `~/home-energy-agent`
- Python venv at `~/home-energy-agent/agent/venv` with all deps (anthropic, pytz, requests, scipy, numpy)
- `agent/.env` created on Pi with `HA_URL=http://192.168.68.70:8123` + all API keys
- `HA_URL`, `HA_TOKEN`, `TESSIE_TOKEN`, `TESSIE_SITE_ID` made env-var-configurable in `energy_agent.py` (defaults unchanged for Mac; Pi overrides via `.env`)
- Dry run confirmed: Pi correctly reads HA sensors on Mac Studio at LAN IP
- **Mac cron removed** — Pi now owns all three cron jobs
- Pi cron: every 30 min with `git pull -q` before each run (deploy = `git push` from Mac)
- Pi cron: daily energy log at 21:05, demand window summary hourly

**Cloudflare Tunnel — HA accessible at `https://agent.sol.io`.**

- `cloudflared` installed on Pi from Cloudflare's official APT repo
- Tunnel `home-energy-agent` created (ID: `1f5203ff-866e-4c28-ab13-c55009ccc2b9`)
- `cloudflared` config at `/etc/cloudflared/config.yml` pointing to `http://192.168.68.70:8123`
- DNS CNAME added manually in Cloudflare dashboard: `agent.sol.io → <tunnel-id>.cfargotunnel.com` (Proxied)
- `cloudflared` running as systemd service, connected via Sydney edge (`syd06`, `syd01`)
- HA `configuration.yaml` updated: `http: use_x_forwarded_for: true` + `trusted_proxies` includes Pi subnet `192.168.0.0/24`, Mac subnet `192.168.68.0/24`, Docker bridge `172.16.0.0/12`
- HA external URL set to `https://agent.sol.io` in HA Settings → Network
- **Confirmed working**: Chrome ✅, HA Mac app ✅, iOS HA app on WiFi ✅, iOS HA app on mobile data ✅
- Safari on Mac fails (iCloud Private Relay interference) — not a concern, HA app preferred

**Repo consolidation.**

- `home-energy-automation` (phone repo, older state) archived and deleted
- `home-energy-console` renamed to `home-energy-agent` on GitHub
- Local git remote updated to `https://github.com/OriginalNomad/home-energy-agent.git`
- `ARCHITECTURE.md` and `agent/data_logger.py` pulled from phone branch and merged in
- `/morning` skill updated to read ARCHITECTURE.md (step 6) and added "Architecture progress" section (6th standup item)

**Dev workflow going forward:**
- Develop on Mac Studio → `git push` → Pi pulls automatically before each cron run
- HA remains on Mac Studio for now; future session: migrate HA to Pi via Docker

## 2026-06-05 (session 9 — receding horizon charging, NameError bug fix, battery_grid_charge_target fix)

**Morning standup:** Jun 4 demand window passed (97% SoC at 3pm, 0.048kW peak import). Three-way divergence: LLM↔det 74%, LLM↔opt 76%, opt↔det 94%, three-way consensus 75%. LP still diverges on cloudy mornings (cause-c: trusts solar point forecast). Phase 5 cutover blocked until LP consumes `solar_unreliable`.

**Bug 1 fixed: `_demand_reserve_guard_fired` NameError broke JSONL + HA notifications since June 2.**

Root cause: variable was set inside `run_agent()` but never initialised at module level. Every cycle since session 6 (Jun 2) raised `NameError` in `log_decision()`, silently killing: JSONL writes (no records after 2026-06-04T23:30 AEST), `persistent_notification` pushes, HA logbook entries, and dashboard helper updates (`input_text.battery_decision_action` stuck on Jun 4 13:30). Plain-text log continued because it's the first line of `log_decision()`, before the crash. Fix: added `_demand_reserve_guard_fired: bool = False` at module level.

**Bug 2 fixed: `battery_grid_charge_target` incorrectly reverted autonomous mode immediately on unreliable-solar days.**

Root cause: template sensor computed `95 − (solcast_remaining / 13.5 × 100)`. On Jun 5 morning with Solcast claiming 11kWh remaining, the sensor returned 13%. Battery at 26% triggered `battery_autonomous_revert_target_reached` immediately (`26 >= 13`), reverting autonomous mode within 30s and blocking the fast charge. Fix: added peak-month floor — in peak months before 3pm, `battery_grid_charge_target` is clamped to a minimum of 85%. Sensor now shows 85% on cloudy peak days instead of an over-optimistic Solcast-derived low value. Live reload confirmed: sensor updated to 85%.

**New strategy: wait-and-go-hard + receding horizon Solar Sponge charging.**

User insight: on peak days with grid charge needed, the correct strategy is not "charge at 1.7kW now" but "find the cheapest upcoming slot where fast-fill still fits the deadline, wait for it, then go hard at 5kW." Each cycle should also reassess the charging rate as solar arrives — drop from 5kW to 1.7kW if fill_slow now fits; hold if solar is covering the remaining gap.

Implemented:

- `_cheapest_go_hard_slot()`: scans price forecast for cheapest slot where `hours_until + fill_fast_85h + 0.5h ≤ deadline`. Conservative SoC projection (home load drain, no solar credit). Returns (price, hours_until) or None.
- `wait_for_cheap_go_hard`: peak month, grid charge needed, cheaper feasible slot ≥1¢ ahead → hold and wait.
- `peak_charge_now`: peak month, grid charge needed, no cheaper slot → charge at self_consumption now.
- `peak_sponge_go_hard`: in Solar Sponge, fill_slow ≥ deadline − 1h → autonomous (tight, must go hard).
- `peak_sponge_selfcons`: in Solar Sponge, fill_slow fits comfortably → self_consumption. Next cycle reassesses as solar data improves.
- Receding horizon principle added to system prompt: every cycle is an independent optimization. Mode can change as solar improves or prices shift. `battery_autonomous_revert_target_reached` is a safety net, not the primary rate controller.
- `go_hard_slot` field exposed in decision context, REFERENCE block, and JSONL `computed_context`.

86 unit tests, all pass.

**Live validation (Jun 5, 9:21am):** agent correctly held at 8:30am (17¢, cheaper window ahead at ~14¢), then escalated to autonomous + reserve=100% at 9:21am when `fill_slow=4.69h, deadline=5.58h, margin=0.89h < 1h buffer, no cheaper slot ahead`. After Bug 2 fix, autonomous mode held correctly until battery reached 85%.

**Discussed: 85% fixed target is too blunt on flat-price days with variable solar.** On days with flat prices (no cheaper window) and unreliable solar, the optimal target should be derived from expected 3-9pm load, not always 85%. The LP optimizer naturally computes partial-fill targets. This is a future improvement — for today, 85% is the correct conservative choice given solar at 17% of forecast.

**Architecture note:** `battery_autonomous_revert_target_reached` automation uses `sensor.battery_grid_charge_target` as the stop condition. With the peak-month 85% floor now in place, this correctly stops autonomous charging at the demand-window target on all solar conditions.

## 2026-06-04 (session 8 — EV charging logic rework)

**Morning standup:** Jun 3 demand window passed (98% SoC at 3pm, 0.008kW peak import). Three-way divergence analysis: LLM↔det 83%, LLM↔opt 77%, opt↔det 93%. LP optimiser not yet Phase 5 ready — it doesn't consume the `solar_unreliable` flag, so it systematically holds on cloudy mornings while LLM+det correctly charge. LP cutover blocked until this is fixed.

**EV charging logic rewritten (cause: EV was charging at 13¢ despite user expecting 10¢ threshold).**

Root cause: the old Cases 4/5 gated on `amber_in_cheap_window` (Amber's binary sensor), which is True throughout the Solar Sponge window regardless of actual price. `ev_ultra_cheap_threshold_c` only controlled the "go Fast" case (Case 2), not whether EV charged at all.

Fix: replaced `amber_in_cheap_window` + 3-phase Eco/Fast sub-logic with two explicit price sliders:
- `ev_standard_price_c` (new entity, default 10¢) — Eco (slow charge) when price below this
- `ev_ultra_cheap_threshold_c` (existing, default 5¢) — Fast when price below this
- `ev_min_charge_price_c` (new entity, default 20¢) — ceiling for below-minimum emergency Fast; replaces hardcoded 20¢

`ev_eco_gap_c` entity removed (no longer used). Demand window always forces Eco+ regardless of price.

New priority order: demand window → below-min → FIT negative → target met → ultra cheap → standard → Eco+ default.

All three new sliders added to `configuration.yaml` and wired into agent. 75 tests pass. Verified live: 13:30 cycle at 11¢ with standard threshold 10¢ correctly logged `ev_price_too_high → Eco+`.

## 2026-06-03 (session 7 — solar-sufficiency hold, LP horizon extension, schema fix)

**Items 1–4 from morning standup — all implemented and tested.**

**Item 1 + 3 — Deterministic layer: home load deduction + solar-sufficiency hold**

Root cause identified for the `peak_target_met` at SoC=25% divergence seen in the morning standup: `kwh_needed_85` was computed against raw Solcast `remaining` kWh, not net of home consumption. On a sunny day with 10+ kWh remaining, the battery looked "covered" even at 25% SoC because home load consuming 7-10 kWh of that solar was not being deducted.

Fix: `net_expected_solar = max(expected_solar - home_load_kw * solar_window_h, 0.0)` is now used in both the peak and non-peak branches. For peak: window = hours_to_2:55pm. For non-peak: capped at 7h.

`peak_target_met` renamed to `peak_solar_will_cover` when SoC < 85% — the two cases are semantically different and were causing confusion in divergence analysis.

New `solar_will_cover` rule in the non-peak path: if reliable solar forecast (net of home load) can cover the gap to cost_target before 1pm, hold. This encodes the human insight from the morning standup: on a sunny forecast day, hold-until-you-must is correct — not trickle-charging from grid.

68 tests, all pass (was 60).

**Item 2 — LP optimiser horizon extension**

The core divergence cause: Amber's ~6h forecast window ends before the 15:00–21:00 demand window on peak mornings, so the LP never sees the `demand_penalty_c = 1000 ¢/kWh` on those slots and holds/solar-only instead of pre-charging.

Fix: `_build_hourly_price_model()` builds a per-hour-of-day median price table from the last 7 days of decisions.jsonl. `_extend_forecast_to_demand_window()` appends synthetic 30-min slots from the end of the Amber forecast to 22:00 using this model. The LP optimizer now receives the extended forecast each cycle.

New optimizer test 7: cloudy peak morning + zero solar + short horizon → LP may hold; same scenario + extended horizon showing demand window → LP pre-charges. All 12 optimizer tests pass.

**Item 4 — daily_energy.jsonl schema**

- `solar.accuracy` renamed to `solar.forecast_vs_actual_ratio` (explicit semantics; 0.17 on Jun 2 = solar delivered only 17% of forecast)
- `agent.forecast_accuracy_category` added: "good"/"poor"/"unreliable" based on fraction of daytime cycles with unreliable solar. Jun 2 would score "unreliable"; Jun 1 would score "good". This is the #1 predictor of demand-window breach days for a future learning agent.

**Demand window today (Jun 3):**
SoC was 30% at 08:30, reserve set to 85% via Solar Sponge (7¢). Watch whether solar delivers today and whether the agent needs to escalate to autonomous. The new `solar_will_cover` rule should prevent unnecessary trickle-charging if the solar forecast is accurate.

---

## 2026-06-02 (session 6 continued — demand window incident + HA rest_command fix)

**Demand window breach incident — 7pm grid import during cooking**

At ~7pm user noticed grid was powering cooking load instead of the battery, during the demand window (3–9pm peak month). Root cause chain:

1. Agent charged battery to 81% today (target was 85%) — SoC stalled at 81%, reserve stayed at 80% (the charging floor)
2. At 2:55pm, `battery_pre_demand_window_reset` automation fired but **immediately errored**: `Action rest_command.powerwall_set_mode not found`
3. Reserve stayed at 80% through the entire demand window — battery pinned at its own floor, unable to discharge
4. When cooking spike hit at 7pm, Powerwall had nowhere to go → grid import

**Root cause: `rest_command` integration had been broken since HA restart on June 1 06:23.** The `powerwall_set_mode` payload was truncated in the container config at startup (`{{ mode }` instead of `{{ mode }}"}`). The session 5 fix corrected the file at 17:06 that day, but HA does not retry integrations that failed at startup — `reload_all` doesn't help. The integration was silently dead for ~36 hours.

**Immediate fix:** called Tessie API directly to drop reserve to 5% (`{"backup_reserve_percent": 5}` → 200 OK). Battery resumed discharging; grid import dropped to ~0W. SoC was 62% with reserve now 5%.

**Permanent fix:** restarted HA via `POST /api/services/homeassistant/restart`. After restart both `rest_command.powerwall_set_backup_reserve` and `rest_command.powerwall_set_mode` loaded cleanly. `battery_pre_demand_window_reset` will work correctly from tomorrow.

**Verified post-restart state:** SoC=62%, reserve=5%, mode=self_consumption, grid=0.001kW — battery discharging normally, demand window safe for remainder of evening.

**Agent pre-flight guard implemented** (`agent/energy_agent.py`, `run_agent()` — added same session):
- **Demand-window reserve guard**: at cycle start, before LLM runs — if peak month AND 15:00–21:00 AND `reserve > 10%`, calls `set_powerwall_reserve(5)` via Tessie directly. Bypasses HA rest_commands entirely. Logs warning to stderr. Would have caught tonight's breach at the 15:00 cycle instead of 19:00.
- **HA rest_command health check**: each cycle checks `/api/services` for `rest_command` domain; warns loudly if missing. Would have surfaced the June 1 failure immediately rather than 36h later.
- Both additions are in a `try/except` so failures are non-fatal to the main cycle.

## 2026-06-02 (session 6 — demand-window outcome logging + HA monitor cards)

**Built comprehensive daily energy journal** — a per-day record of everything a learning agent needs to reconstruct what happened and why, persisted to `daily_energy.jsonl` (survives HA recorder's ~10-day rolloff) and surfaced in HA via two dashboard cards.

- **`agent/log_daily_energy.py`** — comprehensive daily energy journal, cron at 21:05. Queries HA history API for the full day + reads `decisions.jsonl`. One JSON record per day to `agent/daily_energy.jsonl`, capturing:
  - **Solar**: Solcast forecast vs actual inverter output, accuracy ratio
  - **Battery**: SoC at midnight / 9am / 3pm / 9pm, min SoC during demand window
  - **Load**: total home consumption, demand-window load
  - **Grid**: total import/export, import during Solar Sponge and demand window separately
  - **Price**: min/max/mean for overnight, Solar Sponge, demand window, full day, and FIT
  - **Demand window**: billing-accurate pass/fail (EA116 peak 30-min avg kW, threshold 0.10 kW)
  - **Agent**: total/charge cycles, modes used, rules fired (deterministic + optimiser), shadow match rates, forecast unreliable count, 3pm SoC goal vs projected, daily API cost
- **Supersedes `log_demand_window.py`** — the old file only tracked demand window pass/fail. The new journal captures the full context so a future analyst/learning agent can answer "why did this day pass or fail?" without any other data source.
- **Metric correction (important):** first cut measured kWh imported and flagged June 1 as FAIL on 0.058 kWh. But per `ea116_tariff.md` §1 / Rule 2, the bill is set by the **single highest 30-minute *average* import (kW)** in the month — not kWh, not instantaneous peak. Reworked to compute the peak clock-aligned 30-min-average import. June 1 → **PASS at 0.038 kW** (38 W avg, worst block 20:30). Pass threshold = 0.10 kW.
- **`agent/demand_window_summary.py`** — reads `daily_energy.jsonl` and **pushes `sensor.demand_window_monitor` into HA via the REST API** (state = this month's peak 30-min import kW = the billed number; attributes = rolling 30-day per-day history). Crons: daily 21:05 (after recompute) + hourly (keeps the sensor alive across HA restarts, since `/api/states` is non-persistent).
- **Why REST-push, not a template/utility_meter sensor:** the agent runs on the host; HA runs isolated in Docker and its `/config` has diverged from both the repo and the docker-compose host-mount path. Pushing state from the host sidesteps the divergence entirely and keeps the JSON as the single source of truth.
- **Two Markdown dashboard cards** (native, no custom-card dependency) driven by that sensor's attributes: (1) peak-30min-import bars per day + month headline; (2) pass/fail timeline with worst 30-min block and min SoC. Both Jinja templates validated against live HA via `/api/template`.
- **Backfill patterns visible in first 7 days**: May 29 hit SoC 5% at 9am with 17 kWh grid import and Solcast accuracy 0.45; June 1 had Solcast accuracy only 0.41 (worse forecast) but reached 99% by 3pm — the difference: June is peak month so the agent prioritised the deadline.

**Config-divergence finding (flagged for follow-up):** the running HA is the Docker container (up 7 days, serving :8123); its `/config/configuration.yaml` (Jun 1 17:06) matches the repo copy but is ~50 min ahead of the docker-compose bind-mount path `/Users/simonmonk/homeassistant/config` (Jun 1 16:17). So edits to the repo `config/` do not reliably reach the running HA. Also seen in the live log: `rest_command.powerwall_set_backup_reserve not found` at 2026-06-01 11:00 — the agent's reserve command had been failing to load that morning (the Content-Type/payload bug); container config mtime is after the fix, so likely resolved, but worth confirming the rest_commands now load cleanly.

## 2026-06-01 (session 5 — overnight hold rule, card fixes, June 1 peak month starts)

**Overnight hold rule added (Rule 20):**

Observed 2026-05-31 20:30: agent charged battery to 95% overnight at 14-15¢ despite Solar Sponge at 6-8¢ being 8-12h away. Root cause: the Amber 12h forecast didn't reach tomorrow's Solar Sponge prices, so `forward_min` showed 13¢ (not 6¢), and the deferral_limit fired — "no cheaper window visible, charge now."

Fix: added `overnight_hold` flag — when nighttime (20:00–07:00) AND price > `SOLAR_SPONGE_PRICE_THRESHOLD` (10¢) AND SoC > 25%, hold and wait for Solar Sponge. Solar Sponge is a structural tariff feature, not a forecast — it's always there. The demand window only applies 3–9pm; Rule 13 morning deadline maths handles peak months from 9am. No pre-charge needed.

`overnight_hold` inserted into decision tree BEFORE `deferral_limit` so it can't be overridden by repeated holds. Peak month exception: if tomorrow solar outlook is overcast AND price < 15¢, pre-charge is justified — but Rule 13 handles this during daylight cycles, not overnight. 60 unit tests pass.

**Battery Forecast card fixes:**
1. Evening mode (after 3pm): now shows charging status when active ("🔌 charging 1.65 kW → 95% in ~2h") rather than always showing "solar done · battery discharging"
2. Goal/projected section hidden after 3pm (non-peak) — not relevant when solar is done
3. Reserve display: removed stale `input_number.battery_decision_reserve_set` helper value; now reads `sensor.powerwall_backup_reserve` (Tessie) only — eliminates "If Consumption · Reserve: 80% (Powerwall: 5%)" confusion
4. Goal SoC: reads agent's actual reserve target (when > 20%) rather than hardcoded 80/85%

**Overnight behaviour observed (May 31 evening):**
- 16:30: agent correctly dropped reserve to 5%, letting battery discharge
- 17:00–19:30: correctly held, waiting for 11¢ overnight window
- 20:30: deferral_limit incorrectly fired, charged to 95% at 14-15¢
- This is the exact scenario overnight_hold prevents from June 1 onwards

**June 1 peak month — first live demand window test:**
System enters first peak month. Agent must now:
- Apply `is_peak_month = True` from first morning cycle
- Run 85% SoC by 2:55pm deadline maths every cycle from 9am
- `battery_pre_demand_window_reset` fires at 2:55pm as backstop

**HA configuration.yaml — two bugs fixed (session 5 continuation):**

1. **`Content-Type` key was crashing HA's annotated YAML loader** — HA's custom `annotatedyaml` parser was failing to parse `Content-Type: "application/json"` as a YAML key (error: "while scanning a simple key… could not find expected ':'"). Fix: quote the key as `"Content-Type": "application/json"`. Applied to both `rest_command` blocks. The error had been silently present since at least 06:15 on June 1 (pre-dating this session); HA was loading but warning.

2. **`rest_command` payload truncated** — the `configuration.yaml` payload line `{"default_real_mode": "{{ mode }}"}` was truncated in the file, ending at `{{ mode }` (missing `}}"`). Cause unclear (likely a previous partial save). Fixed by rewriting the `rest_command` section and switching both payloads from `>-` block scalar to single-quoted strings (`'{"default_real_mode": "{{ mode }}"}'`), which is the recommended format for Jinja2 templates in rest_command payloads.

3. **`card-mod` installed as a frontend module** — added `extra_module_url: /hacsfiles/lovelace-card-mod/card-mod.js?hacstag=190927524421` to `frontend:` in `configuration.yaml`. card-mod confirmed loading (card background colour test passed). Attempted to use it for icon colour customisation on binary sensor entity rows; abandoned as low-priority (shadow DOM piercing complexity not worth it for cosmetic change).

**Note on HA config sync:** The Docker container at `/config/` diverges from the repo copy at `config/`. The container runs HA's actual config; the repo is a separate copy maintained manually. Changes made to the container via `docker exec` (not via editing the repo file) include the `Content-Type` fix and payload rewrite.

**June 1 demand window — PASSED. First live peak-month test successful.** ✅

Complete cycle trace:
- 00:00–07:30: agent held overnight (overnight_hold Rule 20 working), SoC drained 72%→50% through home load. No overnight charging at 11–16¢. Rule 20 validation: ✅
- 09:30: Solar Sponge begins, agent raised reserve to 85%, charging started at 11¢
- 09:30–14:30: Solar + grid charged 39%→96% at 7–11¢ (Solar Sponge window). Agent correctly used `set_reserve(85%)` and held mode at `self_consumption`.
- 13:30: demand target (85%) reached. Agent held from 14:30 onwards.
- 15:00: SoC = **99%** entering the demand window. No grid import needed.
- 15:30: SoC = **100%**. Battery fully charged.
- 15:00–17:30: agent held throughout the demand window, battery discharging naturally (100%→91%) to power home load. Zero grid imports. Rule 2 (no demand window import) maintained. ✅
- `battery_pre_demand_window_reset` automation (2:55pm backstop): did not need to fire — agent covered it.

This is the first confirmation that the full system (overnight_hold + Solar Sponge + peak-month deadline maths + demand window hold) works end-to-end on a live peak day.

**LP optimiser during demand window:** correctly said `hold/mpc_solar_only` through the charging phase (solar filling battery) and `hold/mpc_hold` during the demand window (no charging needed). Agrees with LLM+rules on this well-defined scenario — promising signal for the live three-way review.

**Architecture assessment → PRODUCT.md "Optimisation Engine — Depth".** Core finding: the system approximates, with an ever-growing hand-tuned rule stack, the solution to a finite-horizon optimal control problem. The deterministic shadow layer is a good *bridge* (testable) but still a rule tree needing endless edge-case patches; the right endpoint is to **compute** the optimum (LP/MPC), which is also the Sol direction. Wrote up the full target architecture: what MPC is + why receding-horizon re-planning is robust to forecast error; the forecast-uncertainty toolkit (per-site calibration → ensemble → nowcasting → distributions/robust MPC against a risk-tuned quantile → two-tier safety/opportunity); the "separate what varies from what's universal" principle (three per-user models: intent→objective, devices→dynamics, tariff→prices into one universal core); the three self-learning loops (per-site calibration / fleet-cohort priors / human-gated meta-analyst); two non-negotiables (learning never touches safety; validate fleet-wide via shadow mode); LLM repositioned to elicitation/explanation/degradation/analyst; synthesis + 5-step migration path. Roadmap gained **Phase 5 — Self-learning**. Two deterministic-layer weaknesses noted for later: `spread_too_small` ignores absolute cheapness at low SoC; no next-day peak-demand lookahead (overnight_hold/Rule 20 is the rule-side answer to the same scenario).

**LP optimiser shadow prototype (`agent/optimizer.py`) — migration-path step 2.** Pure receding-horizon LP (scipy HiGHS; scipy present on the agent's `/usr/bin/python3`). Reads the *same* state + price + solar forecasts as the LLM and `compute_decision_context()` and returns a verdict in the *same* `{action, target_pct, mode, rule_fired}` shape for direct A/B.
- Per 30-min slot vars = charge/discharge/import/export/soc; minimise `Σ(price·gi − feedin·ge + wear·(c+d))·Δt` minus terminal value on stored energy; constraints = power balance, SoC recursion w/ efficiency, bounds.
- **Demand window = heavy import penalty 3–9 pm (peak months), not a fixed 85%/2:55pm rule** — the LP pre-charges exactly enough to cover the evening load from battery (derived from forecasts). Encodes the asymmetric loss; always feasible. `risk` knob scales solar down / load up (the elicited risk-aversion → quantile hook).
- Verdict map: grid-sourced charge slot 0 > 0.3 kW ⇒ charge (autonomous > 2.5 kW); solar-only/none ⇒ hold.
- **`agent/test_optimizer.py` — 9 assertions, all pass** (cheap-now charges; flat+full holds; negative→autonomous; peak-month pre-charges before window; sunny→hold; risk knob never reduces protective charging). `test_decision.py` still 60/60.
- Demo (`python3 agent/optimizer.py`) on the 10:00 June-1 cycle: optimiser said **hold/mpc_solar_only** (projected solar fills the battery) vs LLM+deterministic **charge to 85%** (`solar_sponge_floor`) — a real divergence; the optimiser trusts the solar forecast, the rules charge as cheap insurance. Exactly what robust-MPC (conservative solar quantile) resolves and what the three-way shadow exists to surface.
- **Shadow wiring (zero control-path risk):** `run_agent()` computes the optimiser verdict in a *separate* try/except (cannot affect the deterministic shadow or control); `log_decision()` writes `optimizer_verdict`, `optimizer_context`, `optimizer_action_match` (vs LLM), `optimizer_vs_deterministic` to `decisions.jsonl`. Guarded by `_HAVE_OPTIMIZER`. `energy_agent.py` compiles + imports clean, `_HAVE_OPTIMIZER = True`. From the next cron cycle every record carries a three-way A/B.

**Three-way divergence watch — tool + first findings (`agent/three_way_review.py`).** New analysis tool: reads `decisions.jsonl` and reports pairwise agreement (LLM↔rules, LLM↔optimiser, optimiser↔rules) + three-way consensus + a divergence list, highlighting cycles where the optimiser disagrees with *both* others. Live records use their logged `optimizer_verdict`; older records are **back-filled** by re-running `optimize_battery()`. **Important back-fill caveat:** the back-fill reconstructs solar from each record's `solar_this_hour_kwh`/`solar_next_hour_kwh` via `_synth_solar_from_record()` — a crude, likely *over*-stated proxy — so back-filled optimiser verdicts are biased toward "solar will cover it / hold". Live `optimizer_verdict` records (from the 11:00 cron onward) use the real solar forecast and are the trustworthy ones. `/morning` rewritten to a three-way analysis (was 2-way shadow) with the new field names and the (a) bug / (b) LLM-caution / (c) optimiser-trusts-forecast taxonomy. (Tooling note: an initial `dict | None` annotation crashed silently on the agent's Python 3.9 — fixed to `Optional[dict]`; numbers below are from the corrected run.)

First run — 77 cycles, 31 May 00:00 → 1 Jun 10:30, **all back-filled** (so read with the caveat above):
- three-way consensus 56%; **LLM↔deterministic 82%**; LLM↔optimiser 69%; optimiser↔rules 61%.
- **Headline: the back-filled optimiser chose `hold` on all 77 cycles — it never once charged.** It under-charges relative to both LLM and rules across the board. Two co-primary causes, both expected:
  1. **Synthetic-solar back-fill bias** — the reconstructed solar overstates generation, so the LP concludes solar covers the load and returns `mpc_solar_only`. This is a measurement artifact of back-fill, *not* the live optimiser; only live records settle it.
  2. **Horizon length** — Amber's forecast is ~6h, so a 10–11am cycle sees only to ~4pm. On a Solar Sponge day those 3–4pm prices are still cheap (6–9¢); the expensive evening demand-window prices (5–9pm) that justify pre-charging are *beyond the horizon*, so the LP sees flat-cheap with no arbitrage incentive and holds. The rule layer compensates with structural knowledge the LP lacks (Solar Sponge always < evening; 85% by 2:55pm).
- Risk-knob sensitivity (solar quantile): risk=0.6 flipped only ~3 good-solar afternoon cycles to charge; it did **not** materially change the picture. The solar quantile is a *second-order* fix.
- Honest read of who was right on the divergences: mixed and not yet conclusive from back-fill. Notably at 20:30–21:00 on 31 May the optimiser held at 14–15¢ where the LLM *and* rules charged — and that charge is exactly the overnight-at-high-price mistake that motivated Rule 20 the same day, so the optimiser's hold looks *correct* there. Conversely on the midday Solar Sponge cycles the rules' "charge cheap as insurance" is the safer call on a peak day. This is precisely the (b)-vs-(c) tension the watch exists to adjudicate — needs live data.
- LLM↔deterministic at 82% is consistent with prior reviews (the rule layer tracks the LLM well); the optimiser is the outlier and is **not yet trustworthy from back-fill alone**.
- **Two fixes before the optimiser means anything: (1) longer price horizon** — synthesise evening/overnight prices from the historical p25/p75-by-time-of-day model, OR apply the 3–9pm import penalty to the whole block regardless of forecast length; **(2) collect live `optimizer_verdict` records** (real solar) and re-run the watch on those only, ignoring back-fill. Both added to todo.

**LP horizon bug diagnosed.** The LP's `demand_penalty_c=1000` on grid import during 3–9pm is correctly applied to whichever slots in the Amber forecast fall within that window — and the 6h forecast does reach 15:00–16:00 on a morning cycle, so the penalty IS firing for those slots. The bug is more subtle: with good solar, the LP correctly sees "solar fills the battery → no grid charge needed → hold". With zero/poor solar and battery draining to 5% by 15:00, the LP should pre-charge but holds instead — likely because the load-coverage cost at the penalty rate for 1–2 demand-window slots is still smaller than the pre-charge cost in the LP's maths (since only 1–2 slots are in the demand window, not all 6). The fix (horizon extension to 24h) exposes all 4–6h of the demand window, making the penalty unavoidable and much more expensive than pre-charging. This is the confirmed priority-1 fix before any cutover. Horizon extension starts next.

**Migration plan — LP-authoritative (biased for sooner):**

| Date | Work |
|------|------|
| **Today (June 1)** | Watch 2:55pm demand window live — first validation of the whole system. LP shadow logs via cron. |
| **June 2** | Build synthetic horizon extension in `optimizer.py` (p25/p75-by-hour beyond Amber ~6h); add test; confirm LP charges on simulated cloudy peak morning |
| **June 3** | Monitor live `optimizer_verdict` records (real solar, not back-fill); run `three_way_review.py --live-only`; watch 2:55pm again |
| **June 4** | If 48h of live LP data is clean on peak-day charging → flip `OPTIMIZER_AUTHORITATIVE = True`. LLM still runs but only generates narrative; deterministic layer becomes safety override |
| **June 7–14** | Slim system prompt (remove LP-replicated arithmetic); implement selective LLM — only called on divergent cycles or emergency rules |

**Architecture of the cutover:** `OPTIMIZER_AUTHORITATIVE` flag at the top of `energy_agent.py`. When True: LP verdict drives control commands; deterministic layer overrides if it fires higher urgency (`peak_deadline_autonomous`, `demand_window_active`); LLM runs only to produce the narrative summary and its `set_*` tool calls are no-op'd. Kill-switch: flip flag back to False. No git reset needed.

**hours_to_cheap_end / demand window question clarified.** Discussed why the agent reported "6+ hours to cheap window end" on a peak month day. Answer: the `hours_to_cheap_end` figure is a *price-shape* metric that scans for when prices exit the cheap band — it's not the operative deadline on peak days. In peak months, `hours_to_deadline = min(hours_to_2:55pm, hours_to_cheap_end)` ([energy_agent.py:1161](agent/energy_agent.py:1161)), so the 2:55pm constraint is already capping the decision arithmetic correctly. The 6h figure is also partly a flat-day fallback artifact (MIN_DAILY_SWING guard) and is misleading-but-harmless — the decision tree uses `hours_to_2_55` directly on peak branches. Presentation fix deferred as low priority.

---

## 2026-05-31 (session 4 — deferral_limit false-positive fix + morning analysis field names)

**EV Eco+/Fast progression + solar zero-detection threshold fixes:**

**FIT price integration + EV Case 6 (negative FIT solar dump):**

Added `sensor.1a_wigram_road_glebe_feed_in_price` and `_descriptor` to state read and JSONL log (`fit_price_c`). New EV Case 6: when FIT < 0¢ AND battery SoC ≥ 85% AND EV < 100%, switch EV to **Eco+** (not Fast) — Eco+ absorbs surplus solar that would otherwise export at negative price, without pulling from grid. Fast was initially used but corrected: the goal is to avoid paying to export, not to buy grid power. Battery threshold 85% ensures this only activates when battery is genuinely near full. 55 unit tests pass.

**`battery_autonomous_revert_target_reached` automation bug fixed:**

Automation was reverting reserve to 5% prematurely because it used Tessie OR gateway sensor. When reserve=100%, the gateway immediately reads 100% (it floors at reserve level), matching the grid_target_pct and triggering the revert within 30s — long before the battery actually reached the target. Fixed: changed trigger to Tessie sensor only. The 2-minute Tessie poll lag is acceptable; the gateway was unusable for this check.

**New HA input_number sliders added** (require HA restart to activate):
- `input_number.ev_ultra_cheap_threshold_c` (default 6¢)
- `input_number.ev_eco_gap_c` (default 1.5¢)
- `input_number.battery_charge_price_threshold_c` (default 12¢)
- `input_number.battery_max_insurance_floor_pct` (default 70%)

**Live observation 2026-05-31 14:38–15:00:**
Battery was at 73% with price at 6¢ and cheap window until 16:30. Historical model correctly targeted 95% (price at p25 floor). Agent set reserve=95% then escalated to autonomous+reserve=100% at 14:40 when automation prematurely reverted. After automation fix, battery charged cleanly to ~82% by 15:00 with agent maintaining reserve. FIT was -1¢ throughout — EV correctly held on Eco+ (already at 80% target; Case 6 didn't fire until battery ≥ 85%).

**Historical price model for grid target (non-peak, `HISTORICAL_PRICE_MODEL = True`):**

Replaces the static `cost_target` logic with a rolling price-percentile model that makes the grid charge target continuous and self-calibrating:

- `load_price_history(7)` reads the last 7 days of `price_c` from `decisions.jsonl` each cycle
- `_price_stats()` computes `p25` (cheap anchor) and `p75` (reference anchor) from those prices
- `price_position = (P_now − p25) / (p75 − p25)` — where current price sits in recent history (0=cheapest, 1=normal/expensive)
- **Solar trust**: `solar_trusted = forecast × confidence × price_position` — when prices are cheap (position→0), discount solar forecast (cost of over-charging is low, be aggressive from grid). At normal prices (position→1), full trust.
- **Insurance floor**: `floor = max_floor × (1 − price_position)` — maintain a minimum SoC proportional to how cheap prices are, guarding against the cheap window closing early.
- `cost_target = max(solar_adjusted_target, insurance_floor)`
- Falls back to legacy logic when: `HISTORICAL_PRICE_MODEL = False`, insufficient history (< 48 records), price history is flat (swing < 2¢), or peak month (demand deadline overrides anyway).
- `cost_target_method` field in JSONL (`historical` vs `legacy`) tracks which path fired.
- Rollback: set `HISTORICAL_PRICE_MODEL = False` at top of `energy_agent.py`.
- New HA slider: `input_number.battery_max_insurance_floor_pct` (default 70%).
- 52 unit tests pass.

**Solar-unreliable autonomous escalation (non-peak):** When `solar_unreliable=True`, self_consumption at 1.7 kW cannot be supplemented by uncertain solar, so the autonomous escalation threshold is tightened from `fill_slow >= deadline - 0.5h` to `fill_slow >= deadline - 1.5h`. If there's less than 1.5h of buffer at the slow rate and solar is unreliable, the agent escalates to autonomous (~5 kW) to fill the battery from grid while prices are still cheap rather than risking arriving at the evening spike short. New rule_fired: `nonpeak_solar_unreliable_autonomous`. System prompt updated with matching guidance. 47 unit tests pass.

**EV charging refinement (Cases 4 & 5):** When in a cheap window but a genuinely cheaper price is still coming (forward_min > 1.5¢ below current) AND EV is above the minimum SoC (no urgency), use Eco+ now and save Fast for the actual cheapest moment. New rule_fired values: `ev_case4_cheaper_upcoming` / `ev_case5_cheaper_upcoming`. When forward_min ≥ current − 1.5¢ (this IS the cheapest window), use Fast as before. System prompt updated to document the Eco+/Fast progression. This covers the user's scenario: EV at 50%, 8¢ now but 6¢ in 2h → Eco+ now → Fast when 6¢ arrives.

**Solar zero-detection threshold raised from 8am → 9am:** Two separate paths were firing too early on flat-roof panels in Sydney in late May/June:
1. `_detect_zero_solar`: guard raised from `now_h < 8` to `now_h < SOLAR_START_HOUR (9)`, and the recent-records check now only counts records from ts_hour ≥ 9. Prevents 8:30am false positives when the 8:00 record shows solar=0 (expected — sun angle too low on a flat roof).
2. `solar_unreliable` (accuracy-based): added `and now_h >= SOLAR_START_HOUR` gate. Before 9am, Solcast may forecast 1.2kWh but actual is 0 — this is expected dawn behaviour, not a forecast failure. Prevents the agent from declaring "unreliable forecast, treating as zero-solar day" all morning on sunny days. System prompt updated to say "after 9am" instead of "after 8am".

39 unit tests, all pass.

---

**Two shadow-layer data-quality bugs fixed:**

**Bug 1 — morning analysis wrong field names (cosmetic):** The `/morning` analysis script was reading `action`, `soc_pct`, `price_now_c` — fields that don't exist in the JSONL schema. Actual fields are `actions` (list), `soc`, `price_c`. This made every record look like it had null LLM decisions. The underlying data was fine; only the analysis display was wrong. Fixed: added a field-name reference table to `.claude/commands/morning.md`.

**Bug 2 — deferral_limit false-positive on overnight hold (logic fix):** The deterministic layer was firing `deferral_limit/charge` at 22:30–23:30 and 07:00–07:30 when the LLM correctly held, waiting for a 6¢ Solar Sponge window 7+ hours away. Root cause: `deferral_limit` only checked `deferral_detected` (3 holds with flat price) but not whether a genuinely cheaper window was incoming. Overnight, prices are flat at 13¢ but the forecast clearly shows 6¢ from 10am — `forward_min = 6¢`, well below current 13¢.

Fix: compute `forward_min = min(price_forecast)` (cheapest price in the full horizon, not just 6h), and gate `deferral_limit` on `forward_min >= price - 2.0`. If there's meaningfully cheaper power coming (>2¢ below current), holding is correct and deferral_limit is suppressed. Existing `nonpeak_deferral` test (flat 16¢ forecast, no cheaper window) still passes — deferral_limit still fires correctly when it's a genuine stuck-wait. New test `test_overnight_hold_for_cheap_window` added and passes. 30 unit tests total.

**`forward_min_c` added to JSONL `computed_context`** so future `/morning` reviews can see it in divergence records.

---

## 2026-05-30 (session 3 — deferral_limit ordering bug fixed)

**Shadow-layer `/morning` analysis — deterministic layer bug found and fixed:**

34 shadow records accumulated (15:30 yesterday → 07:30 today). Agreement rate was 41% (14/34), but all 20 divergences were the same single bug: `deferral_limit` branch in `compute_decision_context()` was ordered **before** the `target_met` (cost_target ≤ soc) check. Result: any time 3+ consecutive holds occurred with SoC already above the cost floor (normal overnight behaviour), the deterministic layer fired `charge/deferral_limit` erroneously. The LLM correctly held all 20 times.

Fix: swapped the two branches so `target_met` is checked first. 28 unit tests pass. Trivial reorder, no logic change — the deferral_limit rule is still correct; it now only fires when a genuine charge gap exists.

Current state: SoC=24% at 07:30, holding for Solar Sponge (forecast: 7¢ at 09:30, 6¢ from 11:30). LLM is correct to hold.

June 1 demand window activates Monday — backtest covered it, but not yet run live.

---

## 2026-05-29 (session 2 — forecast fix, backtest harness, SoC-sensor bug, shadow mode, cheap-end rewrite)

**`/morning` review extended — shadow-layer analysis section added (`.claude/commands/morning.md`):**

The morning summary is now 4 parts (was 3); the new part compares the LLM's actual decisions against the deterministic shadow layer from `decisions.jsonl` and reports: agreement rate (`shadow_action_match`/`shadow_mode_match`), each divergence with a right/wrong read, and a recommendation on advancing the re-architecture (Phase 4 collect → Phase 5 cutover with kill-switch → Phase 6 slim prompt). Handles the "too few records yet" case. This makes divergence review a standing daily habit through the June peak week.


**Price forecast bug fixed — mixed interval granularity:**

`get_price_forecast()` was not empty (todo was stale) but badly malformed. The Amber sensor returns *mixed* interval sizes: the first ~10 entries are 5-minute intervals, the rest are 30-minute. The code did `forecasts[:24]` assuming uniform 30-min ("12h"), so it actually saw ~7.5h, and the agent's `price_forecast_6h` (`[:12]`) was really ~1.8h. Worse, the `hours_to_cheap_end` sustained-rise scan compared intervals that were sometimes 5 min apart, sometimes 30 — making the deadline maths meaningless. Fix: resample all sub-intervals into uniform 30-min buckets (average price per bucket), so index × 0.5h is an accurate "hours from now" and the existing prose-based scan logic becomes valid. Added a fail-loud stderr warning when the forecast is empty.

**Peak-month backtest harness added (`agent/backtest.py`):**

Feeds the real agent (real system prompt + model) synthetic peak-month scenarios, stubbing every data-read and intercepting every write — nothing touches Tessie/HA. Purpose: validate the 2:55pm/85% demand-window logic before June 1, when it first matters live. 5 scenarios: cloudy-10am, cloudy-1:30pm (tight), sunny-11am, deferral-trap, 2:55pm-boundary.

**Backtest results — 4/5 correct, 1 real bug found:**

The agent correctly held on the sunny day, charged self_consumption when on-time, escalated to autonomous when tight, and fired the deferral limit. The 2:55pm-boundary scenario exposed a genuine bug: the agent trusted `soc_gateway_pct` (85%, floor-clipped to the reserve level) instead of the true `soc_pct` (Tessie, 50%), declared the demand-window target "achieved," and dropped reserve to 5% — which on a real June day would enter the 3-9pm window at 50% and risk a Rule 2 grid-import violation.

**Re-architecture Phase 1 + 2 — deterministic decision layer (shadow only, not yet wired in):**

Began moving the arithmetic the system prompt asks the LLM to do in its head into a pure Python function. Rationale: every edge-case fix over the last fortnight (deferral limit, hours_to_cheap_end, zero-solar, Solar Sponge floor) is a deterministic computation bolted on as prose — the LLM is bad at exactly this (mental arithmetic, array scanning, counting) and there's no verification when it errs.

- `compute_decision_context(state, price_forecast, recent_records, now)` — pure function (no HTTP, no clock reads, no globals). Computes hours_to_cheap_end, kwh_needed/fill times (both cost-target and 85% demand), zero_solar_day, deferral_detected, effective cost target (grid_target vs time-based substitute), spread, and a recommended verdict `{action, target_pct, mode, rule_fired}` via an ordered decision tree (demand window → peak deadline → Solar Sponge floor → deferral → spread table).
- `get_recent_records(n)` — parsed-dict version of the recent decisions (the existing function returns a formatted string; the pure function needs structured data).
- `agent/test_decision.py` — 26 assert-based unit tests, no API calls, run in ms. Cover hours_to_cheap_end (sustained rise vs blip), deferral/zero-solar detectors, and the verdict for every backtest scenario incl. the SoC-gateway divergence.

NOTE — this is NOT in the control path yet. Plan: shadow mode through early June (log computed verdict alongside the LLM's actual decision, measure divergence), cut over only after the first peak-month week. One divergence already visible: on the deferral-trap scenario the deterministic layer picks self_consumption (3.18h fill fits the 3.42h window) where the LLM over-escalated to autonomous — the kind of finding shadow mode is meant to surface.

**Phase 4 finding (first real divergence) — `_hours_to_cheap_end` under-reports urgency on a gradual price ramp:**

Live at 15:30 the LLM was charging in autonomous; the deterministic layer recommended `nonpeak_deadline_selfcons` (charge to 90% but at self_consumption). They agreed on action+target, diverged on mode. Investigation (prompted by Simon noticing the cheap window was visibly closing in ~30 min, not 1.5h):

- Forecast: 13.4 (now) → 15.7 (16:00) → 17.0 (16:30) → 19.0 (17:00, sustained).
- `_hours_to_cheap_end` anchors to *current* price and only flags "cheap end" at the first sustained **+4¢** step. 15.7 is +2.3, 17.0 is +3.6 — both under +4 — so it only triggers at the 19¢ step = **1.5h**.
- But the window is effectively closing at 16:00–16:30 (price already +2–3.6¢, Amber cheap flag/descriptor flipping). Real remaining cheap time ≈ **30 min**.
- Consequence: with only ~30 min left, self_consumption (`fill_slow_h`=1.59h) cannot reach 90%; only autonomous (`fill_fast_h`=0.54h ≈32min) makes it. **The LLM's autonomous call was correct; the deterministic recommendation was wrong** — because its urgency metric over-stated remaining cheap time on a gradual ramp.

Root cause: `+4¢-relative-to-current-price` threshold. On a stepwise jump it's fine; on a smooth climb off a low base it never accumulates +4¢ between adjacent intervals until the very end.

Proposed fix (HOLD until a few more June examples confirm the pattern): redefine cheap-end as hours until price crosses an **absolute** cheapness band (or until the Amber `in_cheap_window`/descriptor clears), rather than a relative jump off the current price. Candidate: cheap-end = first interval where `cents_kwh > min(current_price, today_cheap_band) + N` measured against an absolute reference, or simply consume Amber's own descriptor transition (very_low/low → neutral+). Keep the relative-jump test as a secondary trigger for genuine step events. `agent/energy_agent.py:784`.

This is exactly the divergence shadow mode was built to surface — captured for the Phase 4 review.

**Fix implemented — `_hours_to_cheap_end` rewritten as a scale-free daily-shape model (Option 1):**

Replaced the +4¢-relative-to-current-price test with a range-normalised cheap band, so the metric tracks the *structural shape* of the day (morning bump → noon trough → evening peak) regardless of absolute price level:

- `p_min` = cheapest interval ahead; `p_peak` = max price in the **evening window (15:00–21:00)** (anchored there so the morning bump doesn't inflate the range; falls back to forward max if no evening intervals in horizon).
- `rng = p_peak − p_min`; cheap band `T = p_min + α·rng`, `α = 0.30` (`CHEAP_BAND_ALPHA`).
- `hours_to_cheap_end` = hours to the right edge of the cheap region ahead (first sustained interval where price > T). Returns 0.0 if already above the band, 6.0 if it never ends in the horizon.
- **Flat-day guard:** if `rng < 5¢` (`MIN_DAILY_SWING`), return 6.0 — a flat day has no real trough/ramp, so 1¢ jitter must not register as a closing window.

Backtested against every forecast in `decisions.jsonl`: on flat May days (15–17¢, ~1–2¢ swing) the new metric returns 6.0 just like the old one (no false urgency); on the morning of a big-swing day (08:30, 41→16¢ descending) it returns 6.0 (trough still ahead — correct); and on the 15:30 evening ramp it returns **0.5h**, matching the eye and fixing the bug. Re-running the live 15:30 verdict now yields `charge/90%/autonomous` — **agreeing with the LLM**; the earlier false divergence is resolved. Added unit tests for the gradual-ramp and sub-5¢-jitter cases (28 pass). α/swing values are first-pass; revisit once June peak-month forecasts (larger swings) accumulate. `agent/energy_agent.py:784`.

**Re-architecture Phase 3 — shadow mode wired in (logs both decisions):**

The deterministic layer is now computed every live cycle and both decisions are logged side-by-side for divergence measurement. This is the data-collection step before any cutover.

- `run_agent()` precomputes `compute_decision_context()` before the LLM loop and injects `_format_decision_context()` output into the initial message as a "REFERENCE ONLY (you are still the decision-maker)" block — the LLM still decides; the helper is advisory.
- `_format_decision_context(ctx)` renders all derived figures (hours_to_cheap_end, kwh_needed, fill times, spread, flags) plus `>>> RECOMMENDED:` verdict.
- `log_decision()` now records `computed_verdict`, `computed_context`, `shadow_action_match` (did the LLM charge/not-charge match the recommendation), and `shadow_mode_match` (self_consumption vs autonomous) into `decisions.jsonl`.
- Dry-run verified: the shadow block renders and the agent references it in its reasoning ("aligns with the deterministic helper recommendation of 'target_met, hold'"). Cycle completes clean (exit 0).

NOT in the control path — the LLM's decision is still authoritative. Plan: collect divergence data through the first peak-month week (June), then decide on cutover. This directly enables the "use next week's data to validate" goal.

**Fix — SoC-sensor guidance added to system prompt:**

The system prompt had no battery-sensor section and never told the agent which SoC reading to trust (Rule 6 in energy_rules.md knew, but the prompt didn't). Added a CRITICAL block: always use `soc_pct` (Tessie true SoC); `soc_gateway_pct` is floor-clipped at the reserve level and lies upward whenever reserve > true SoC; never judge target-met off the gateway. Re-ran the boundary scenario: agent now correctly identifies true SoC=50%, ignores the gateway, and keeps charging instead of dropping reserve.



**Observed failure mode — agent deferring indefinitely on a forecast that never arrives:**

Battery sat at 5% SoC from midnight through ~10am while the agent held each cycle waiting for a 12–13¢ cheap window that never materialised (price stayed at 16–19¢ all morning). Each 30-min cycle the Amber forecast showed a cheap window "arriving in 2–3 hours" — agent rationally held each time, but the window kept moving. Agent is stateless between cycles so had no way to detect the pattern.

Root cause: no memory of prior deferral decisions + no time-based override when the forecast is repeatedly wrong.

**Rule 14 added — Solar Sponge minimum floor:**

EA116's Solar Sponge (10am–3pm) is structurally cheaper than evening prices on every day — not a forecast, a tariff fact. The agent was treating it as a variable "spread check" decision and deferring indefinitely waiting for an even cheaper window. Rule: during 10am–1pm, if SoC < 50%, always charge to at least 50% regardless of spread. This is a floor only — demand window or grid charge targets above 50% override it. Self-consumption is sufficient (no autonomous needed). Added to system prompt and energy_rules.md as Rule 14.

**Fix — short-term memory + escalation rules (Rule 13):**

1. **Short-term memory**: `get_recent_decisions(n=3)` reads the last 3 records from `decisions.jsonl` and injects them as a "Recent decisions" context block in the initial message of each cycle. The agent sees: `[09:00] hold, [09:30] hold, [10:00] hold` and can recognise the deferral pattern.

2. **Deferral limit**: if 2+ consecutive holds waiting for the same cheap window AND current price is within 2¢ of then — forecast is wrong, charge now at current price. Added to system prompt and Rule 13 in energy_rules.md.

3. **Time-based escalation (Rule 13)**:
   - Peak months: every cycle from 9am, calculate `kWh_needed / rate` vs `hours_to_2:55pm`. If self_consumption can't make the deadline, switch to autonomous immediately. Price irrelevant — demand charge is $100/month.
   - Non-peak months: if `hours_to_fill_slow ≥ hours_to_spike − 0.5h`, start self_consumption regardless of spread. After noon with battery < 30% and flat prices for 2+ cycles: charge now.
   - Quick-check heuristics added: past 12:30pm + <40% SoC + peak month = autonomous immediately.

4. **Task each cycle** updated: step 1 is now "review recent decisions before anything else."

Rule 13 added to energy_rules.md. System prompt updated to match.

**Zero-solar override added to system prompt:**

Agent kept citing "solar will arrive from 11am" as a reason to defer charging even when solar had been 0 kW for 2+ consecutive cycles during daylight. Root cause: the Solcast/Open-Meteo forecasts predicted solar clearing — the agent treated model prediction as more credible than actual evidence. Fix: explicit CRITICAL rule — if `solar=0.0kW` appears in 2+ of the last 3 cycles during daylight hours (after 8am), that is a zero-solar day. Do NOT cite weather model radiation forecasts as a reason to hold. Evidence beats predictions. The `solar_current_kw` field added to recent-decisions context format so agent can see the pattern.

**EV Case 5 bug fix:**

Agent left Zappi on Eco+ when battery was at 29% below reserve=70% and EV was at 34%. Agent said "Eco+ correctly" because it applied Solar Sponge caution ("don't use Fast during Solar Sponge if discharging") — but battery was BELOW reserve, so it cannot discharge. Case 5 (battery below reserve, charging from grid) explicitly allows Fast. Fix: rewrote EV section of system prompt with explicit numbered priority list (Cases 2/3/4/5) and an explicit note "Do NOT apply Solar Sponge caution to prevent Fast when Case 5 is active." CONTEXT.md EV policy updated to match.

**Battery forecast card redesign:**

Rebuilt the HA markdown card to show the decision context clearly:
- Goal by deadline (85% peak / 80% non-peak)
- Projected SoC with solar-accuracy scaling (0%/50%/100% of Solcast remaining)
- Grid charging contribution included in projection (was previously missing — caused "10% projected" when battery was actively charging)
- Gap in % and kWh with plain-English "Why" reasons
- "To close the gap" section with self-consumption vs autonomous ETAs, and flag when the deadline is too tight

**JSONL record additions and daily accuracy tracking:**

Three new fields added to every `decisions.jsonl` record:
- `goal_3pm_soc`: target SoC at 3pm (85% peak, 80% non-peak)
- `projected_3pm_soc`: solar-accuracy-adjusted projected SoC at 3pm (mirrors card logic)
- `price_forecast_6h_times`: ISO timestamps for each price forecast slot (joins with InfluxDB actuals later)

New function `_maybe_write_daily_accuracy(now)`: fires once after 3pm, checks if today's accuracy record exists, finds the actual 3pm SoC from the first post-3pm cycle, compares against morning projections (6am, 8am, 10am, 12pm cycle timestamps) and writes a `record_type: "daily_accuracy"` record with `projections`, `actual_3pm_soc`, and signed `projection_errors`. Foundation for the InfluxDB accuracy dashboard.

**Price risk asymmetry section added to system prompt:**

Added explicit framing: the spread table is symmetric but evening prices are not. If you charge at 15¢ and evening is 18¢, you overpaid 3¢. If you wait and evening hits 30¢+, you underpaid by 15¢ on what you missed. Spot prices have a fat right tail. Solar Sponge charging is insurance against that tail, not just an arbitrage calculation. Practical implication: the spread floor itself should always be met during Solar Sponge regardless of spread — which leads directly to Rule 14.

**Adaptive deadline calculation (hours_to_cheap_end) — replaces hours_to_spike:**

The old deadline logic used `hours_to_spike` = first forecast price > 30¢. This was broken in two ways:
1. On mild-spike days (prices going 15¢ → 19¢) it found nothing and defaulted to 6h, giving false "plenty of time" readings
2. In non-peak months where 3pm doesn't matter, 3pm was used as the deadline — wrong if cheap prices actually run until 4pm+

Replaced with `hours_to_cheap_end`: scan forward through 30-min forecast intervals for the first *sustained* price rise — two consecutive intervals both ≥ current_price + 4¢. That's the real deadline regardless of absolute price level.

- Non-peak months: `hours_to_cheap_end` is the deadline
- Peak months: `min(hours_to_2:55pm, hours_to_cheap_end)` — demand window remains the hard constraint
- No sustained rise found: use 6h (end of forecast)

Example: price 15¢ all day until 4pm then 20¢. Old logic: 30¢ not reached → 6h deadline (too loose). New logic: +4¢ sustained rise found at 4pm → hours_to_cheap_end = 5.5h from 10:30am. Self-consumption decision made correctly against real deadline.

Updated: system prompt SYSTEM_PROMPT (deadline-aware charging step 4, non-peak section), energy_rules.md (Rule 1 deadline table, Rule 13 non-peak section).

**HA battery forecast card updated for dynamic deadline:**

Card now scans the Amber forecast attribute directly in Jinja2 to compute `hours_to_cheap_end` (same algorithm as agent): first sustained +4¢ rise over two consecutive intervals. Non-peak months show "Goal by 4pm" (or actual dynamic time); peak months show "Goal by 3pm". All projection, gap, and "to close" calculations use `hours_to_deadline` rather than a hardcoded `hours_to_3pm`. Footer "kWh to 3pm" also updated to the real deadline time.

---

## 2026-05-28

**Agent bug fix — grid charging trigger mechanism:**

Observed at 14:00: agent said "self_consumption at reserve 5% is correct — grid will cover 1.3 kWh" but no grid draw occurred. Root cause: agent misunderstood the control mechanism. Grid charging in self_consumption mode ONLY happens when `backup_reserve_percent > current_soc`. Reserve at 5% with battery at 62% gives Tesla no reason to touch the grid — battery charges from solar surplus only.

Correct action would have been `set_reserve(80%)` to trigger the grid draw. System prompt updated with a prominent CRITICAL note and a lookup table making the trigger explicit. Tool description for `set_powerwall_mode` also corrected. Failure mode documented in energy_rules.md with the 14:00 observation as the example.

**Agent model switched to `claude-sonnet-4-6` with prompt caching:**

- Model: `claude-opus-4-5` → `claude-sonnet-4-6`
- Prompt caching added: system prompt and tool definitions marked with `cache_control: ephemeral` — within-cycle turns 2+ served from cache at 10% of input token cost
- Cost formula corrected: Anthropic returns `input_tokens` as non-cached only; cache tokens are billed separately
- Pricing constants updated: $3/$15 per 1M tokens (input/output) for Sonnet; verify at console.anthropic.com
- Result: ~25¢/cycle → ~4¢/cycle, ~$12/day → ~$2/day (6x reduction)
- `sensor.agent_daily_cost` in HA now reflects Sonnet pricing

**Claude API cost logging added (`decisions.jsonl`):**

- `input_tokens`, `output_tokens`, `cache_read_tokens`, `cache_write_tokens`, `est_cost_usd` recorded per cycle
- `sensor.agent_daily_cost` pushed to HA each cycle with running daily total and token breakdown in attributes

**Open-Meteo weather forecast added to agent (`get_weather_forecast()` tool):**

Adds hourly cloud cover, solar radiation (W/m²), and rain probability from Open-Meteo alongside Solcast. Free, no API key needed, covers Glebe precisely (lat=-33.88, lon=151.19). Returns solar-relevant hours (6am–7pm) for today and tomorrow, plus a `tomorrow_solar_outlook` summary (good/poor/overcast) derived from average radiation during the 8am–3pm core window.

Two use cases:
1. **Overnight pre-charging** (peak months): agent now sees tomorrow's solar quality before deciding overnight charging level — if tomorrow is overcast, pre-charge tonight rather than relying on solar that won't arrive.
2. **Daytime cross-check**: distinguishes "temporary cloud" (Solcast unreliable but radiation > 250 W/m² — wait 30 min) from "all-day overcast" (radiation also < 150 W/m² — act immediately).

First run showed agent correctly using it: cloud cover 100% but radiation improving (201→430 W/m²) → correctly diagnosed as temporary/passing cloud, not all-day overcast. Tomorrow outlook: poor (293 W/m² avg) — would trigger overnight pre-charging in June peak months.

New JSONL fields: `tomorrow_solar_outlook`, `tomorrow_avg_radiation`.
Rule 12 added to energy_rules.md.

---

**Structured JSON decision log added (`agent/decisions.jsonl`):**

`log_decision()` now writes a newline-delimited JSON record alongside the existing plain-text log on every cycle. Each record captures the full context the agent had at decision time:
- Battery: SoC, reserve before/after, mode before/after, grid target
- Grid: price, cheap window flag, 6-hour price forecast array
- Solar: current kW, forecast accuracy, remaining/this-hour/next-hour kWh
- Time context: is_peak_month, in_demand_window, in_solar_sponge
- EV: plugged, SoC, zappi mode before/after
- Decision: actions list (null fields for holds), summary text

`_cycle_context` dict populated by `get_current_state()` and `get_price_forecast()` as they run; read by `log_decision()` to build the record without re-querying HA. Reset at start of each `run_agent()` call.

First record confirmed valid at 09:12 AEST — hold decision, battery 33%, waiting for 17¢ Solar Sponge window vs 23¢ current price.

This is the foundation for Stage 2 (outcome annotation from InfluxDB) and Stage 3 (analyst agent).

---

## 2026-05-27

**Crontab fixes:**
- Fixed broken crontab path (old: `/Users/simonmonk/homeassistant/agent/energy_agent.py`, after monorepo move)
- Fixed unquoted path with spaces causing cron to fail silently — agent was missing cycles from ~9am until fixed (~11:30am)
- Crontab now correctly: `ANTHROPIC_API_KEY="..." /usr/bin/python3 "/Users/simonmonk/Simon Projects/Home Energy Console/agent/energy_agent.py"`

**Agent system prompt improvements (cloudy/flat-price day observations):**

Three gaps identified and patched from watching the agent on a cloudy day (solar forecast unreliable, ~20¢ all day, 62¢ spike at 7pm):

1. **Forecast accuracy → discard grid_target_pct**: When `forecast_accuracy` is `poor` or `unreliable`, the `battery_grid_charge_target` sensor is Solcast-derived and optimistically low. Agent now ignores it and substitutes a time-based target (85% before noon, 70% midday, 50% after 2pm).

2. **Flat-then-spike rule**: If min(forecast prices before spike) ≥ current price − 3¢, treat current price as the charge window — no cheaper window is coming, don't hold.

3. **Deadline-aware charging with adaptive escalation**: Agent now calculates `kWh_needed / charge_rate = hours_to_fill` and compares against `hours_to_spike` every cycle. Starts `self_consumption` when deadline demands it, escalates to `autonomous` if falling behind. Formula: must start self_consumption if `hours_to_spike ≤ hours_to_fill_slow + 1.5h`; escalate to autonomous if `hours_to_spike ≤ hours_to_fill_slow + 0.5h`.

**Observed agent decision at 10:44:** Correctly identified 40¢ spread (23¢ now vs 62¢ at 7pm), poor solar, set reserve to 80%, started self_consumption charging, noted it would reassess if falling behind. First correct application of new rules.

**`/morning` command updated** to include standing session instructions: update `energy_rules.md` and `energy_log.md` as changes happen, not just at session end.

**`energy_rules.md` updated** to reflect all three new agent rules above.

---

## 2026-05-26

**Agent first full overnight run**:
- Cron running every 30 min via `/usr/bin/python3 agent/energy_agent.py`
- Price forecast working: fixed entity to `sensor.1a_wigram_road_glebe_general_forecast` with `nem_date` key
- Agent correctly identified 13¢ window at 1:30am and deferred charging from 16¢ evening rate
- Emergency override fired at ~10pm when battery hit 7% — battery couldn't survive to 1:30am window, charged at 16¢
- Overnight logic refined: only charge immediately if battery can't reach cheap window; otherwise wait
- Autonomous mode re-enabled in agent with explicit conditions: short window (<2h), significant charge needed, always reserve=100%, HA 30s safety net as backstop
- Peak month 2:55pm target added to agent system prompt: battery must be ≥85% by 2:55pm in peak months; agent works backwards from this target each morning

**Rainy day observation (May 26)**:
- Battery only forecast to reach 21% SoC by 3pm — fine in May (off-peak) but would trigger demand charge in June
- Root cause: self_consumption mode only charges at 1.7kW; brief cheap window at 17-18¢ not enough time
- Agent now permitted to use autonomous mode (5kW) for short cheap windows — should charge significantly faster on rainy days
- June 1 is the first real test of peak month logic

**Solar forecast accuracy cross-check added**:
- New sensors added: `forecast_this_hour` (Wh) and `forecast_next_hour` (Wh) from Solcast BJReplay integration
- Accuracy check now uses `forecast_this_hour` (hourly aggregate, more stable than `power_now`) compared to actual inverter output
- `forecast_next_hour` exposed to agent as forward-looking context: if next hour is also low, don't wait for solar to improve
- Fixed unit bug: `power_now`, `this_hour`, `next_hour` are all in W or Wh — previously treated as kW/kWh. Now correctly divided by 1000.
- Agent system prompt updated to explain all three reference points and when to use each

**Autonomous mode — price spread logic added**:
- Autonomous mode (5kW) is now gated by price spread, not just window duration and SoC gap
- Spread < 5¢: don't charge at all, hold for better window
- Spread 5–8¢: self_consumption only, long windows only
- Spread 8–15¢: self_consumption for long windows; autonomous if window < 2h AND need > 15% SoC
- Spread > 15¢: autonomous justified — real arbitrage
- Peak month demand window overrides spread logic (demand charge ~$100/month outweighs all cost calculations)
- Confirmed correct: today (May, 20¢ now vs 16¢ later, 4¢ spread) agent correctly held — no charging

**Architecture formalised**:
- Three layers: Intent (system prompt) → Agent (strategic decisions, 30-min cycles) → Rules (safety constraints, millisecond triggers)
- 12 strategic HA automations disabled; 12 safety/monitoring automations remain active
- CONTEXT.md and energy_rules.md updated to reflect current architecture

---

## 2026-05-25

**CRITICAL INCIDENT — Battery exporting to grid in autonomous mode**:
- Battery in autonomous mode (charge target reached), SoC ~41%, reserve 100%, grid price 15¢ sell/8¢ buy
- Battery was discharging 4.38kW and exporting to grid — buying at 15¢ and selling at 8¢
- Root cause 1: `battery_autonomous_revert_target_reached` uses only `sensor.tessie_powerwall_charge` (Tessie cloud, ~2-min poll lag) with `for: "00:02:00"` — total latency up to 4 minutes before reverting
- Root cause 2: `battery_autonomous_export_safety_net` didn't fire because automations hadn't been reloaded after earlier changes
- User manually fixed: applied `rest_command.powerwall_set_mode → self_consumption`
- **Patch applied**: `battery_autonomous_revert_target_reached` now uses OR of Tessie + local gateway (`sensor.tesla_powerwall_2_charge`) — whichever responds first; `for:` reduced from 2 minutes → 30 seconds
- **Patch applied**: `battery_autonomous_export_safety_net` `for:` reduced from 1 minute → 30 seconds
- Local gateway sensor floors at reserve level (can't show below reserve%), but in autonomous mode battery is charging, so it reads above reserve — making it a valid fallback trigger
- Combined latency now: max ~30s after gateway detects target reached, vs up to 4 minutes before

**EV overnight gate extended to 9:30am**:
- EV was charging at 7kW from 6am at 18¢ — same cheap-window-is-always-True issue as overnight
- `amber_in_cheap_window` compares current to avg 4–8pm: True at 18¢ even when 13¢ was available at 10am
- Case 3b gate extended from `before: 06:00` to `before: 09:30` — EV won't fast charge before Solar Sponge window unless price < 10¢
- Gate ends at 9:30am when Solar Sponge logic takes over with proper cheap window pricing

**Battery morning charging improvements**:
- Observed: battery charging at 18¢ when 13¢ was available 2hrs later — same look-ahead gap as EV
- No demand charge applies before 3pm so no penalty for waiting
- Three changes made:
  1. `battery_morning_reserve_reset`: 8am → 6am — allows 3.5 extra hours of free discharge; battery arrives at cheap window at lower SoC and absorbs more cheap energy
  2. `battery_morning_charge_trigger`: off-peak months now require cheap window AND price < 15¢ (was: cheap window only)
  3. `battery_cheap_window_autonomous_charge`: before 10am requires price < 15¢; after 10am cheap window alone sufficient (deadline pressure)
- Peak months unchanged — always charge regardless of price (demand window risk overrides economics)
- Threshold of 15¢ chosen: above cheapest Solar Sponge slots (~8-13¢), below typical morning rates (~18-20¢)

**EV plug_status values confirmed (2026-05-24)**:
- `"EV Connected"` confirmed when plugged in; `"EV Disconnected"` when not

---

## 2026-05-24 (evening)

**Removed ev_protect_battery_while_charging and ev_release_battery_after_charging**:
- Backup mode approach had two unacceptable side effects:
  1. Home load went to grid (battery couldn't discharge for home while EV charged)
  2. Powerwall in backup mode charged FROM grid to reach reserve target (pulled 1.6kW at 20¢ unintended)
- Root cause: Powerwall cannot distinguish EV load from home load — both are "home load" on the same circuit
- No Tessie API call can say "discharge for home but not EV"
- Reverted to self_consumption with ev_charge_mode_manager controlling Zappi mode only
- EV-vs-battery policy deferred: ev_charge_mode_manager handles Eco during demand window (June+) which is the critical protection

**EV plug_status values confirmed (2026-05-24)**:
- `"EV Disconnected"` — confirmed earlier today
- `"EV Connected"` — confirmed this evening when EV plugged in
- Both `ev_plugged_in_notify` and `ev_charge_mode_manager` triggers now verified correct

**Eco+ mode confirmed working (2026-05-24 evening)**:
- EV plugged in at ~6pm, SoC 33%, grid 16¢, battery 58%
- ev_charge_mode_manager correctly fell to default (Eco+) — SoC above 30%, cheap window closed
- Zappi idle in Eco+ as expected — no solar export at 6pm, so no charging
- Battery discharging normally for home, unaffected by EV being plugged in
- To verify tomorrow: Eco+ activates when solar export appears during the day

**EV charging stuck in Fast mode after cheap window closed (observed ~6pm)**:
- Energy flow showed EV drawing power and grid importing 5.2kW after cheap window closed
- ev_charge_mode_manager should have switched Zappi to Eco when amber_in_cheap_window → False
- Root cause likely: automations not reloaded since earlier changes, or API call timing
- Fixed by: reload automations, manually restore self_consumption + reserve 5%

---

## 2026-05-24

**Correction to 2026-05-23 autonomous mode conclusion**:
The May 23 log incorrectly concluded that autonomous mode was "banned permanently." The accurate position is:
- `autonomous` mode with `reserve=100%` IS used — it is the mechanism for fast (~5 kW) grid charging during cheap windows (`battery_cheap_window_autonomous_charge`)
- `reserve=100%` is the critical export guard: prevents the Powerwall discharging or exporting while in autonomous mode
- What was banned was autonomous mode *without* `reserve=100%` — confirmed on May 23 to cause simultaneous import at 11¢ and export at 4¢
- `battery_solar_sponge_mode_check` was updated to use `self_consumption` (not autonomous) for its 30-min ticks; fast charging is handled by `battery_cheap_window_autonomous_charge` which fires reactively when the cheap window opens
- Confirmed working 2026-05-24: battery observed charging at 5 kW with `Mode: autonomous` displayed on dashboard card

**Bug fix: solar_sponge_mode_check default branch (2026-05-24)**:
- Observed: battery at 89% SoC, grid charge target 80%, reserve set to 100%, still buying from grid at 15¢
- Root cause: `battery_solar_sponge_mode_check` default branch (fires when solar is sufficient) was setting `reserve: 100` — every 30-min tick was resetting reserve to 100% even when SoC was already above the grid charge target
- Fix: default branch reserve changed from 100% to 5% — when solar covers the deficit, release the reserve and stop grid charging

**EV charging automations built (2026-05-24)**:
- `ev_charge_mode_manager`: sets Zappi mode every 10 min based on EV SoC, price, demand window, Powerwall state
- EV target SoC: 60% (mirrors battery's 95% but without a fixed deadline)
- Below 30% SoC + price < 20¢: Fast, charge both EV and Powerwall simultaneously (critical)
- Below 60% SoC + cheap window + battery near target: Fast (battery satisfied, EV takes grid)
- Below 60% SoC + cheap window + battery still charging: Eco (battery first, EV takes solar surplus)
- Ultra-cheap (< 5¢) or negative: Fast regardless of SoC
- Demand window: Eco always (no grid, Rule 2 absolute)
- Default: Eco (always absorb solar surplus)
- `ev_plugged_in_notify`: alerts on EV connection with SoC/price snapshot
- plug_status string values ("EV Connected" / "EV Disconnected") need verification when car is home tomorrow
- Discarded fixed price-tier approach (< 40¢ / < 20¢ / < 12¢ / < 8¢) in favour of `amber_in_cheap_window` as primary price gate — same approach as battery system
- Energy rules doc updated to reflect new EV charging logic

**Session: housekeeping, bug fix, system review**

- CONTEXT.md committed to GitHub repo (`OriginalNomad/home-energy-automation`) for mobile access
- CONTEXT.md updated to reflect current state: 22 automations live, dynamic charge target, Tessie SoC sensor, self_consumption-only policy
- Fixed bug: `sensor.battery_power_w` had erroneous `* -1` multiplier causing charging to display as discharging in dashboard cards (showed "Discharging at 5kW" during grid charging). Removed inversion — now matches standard convention (negative = charging, positive = discharging)
- InfluxDB dashboard: confirmed how to set per-cell time ranges independent of dashboard selector (hardcode `range(start: -24h)` in Flux query instead of `v.timeRangeStart`)
- Discussed power outage resilience: Mac Studio needs "Start up after power failure" enabled in Energy settings + Docker auto-start on login. Raspberry Pi + UPS is the better long-term unattended setup
- Automations confirmed working and logically consistent with observed solar/battery/grid pricing behaviour

## 2026-05-15
- Manually triggered battery charge twice via Amber app override
- SmartShift Battery Booster is ON but not automatically charging from grid
- Powerwall was in **Self-Powered mode** — switched to Time-Based Control mode in Tesla Energy app
- SmartShift manual override successfully charged battery, proving Amber DOES have Powerwall control
- Root cause: SmartShift Battery Booster automatic logic is not triggering grid charging despite having capability to do so
- Battery confirmed at 4% overnight despite SmartShift minimum reserve set to 40%
- 5 days of data (9-15 May) shows battery never exceeds ~50%, depletes by 9pm nightly
- Amber CEO confirmed EA116 demand window is 3-9pm daily in peak months
- Peak months: Nov, Dec, Jan, Feb, Mar, Jun, Jul, Aug
- Off-peak months (no demand window): Apr, May, Sep, Oct
- May confirmed as off-peak — demandWindow = false in Amber API at 3:05pm

## 2026-05-16
- **Amber app terminology discrepancy**: Amber shows battery as "consuming" when HA and Tesla app both show battery as "charging". This is a sign convention difference — Amber uses "consuming" to mean the battery is drawing power (i.e. charging), and "generating" to mean the battery is discharging to the home. Technically correct but counterintuitive. To be raised with Amber as a UX feedback item.

## 2026-05-16 (continued)
- Completed full energy automation rule-set (energy_rules.md, 10 rules)
- EA116 tariff documented in detail (ea116_tariff.md) — 30-min demand window, Solar Sponge 10am-3pm, export penalty
- Added Amber price forecast chart to dashboard (ApexCharts, data_generator approach)
- Added Amber Cheapest Charge Window template sensor to configuration.yaml
- Power Flow Card Plus updated: fixed battery SoC (was showing iPhone battery!), fixed grid entity, added EV node with charge mode display
- Tessie account created for Powerwall control — Tessie HA integration failing to load ("Invalid handler specified"), to be resolved tomorrow
- Confirmed Powerwall local API write access blocked in firmware 26.10.3 (Home_Owner role is read-only for POST requests)
- Powerwall currently in self_consumption mode, backup_reserve at 5%

## 2026-05-18

### Tessie Integration — Protobuf Conflict (resolved via workaround)
- **Root cause confirmed**: `pypolestar` (Polestar 4 custom integration) and `tesla_fleet_api` both define a protobuf file named `common.proto`. When both are loaded in the same Python process, the second registration fails.
- **Workaround**: Skip the HA Tessie integration entirely. Use Tessie's REST API directly from HA via `rest_command`.
- **Energy site ID**: `2252120180790091`
- **Tessie token**: stored in `configuration.yaml`
- **API endpoints confirmed working**:
  - `POST /api/1/energy_sites/{id}/backup` → `{"backup_reserve_percent": N}`
  - `POST /api/1/energy_sites/{id}/operation` → `{"default_real_mode": "self_consumption"}`
  - `GET /api/1/energy_sites/{id}/site_info` → returns current reserve, mode, battery info
  - `GET /api/1/energy_sites/{id}/live_status` → real-time power flows

### Battery Automation — v1 live
- **Control mechanism**: `backup_reserve_percent` via Tessie API
  - 20% = floor only, Powerwall operates normally
  - 100% = forces Powerwall to charge from solar + grid to reach target
- **9 automations deployed** in `config/automations.yaml`:
  1. `battery_startup_set_reserve_floor` — sets 20% on HA restart (Rule 6)
  2. `battery_morning_charge_trigger` — at 9:30am, if SoC < 95%, set reserve to 100% (Rule 1)
  3. `battery_charge_complete_reset` — when SoC reaches 95%, reset reserve to 20% (Rule 1)
  4. `battery_pre_demand_window_reset` — at 2:55pm, always reset to 20% (Rule 2)
  5. `battery_overnight_safety_topup` — at 10pm, if SoC < 41% and price < 25¢, top to 41% (Rule 7 Step 1)
  6. `battery_morning_reserve_reset` — at 8am, clear any overnight top-up setting (Rule 7)
  7. `battery_negative_price_charge` — when price < $0, charge to 100% (Rule 8)
  8. `battery_negative_price_reset` — when price returns positive, reset to 20% (Rule 8)
  9. `battery_winter_overnight_precharge` — Jun-Aug, 1am, if SoC < 75% and price < 15¢, charge to 80% (Rule 7 Step 2)
- **REST sensor** added: `sensor.tessie_powerwall_info` polls site_info every 2 min
- **Template sensor** added: `sensor.powerwall_backup_reserve` reads from tessie_powerwall_info
- **Powerwall current state**: backup_reserve=20%, mode=self_consumption ✓

### Rule 1 price ceiling fix (same day)
- Grey day, little solar, price at 41¢ — morning charge trigger fired correctly at 9:30am but was paying too much for grid power
- Fixed: off-peak months (Apr, May, Sep, Oct) now only trigger forced charging if price < 20¢/kWh
- Peak months (Jun-Aug, Nov-Mar): no price ceiling — demand window risk overrides economics
- Reset reserve back to 20% manually; battery charging passively from solar + grid at natural rate
- Projected SoC at 3pm: ~49% (SmartShift left battery at 5% overnight, not fixable today)
- **SmartShift OFF at 11:30am 18 May 2026** — HA automation in sole control from this point ✅
- **Tessie subscription cost**: ~A$10/month — factor into savings calculations when reviewing ROI

### Monitoring period begins 2026-05-18
- 9 automations live, SmartShift off, Tessie REST API confirmed working
- Watching for:
  - Overnight top-up triggering correctly when SoC < 41% at 10pm
  - Morning charge trigger respecting 20¢ price ceiling in off-peak months
  - 2:55pm reset firing reliably before demand window (critical when June starts)
  - Negative price events (will charge to 100% automatically)
  - First peak month (June 1) — demand window logic becomes non-negotiable

### Next Steps (post monitoring review)
- Install Solcast integration via HACS for solar forecasting (Rule 1 refinement)
- Add Solcast-aware logic to morning charge trigger (cloudy day detection — Rule 9)
- Build EV charging automation (Rules 4 & 5)
- Investigate Daikin AC integration

## 2026-05-23

### Automation gaps found and fixed

**Issue 1**: Battery at 0–10% SoC at 8:35am with grid at 9¢ — not charging. Root cause: no automation runs before 9:30am in off-peak months. The 8am morning reset fires but only clears the overnight reserve, it does not trigger charging. Self-consumption mode + 5% reserve floor = Tesla firmware does nothing.

**Issue 2**: Battery only reached 74% yesterday despite cheap solar sponge prices. Root cause: (a) no trigger fires when `amber_in_cheap_window` flips to True — charging only kicks in at the next 30-min tick, missing up to 29 min of cheap window; (b) if Solcast forecast says solar will cover the deficit, the system stays in self_consumption even if the inverter is under-delivering.

**Fixes applied to `config/automations.yaml`**:

1. **`battery_solar_sponge_mode_check`** — added state-change trigger on `amber_in_cheap_window → True`, so charging starts immediately when the cheap window opens (mirrors the existing `battery_cheap_window_ended` which stops immediately when it closes).

2. **`battery_solar_sponge_mode_check`** — autonomous mode condition now also fires when Solcast `power_now > 500W` but inverter `solar_power_w < 200W` (inverter underperformance detected). Bypasses the "solar will cover it" assumption when the inverter clearly isn't delivering.

3. **`solar_inverter_underperformance_alert`** (new) — fires every 30 min and on solar dropping below 200W, between 9am–5pm. Alerts when Solcast expects >500W but inverter shows <200W. Uses `notification_id` so alerts replace rather than stack.

4. **`battery_low_soc_emergency_charge`** (new) — fills the pre-9:30am and post-2pm gap. Fires when SoC < 20% and price ≤ 10¢ (or cheap window open), 7am–10pm, outside demand window. Target is Solcast-aware: if solar will cover the deficit, charges to 20% safety floor only (self_consumption); if solar won't cover it, switches to autonomous mode and charges to 80%.

**Manual actions taken today**:
- Manually set `backup_reserve_percent: 80` via Developer Tools → Actions
- Manually set mode to `autonomous` via Developer Tools → Actions
- Battery confirmed charging at ~5kW after mode switch

**Autonomous mode — confirmed unsafe (2026-05-23)**:
- Switched to `time_based_control` (autonomous) for faster 5kW charging
- Immediately started exporting to grid at 4¢ feed-in while buying at 11¢ import — guaranteed loss
- Confirmed on two separate occasions: autonomous mode runs Tesla's own TOU optimisation regardless of `backup_reserve_percent` setting
- **Decision: autonomous mode banned from all automations permanently**
- All charging uses `self_consumption` only — slower grid draw but no unwanted exports
- Tessie API note: `default_real_mode` values are `self_consumption`, `time_based_control`, `backup`

**Dynamic grid charge target (2026-05-23)**:
- Added `sensor.battery_grid_charge_target` template sensor
- Formula: `clamp(95 − (net_solar_kWh / 13.5 × 100), 5, 95)`
- Morning trigger and solar sponge check now set reserve to this dynamic value instead of hardcoded 100%
- Target recalculates live; reserve updated every 30 min as Solcast revises

**True SoC sensor added (2026-05-23)**:
- Local Powerwall gateway (`sensor.tesla_powerwall_2_charge`) floors SoC at backup_reserve_percent — showed 20% when battery was actually at 16%
- Added Tessie `live_status` REST poll → `sensor.tessie_powerwall_charge` for true cloud SoC
- Emergency charge automations now use `sensor.tessie_powerwall_charge` for conditions
- Battery forecast card updated to use `sensor.tessie_powerwall_charge` with gateway as fallback

**30-min averaged home load (2026-05-23)**:
- Stove turning on spiked instantaneous `load_power` to 2.25kW, projecting 10.4 kWh home load to 3pm and wiping out the solar forecast — shortfall jumped to 73%, grid charge target hit 95%
- Added `sensor.home_load_30min_average` (HA statistics platform, mean over 30 min)
- `battery_grid_charge_target` template and forecast card now use 30-min average with instantaneous fallback
- Transient appliances (stove, kettle, dishwasher) no longer distort the forecast or trigger unnecessary grid charging

**Battery forecast card improvements (2026-05-23)**:
- Added **Grid charge target** and **Reserve set** lines — shows computed target alongside what's actually set on the Powerwall, immediately visible if they're out of sync
- Home load line now labelled `avg` to indicate it's the 30-min smoothed figure
- Card confirmed updating in real-time as SoC rises during grid charging

**Solcast config confirmed (2026-05-23)**:
- DC capacity: 6.12 kWp (SolarEdge reported peak)
- AC capacity: ~5 kW (inverter rated output — verify model number)
- Tilt: 0° (flat roof), Azimuth: 0° (irrelevant for flat), Loss factor: 0.9

**Final automation state as of 2026-05-23**:
- ~~All charging: `self_consumption` mode only — autonomous (`time_based_control`) banned permanently~~ *(correction below — 2026-05-24)*
- Emergency low SoC: fires on `sensor.tessie_powerwall_charge < 20%`, sets reserve to `battery_grid_charge_target`
- Morning trigger (9:30am) and solar sponge check (9:45am–2pm, +cheap window opens): set reserve to `battery_grid_charge_target`
- Grid charge target drives all reserve decisions — shortfall = 0 is the goal
- Charging confirmed working at ~1.7kW in self_consumption; sufficient if started early

## 2026-05-18 (continued)

### Solcast credentials
- **API Key**: (redacted 2026-07-26 — stored in the HA Solcast integration config, not in this repo)
- **Resource ID**: `fd2e-343e-680f-b27e`
- **Rooftop site URL**: `https://api.solcast.com.au/rooftop_sites/fd2e-343e-680f-b27e/forecasts?format=json`
- Panels: flat (tilt ~0°), azimuth irrelevant
- Solcast integration installed via HACS: "HA Solcast PV Solar Forecast Integration" by BJReplay
- Key sensors confirmed working: `forecast_today`, `forecast_tomorrow`, `forecast_remaining_today`, `peak_forecast_today`, `peak_time_today`, `power_now`, `power_in_30_minutes`
- Units: forecast sensors in kWh, power sensors in W, peak_time in UTC (converted to local with `as_local`)
- HA markdown line break = blank line (not trailing spaces)
- Solar Forecast dashboard card added to Solar State view
- Rule 9 cloudy day automation added: fires 7am, charges to 80% if forecast_today < 10 kWh and price in cheap window
- Today (18 May): 7.2 kWh — correctly identified as cloudy day
- Tomorrow (19 May): 9.9 kWh forecast — also cloudy, overnight top-up likely needed

## 2026-06-23 (session 14 — morning rule fixes + Phase 2.5-A/B + Phase 7)

**Session start context**: Mac desktop session, 13 days since last session (last session 2026-06-10).

**Morning rule fixes (commits 773e3ce, a7d01bb, 5f64f0a, 33a5f89):**

- `peak_solar_cover_survival`: charges now when battery can't survive overnight to Solar Sponge AND sponge is either >3h away OR price gap <5¢. Addresses Jun 23 case where battery drained to 8% at 7am and emergency-charged at 42¢.
- `peak_survival_wait_for_sponge`: holds when battery can barely survive AND sponge ≤3h away AND sponge is ≥5¢ cheaper. Addresses 7:30am notification charging at 20¢ when 11¢ sponge was 2.5h away.
- `battery_low_soc_emergency_charge` automation: added 20¢ absolute price ceiling + hardcoded 85% reserve target in peak months before 3pm (bypasses `sensor.battery_grid_charge_target` which was returning 42% — suspected template cache issue).
- Demand window warning automations: added `for: "0:01:00"` to both triggers to prevent sensor glitch false positives (Jun 14 incident: "Battery at 0% during demand window. Grid importing 0W" — contradictory, clearly a sensor momentary drop).

**Phase 2.5-A — charge rate model (commit 403b48f):**

Built `agent/model_params.json` from 17 days of `energy_log.db` observations (179 self_consumption charging pairs across SoC buckets 0–90). Key findings:
- Peak rate 1.66 kW at 60% SoC (near rated self_consumption ~1.7 kW)
- Significant taper above 80%: 0.876 kW at 80%, 0.625 kW at 90%
- Below-rated at 40% (1.30 kW) — possibly firmware throttling at low SoC
- No autonomous data yet (Powerwall hasn't fast-charged during the 17-day window)

`_avg_charge_rate_kw(soc_from, soc_to, mode)` computes weighted-average rate by summing fill time across 10%-point SoC buckets. `fill_slow_85`, `fill_fast_85`, `fill_slow`, `fill_fast` now use model rates. Falls back to SLOW_KW=1.7/FAST_KW=5.0 for missing or low-sample (n<5) buckets.

Impact: fill time estimates are now accurate above 80% SoC. Previously underestimated time to charge from 75% to 85% (3.24 kW assumed → actual tapers to 0.876 kW). This is where the `fill_slow_85 >= hours_to_deadline` deadine check was most wrong.

**LP solar_unreliable fix (commit 403b48f):**

`optimizer.py`: zeros solar series when `state['solar_unreliable']=True`. Previously the LP always saw the raw Solcast forecast — on cloudy mornings it planned `mpc_solar_only` (hold, rely on solar) while the deterministic layer correctly charged from grid. This was the source of ALL 19 LP divergences in the previous 2-day analysis window.

With fix: LP now fires `mpc_hold` instead of `mpc_solar_only` on cloudy mornings (it still defers to cheap-grid slots rather than charging at the exact current slot, which is a different philosophical approach from the deterministic layer). The divergence label changes from a wrong positive claim ("solar will handle it") to an honest deferral ("no solar, charging later").

`run_agent()`: injects `solar_unreliable` flag from `_cycle_context['decision_context']` into `_opt_state` before calling `optimize_battery`.

**Phase 7 — selective narrative (commit 403b48f):**

`_is_interesting_cycle()`: skips LLM when:
- No action was taken (no set_reserve / set_mode calls)
- Rule is in `_ROUTINE_HOLD_RULES` (overnight_hold_wait_for_sponge, peak_target_met, peak_on_track, peak_solar_will_cover, demand_window_active, target_met, nonpeak_on_track)
- Rule hasn't changed since last cycle
- Demand guard didn't fire

LLM runs on: any action taken, unusual rule, rule change, demand_guard_fired, or dry_run.

`_build_auto_summary()`: generates one-line `[auto] rule | SoC% | price¢ | solarKW | hold` entry directly. JSONL written by `log_decision()` call from Python — no Anthropic API call.

Estimated API cost reduction: ~60-70% of cycles are routine holds overnight (14 cycles) + during demand window (12 cycles). These all now skip LLM. Remaining ~20% of cycles (Solar Sponge charges, peak deadline decisions, rule changes) still get LLM narrative.

**Tests**: 56 passed (test_decision.py) + 12 passed (test_optimizer.py). No regressions.

**Pending**: HA automations from this session still need manual reload. Pi will pull commit on next cron cycle (max 30 min).

## 2026-06-23 (session 14 continued — EV notification fixes, Supabase RLS, architecture discussion)

**EV notification fixes (commits d558cad, 1bf90eb, dd5c59d):**

Three iterations to get the EV notification right:
1. First fix: `_build_auto_summary()` changed from returning a string to a `(battery_summary, ev_summary)` tuple; `battery SoC` label corrected to `battery {soc}%` to avoid ambiguity.
2. Second fix: EV notification suppression when EV not plugged in — but realised the EV notification should always fire showing the Polestar SoC regardless.
3. Final fix: `ev_soc_pct` now always read from `sensor.polestar_7853_battery_charge_level` (was conditional on `ev_plugged`); EV notification always shows `[auto] EV 31% (not plugged in) | mode n/a | hold`.

**Architecture discussion:**
Discussed the refinement path for the next 6 months of winter operation:
- Phase 2.5-B solar corrector is the highest-value near-term item (OLS regression, Solcast vs SolarEdge actuals)
- LP to control path is the medium-term goal once solar corrector calibrated
- Analyst agent (weekly review of decisions.jsonl + daily_energy.jsonl) is the long-term self-improvement loop
- Winter will stress-test: overnight survival thresholds, sponge price threshold (10¢), peak_survival_wait_for_sponge 3h/5¢ thresholds, fill time accuracy above 80% SoC

**Tessie discussion:**
Tessie (~A$10/month) is a proxy for Tesla Fleet API. Replacing it requires: register at developer.tesla.com, one-time OAuth browser flow for refresh_token, ~20 lines of token-refresh logic in agent. Worth doing only if savings analysis from June data doesn't justify the cost. Decision deferred to after June data reviewed.

**todo.md rewrite:**
Full restructure — pruned ~40 stale completed items, reorganised into Immediate / Architecture roadmap / Tune from winter data / Infrastructure / Product sections. 18 active items, clearly prioritised.

**Supabase RLS fix (Sol project):**
Received security advisory email: `public.profiles` and `public.conversations` tables had RLS disabled, exposing them to unauthenticated access via PostgREST. Fixed:
- `public.profiles`: `ALTER TABLE ENABLE ROW LEVEL SECURITY` + SELECT/INSERT/UPDATE policies on `auth.uid() = id`
- `public.conversations`: same + DELETE policy, using `profile_id` column (not `user_id` — confirmed via `information_schema.columns` query first)
Both tables now locked down. Security Advisor warning should clear.

**energy_rules.md updates (this close-out):**
- Added Rule 24 (`peak_solar_cover_survival`) and Rule 25 (`peak_survival_wait_for_sponge`) — were missing entirely
- Updated fill time formula in Rule 13 to reference model-based rates (not flat 1.7 kW)
- Updated Phase 7 note in implementation section
- Added charge rate model note explaining `model_params.json` data

## 2026-06-24 (session 15 — Amber price update, 3 bug fixes)

**Amber price update (July 1):**
Reviewed Amber annual pricing update email. Key changes from July 1:
- Network component: +0.42¢/kWh (EA116 TOU pass-through — peak and off-peak are identical rates, so no behavioural TOU effect)
- Environmental: −0.23¢/kWh (carbon neutral offset removed)
- Market charges: +0.14¢/kWh
- **Net kWh change: +~0.22¢/kWh** — baked into Amber's real-time price, no agent changes needed
- Daily supply: 61.04¢ → 73.71¢ (+$3.80/month fixed)
- Metering: 44.47¢ → 47.25¢ (+$0.84/month fixed)
- **Demand charge: 42.34 → 43.43¢/kW/day (+2.6%)** — demand avoidance strategy unchanged
- Amber estimate: +$5.31/month for average 3,900 kWh/year residential customer
- "Time-of-use" reference in email is the Ausgrid network layer (not the wholesale spot). EA116 peak and off-peak network rates are identical, so no TOU behaviour from user's perspective.

**Bug observed — 23:00 autonomous charge at 19¢ with SoC=25%:**
Battery drained to 25% at 23:00 and agent fired `nonpeak_deadline_autonomous`, setting reserve=50% in autonomous mode (~5 kW) at 19¢. Should have waited for Solar Sponge (~11¢ at 10am). Root cause: two bugs intersecting.

**Three bugs fixed (commit 307e8c9):**

1. **`hours_to_2_55` deadline rollover (lines 1428-1432):** `max(DEMAND_DEADLINE − now_h, 0)` goes to 0 after 2:55pm. At 23:00 this was 0.0h, making the deadline escalation logic think we were *at* the deadline → autonomous urgency fired. Fix: if `now_h > DEMAND_DEADLINE`, add 24h (e.g. 23:00 → 15.9h until tomorrow 2:55pm).

2. **`overnight_hold` SoC boundary (line 1389):** condition was `soc > 25`, so at exactly 25% the hold didn't fire and fell through to the bugged deadline path. Fix: `soc >= 25`. At 25% SoC, 11h overnight drain at 0.5 kW still drains ~41% → hits the floor anyway, but Rule 7 handles the survival top-up correctly via self_consumption.

3. **`peak_deadline_autonomous` wrong-mode-on-urgency (line 1565-1572):** when `fill_slow_85 >= hours_to_2_55` (self_consumption too slow to reach 85% by deadline), the code checked `price <= forward_min` and used self_consumption if prices were flat. Self_consumption physically can't make the deadline regardless of price. Fixed: removed price branch — always go autonomous when in deadline urgency. This also fixed two pre-existing test failures. One stale test expectation updated (Phase 2.5-A model raised avg charge rate 45%→85% fill time from 3.18h to 3.97h, pushing it past the 3.42h deadline at 11:30 — autonomous is now correct).

**Tests:** 103/103 passed (up from 56 — new tests added during session 14 for Rules 24/25 plus the pre-existing failures now fixed).

**energy_rules.md updated:**
- Rule 20: `>= 25` boundary documented with rationale; deadline rollover bug explained
- Rule 13: `peak_deadline_autonomous` always-autonomous-when-tight note added

## 2026-07-03 (session 17 — Jul 3 "demand breach" investigation + monitor re-banding)

**Investigation (from a web session — no Pi access; worked entirely from user-supplied
downloads: `site_power` history CSV + June bill PDF):**

The 2026-07-03 dashboard flagged a demand-window **breach: 0.208 kW @ 18:00, min SoC 43%**.
Investigated whether this was a control failure. Conclusion: **it was not** — the agent,
reserve (5%), mode (self_consumption) and battery discharge all behaved correctly.

- Reproduced the billed figure from the raw `site_power` CSV: clock-aligned 18:00 half-hour
  = **0.198 kW net** (matches dashboard 0.208); worst *sliding* 30-min all day = 0.243 kW.
- Shape of the 18:00 half-hour: one ~6-min sustained ~1.3 kW grid draw (17:59–18:05) + a
  single ~30-s 2.0 kW blip at 18:15. Only 15% of the half-hour imported >0.5 kW.
- **Key user question — "won't the 2 kW spike cost ~$30?"** No. The June bill states demand
  is billed on the **highest 30-*minute average*** import in the month. June's actual demand
  charge: **Network – Peak Demand 2.69 kW × $11.5479/kW = $31.11** (that 2.69 kW was the Jun 2
  stranded-reserve breach — a *sustained* half-hour). A 30-s 2 kW blip adds only 0.034 kW to a
  30-min average → Jul 3's worst is ~$2.5–2.8/mo, not $30.
- **Conclusion on "can NDC ever be $0?"** No, and it shouldn't be chased. Demand = the month's
  single worst 30-min avg over ~360 window-intervals; the Powerwall's sub-second regulation lag
  means any dinner half-hour nets slightly positive. Jul 3 was already ≤0 in 11 of 12 intervals.
  Practical floor ≈ the spikiest dinner's regulation noise (~$1–3/mo). The money is in never
  repeating a Jun-2-class *sustained* breach (~$28 above floor), which the reserve guards now
  prevent.

**Change made — demand-window monitor re-banded by $ materiality (not near-perfection):**
- `agent/log_daily_energy.py`: replaced single `PASS_KW_THRESHOLD = 0.10` with three-way bands
  `classify_demand()` + `demand_cost_estimate()`. Rate from the June bill: `$11.5479/kW`.
  Bands: **pass <0.5 kW** (~<$6/mo, regulation floor) · **marginal 0.5–1.5** · **breach ≥1.5 kW**
  (~≥$17/mo, sustained/preventable). Record now carries `status` + `cost_est_dollars`; `passed`
  kept for back-compat.
- `agent/demand_window_summary.py`: imports the same bands (single source of truth), **re-scores
  all historical days from `peak_kw`** so old records adopt the new bands, and exposes
  `days_passed`/`days_marginal`/`days_failed` (breaches only) + `this_month_cost_est_dollars`.
- Dashboard markdown card updated to a 3-way icon (✅/🟡/⚠️) + est. $/mo column + month cost.
- Effect: Jul 3 (0.208 kW) now reads **✅ pass ~$2.40/mo** instead of ⚠️ breach; a 2.69 kW day
  still reads **⚠️ breach ~$31/mo**. 121 tests unchanged (109 decision + 12 optimizer, all pass).

**To deploy on Pi:** `git pull` → run `log_daily_energy.py` (rewrites JSONL with status/cost)
→ `demand_window_summary.py --post` (reposts sensor). Crons pick it up otherwise.

**Flagged (not actioned):** both cron scripts have a long-lived HA bearer token hardcoded as a
default (`demand_window_summary.py:42`, `log_daily_energy.py:55`) and committed to the repo —
worth rotating + moving to `.env`/`secrets.yaml`. Also still pending: `build_models.py` run on
Pi (Phase 2.5-B activation), unchanged from session 16.

---

## 2026-07-24 — Sonos fixed (non-energy); dual-network topology discovered

**Context:** first non-energy use of the HA console — adding Sonos (and exploring Meross
Smart Plugs) for lighting/audio. Not battery-related, kept fully isolated from the agent.

**Problem:** Sonos integration showed an empty "hub" with no speakers, or speakers stuck
`Unavailable`. Originally added on the retired Mac instance; re-adding on the Pi still failed.

**Root cause — the Pi is dual-homed on two separate networks:**
- `eth0` (wired) `192.168.0.67/24` — **default route**, the energy segment (Powerwall gateway etc.)
- `wlan0` (WiFi) `192.168.68.80/22` — the home LAN, where all 4 Sonos speakers + the Meross
  plugs live (`192.168.68.x`).
HA's Sonos SSDP discovery fired out the default interface (eth0), where there are no speakers,
so it found nothing; and it advertised the eth0 IP for UPnP event callbacks, which the speakers
on 68.x can't reach → `Unavailable`. Container networking was **not** the issue (already `host`).

**Fix (deployed):** added a `sonos:` block to `config/configuration.yaml` — `hosts:` seeds the
four current speaker IPs (`.58/.66/.67/.69`, bypassing multicast), `advertise_addr: 192.168.68.80`
points event callbacks at the wlan0 IP. Verified against HA 2026.6.1 schema (`interface_addr`
is deprecated, omitted). Deployed via `deploy_ha_config.sh`, HA **restarted** (needed — YAML
`sonos:` only loads at setup). Post-restart: zero subscription failures (was erroring every 30s);
all 4 media_players available (Hallway/Kitchen/Living Room paused, Mezzanine idle).

**Note — Hallway proved the DHCP hazard:** it was hardcoded at `.63`, got a new lease, moved,
went Unavailable. The `hosts:` list pins today's IPs, so **the four 68.x speaker IPs must be
reserved in the home router** or this recurs. Told user; not yet done.

**Also found (not actioned):**
- Custom HACS integration `sonos_cloud` installed (flagged "untested by HA") — likely the
  phantom "hub"; candidate for removal if not used for TTS.
- Security: the committed HA token (above) is now confirmed **401** against the Pi (stale,
  Mac-era) — harmless but should be scrubbed. The **Tessie bearer token in
  `config/configuration.yaml` is live** and committed/pushed — should be rotated in Tessie and
  moved to `.env`. Re-flagged, user aware.
- Meross plugs share the 68.x network → same discovery limitation; add-by-IP when revisited.

---

## 2026-07-25 — Morning: "5 kW fast charge again" explained; survival-floor oscillation recurred

**User question:** thought yesterday's "rolling charge threshold" would stop 5 kW fast charging;
it charged fast again this morning. **Verified against live `decisions.jsonl` on the Pi (20 cycles).**

**Answer — nothing added yesterday limits the charge rate.** Two distinct 5 kW events this morning:
1. **~07:00 — HA `battery_low_soc_emergency_charge`, not the agent.** Battery correctly rode to the
   5% floor overnight (held every cycle 02:30–07:00 on flat 11–15¢ prices). At 07:00 the automation's
   07:00–22:00 gate opened; SoC 5% < 10% trigger (Rule 30's value), price 14¢ < 20¢ ceiling → it set
   reserve 80 → ~75-pt gap = 5 kW → SoC 5→19%. Agent rule layer disagreed and cleared reserve to 5%
   at 07:30 (`"…clearing reserve 80%"`). **Rule 30 did NOT prevent the oscillation** — it lowered the
   trigger 20→10, but the battery went to 5, below 10. This is the "watch on the next genuine sub-10%
   morning" item, and it failed that test.
2. **08:30 & 09:30 — agent's own `peak_charge_now`**, reserve=85 deliberately (SoC 19→34%). Same
   physics: fixed reserve 85 against a low SoC = 40+ pt gap = 5 kW.

**Root cause of "why 5 kW not gentle":** the agent always writes a *fixed* reserve (85) when grid-
charging; against low SoC that is always a full-gap 5 kW slam. The **reserve-offset rate controller**
(`reserve = SoC + small offset`, discovered 07-24, commit ba2bf62) that would command a gentle rate is
**a proposal in `todo.md`, not built.** The "rolling/asymmetric charge-rate window" is only the offline
*rate-prediction model* (`min(10-day, 2-day median)`), used for fill-time planning — it commands nothing
and still reports 1.67 kW until ~07-27. So: expected behaviour, the fix is designed but unimplemented.

**Two priorities this surfaces:** (a) build the reserve-offset rate controller (⭐ todo) — the actual fix;
(b) reconcile the survival floor so the emergency automation and rule layer share one floor and stop
fighting at the bottom of an overnight ride.

**Demand window 07-24: PASSED** ✅ (peak 0.354 kW / ~$4.09, min SoC 42%, 100% by 3pm). Solar came in at
0.43× forecast (heavy winter over-forecast) — the rules' peak-day charge-as-insurance hedge looks right
in hindsight.

**Three-way (20 cycles, all full-field):** LLM↔det 20/20; LLM↔opt 18/20; opt↔det 18/20 → **90% consensus**.
Both divergences are 08:30/09:30 `peak_charge_now` (reserve 85) vs LP `mpc_hold` — **cause (c)**, the
robust-MPC hedge (LP holds for Solar Sponge; rules pre-charge as insurance), not a bug. Given the 0.43×
solar day, the rules' hedge was arguably safer — motivates a conservative solar quantile before LP cutover.

**Slider drift watch:** all seven helpers in band and stable overnight, zero violations. See todo table.

### Built: reserve-offset charge-rate controller (Rule 31, todo #1) — v1

**Why.** This morning's 5 kW fast charge (08:30/09:30) is firmware 26.18.3's doing: a fixed
reserve=85 against a low SoC = 40+ pt gap = full 5 kW even in self_consumption. The rate dial was
recovered on 07-24 (gap 5→1.67 kW, 10→3.96, 20+→5). The whole verdict tree already *budgets*
self_consumption at 1.67 kW (`fill_slow` reads model_params, currently 1.67) — firmware broke the
actuation, not the plan. This restores the intent.

**Design (confirmed with user, plan approved):** mode-as-selector — every self_consumption charge
becomes a gentle offset-chase, every autonomous charge stays full 5 kW (unchanged). Build-now +
log-to-calibrate-later; the `min(…,target)` clamp is structurally safe at any SoC, so we did not
first re-characterise the taper at more SoC levels.

**Change — all in `agent/energy_agent.py`:**
- `GENTLE_CHARGE_CONTROL = True` kill-switch + `SELF_CONS_CHARGE_OFFSET_PTS = 6` (→ ~2.1 kW
  instantaneous, ~1.6 kW cycle-average once the 6-pt gap fills in ~23 of 30 min and idles).
- Pure `_gentle_charge_reserve(soc, target, offset)` → `min(int(soc)+offset, target)`; `soc None`
  → returns target (old behaviour, safe).
- Wired into `_execute_deterministic_verdict()`: on a `self_consumption` charge, command the gentle
  reserve; `autonomous` and kill-switch-off paths unchanged. Verdict tree **untouched**.
- `decisions.jsonl` gains `charge_target_pct` / `reserve_cmd_pct` / `charge_offset_pts` /
  `charge_rate_intent`, stashed via `_cycle_context["rate_control"]`.
- Tests: 7 new in `test_decision.py` (clamp-at-target, taper, None-fallback, custom offset, and
  `_execute_deterministic_verdict` end-to-end for gentle/autonomous/kill-switch). One pre-existing
  manual-override test updated (it asserted a flat reserve=85; a self_consumption charge at soc 47
  now correctly commands 53 = min(47+6,85)). **203 decision + 16 optimizer + 11 build_models, all green.**

**Explicitly NOT fixed by this:** the HA `battery_low_soc_emergency_charge` automation sets reserve
directly and still slams 5 kW when it fires (this morning's 07:00 event) — that's the separate
survival-floor reconciliation (#2). After #1, the *agent's* self_consumption charges are gentle; the
safety automation can still slam until #2.

**Watch after deploy:** confirm `model_params.json` self_consumption stays ~1.67. The
`min(10-day,2-day)` window holds it there through ~07-27; after that the restored gentle physics
keeps *measured* self_consumption power low, so the model should never flip to 5 kW. If build_models
ever reports it high while the controller is active, `fill_slow` would under-budget charging time
near the deadline (the one demand-charge-relevant failure mode) → add a fill-time clamp then.

**Not yet deployed** — code change only. Needs `git push` from the Mac; the Pi's 30-min agent cron
pulls it. This is agent code, not HA config, so no `deploy_ha_config.sh`. Verify live: next
self_consumption charge cycle should show `reserve_cmd_pct ≈ soc+6` rising each cycle (not a flat 85)
and `battery_power` ~1.5–2 kW in `energy_log.db` instead of ~5.

**LIVE CONFIRMATION (same day, after push + Pi pull):** user reports battery charging at **2.2 kW,
reserve set to 48%** (SoC ~42 + 6) — almost exactly the ~2.1 kW predicted for offset 6. Rule 31
validated in production on the first self_consumption charge cycle. ✅

### Built: Rule 30 revised — rule layer defends a 12% overnight floor (todo #2)

**Why.** This morning's other 5 kW event (07:00) was the `battery_low_soc_emergency_charge`
automation, not the agent: the battery rode to the 5% floor overnight (by design), and at 07:00 —
when the automation's time gate opens — SoC 5% was below its 10% trigger, so it fired (reserve=85,
5 kW slam) and the 07:30 HOLD cleared reserve to 5%. **The 07-24 fix (lower the trigger 20→10) only
narrowed the overlap; the oscillation recurred** because the rule layer's floor (5%) is still below
the trigger (10%). Lowering the trigger further just relocates the sawtooth — the fight is the rule
layer riding *through* the trigger while the HOLD branch clears reserve.

**Design (user's choice):** "Agent holds ~12% itself, gently" — raise the rule layer's floor above
the automation trigger rather than chasing the trigger down. Rule 31 makes the overnight top-up a
~1.6 kW trickle, so the arbitrage cost of not riding to 5% is trivial (~12¢/night).

**Change — `agent/energy_agent.py`, `compute_decision_context()`:** a post-processing override after
the verdict tree — if the verdict is HOLD, SoC ≤ `OVERNIGHT_SURVIVAL_FLOOR_PCT` (12), and not in the
demand window, override to `verdict("charge", 20, "self_consumption", "survival_floor_defend")`.
Only touches holds (never downgrades a deadline autonomous charge); never fires in the demand window
(battery must discharge 3–9pm, automation disabled then). Constants + `SURVIVAL_FLOOR_DEFENSE`
kill-switch. The battery now never reaches the floor → the automation never fires in normal
operation, reverting to a true "agent dead / stalled" backstop (2-pt margin ≈ 2 missed cycles).

**Composition, not replacement:** Rules 22/25 (wait-for-cheap-slot / wait-for-sponge) still ride the
battery *down* to 12%; the floor defense catches it there. Two pre-existing tests that asserted a
low-SoC ride-to-floor hold were lifted to SoC 13/20 (above the floor) to keep that coverage; the new
Rule 30 tests cover the sub-12% override. **HA config unchanged** — the automation stays at 10% as
the backstop, per the user's choice.

**Tests:** 5 new (`survival_floor_defend` overrides a low-SoC overnight hold; does *not* override a
deadline autonomous charge; inactive in the demand window; kill-switch reverts to ride-low; idle
above 12%). **216 decision + 16 optimizer + 11 build_models, all green.**

**Watch after deploy:** on the next genuinely low-SoC night, SoC should sit ~12–15% overnight (not
ride to 5%), and `battery_low_soc_emergency_charge` should not fire. The 07:00-type churn should be
gone. Not yet deployed — same `git push` as Rule 31.

### Built: Rule 32 — decide on the 30-min slot, not the 5-min spot (todo #3, the HIGH item)

**Why.** `sensor.1a_wigram_road_glebe_general_price` is `duration:5`. The agent samples it once per
30-min cycle and treated that single 5-minute settlement price as the interval price. Confirmed the
anchor: `price = grid.price_cents_kwh` at `compute_decision_context` line ~1573 is the *single*
value the whole function derives from — spread, forward_min, hours_to_cheap_end, deferral/sliding,
the cost-target model, and all three EV thresholds (`price <= ultra_cheap_c` / `<= standard_price_c`
/ `< min_charge_price_c`). So one bad sample skews everything. The 2026-07-23 12:00 case: sampled 9¢
→ `ev_ultra_cheap` → Fast, twelve seconds before it was 11¢ → Eco.

**Verified `forecast[0]` is the right source.** `get_price_forecast()` buckets the Amber `forecasts`
attribute into 30-min slots and averages the 5-min sub-intervals. The 2026-07-25 00:00 cycle logged
`price_c: 11.0` (spot) with `price_forecast[0]: 13.2` at time "00:00" — i.e. forecast[0] is the
*current* interval, averaged, and it genuinely differs from the spot. Exactly the stable anchor we want.

**Design (user's choice):** 30-min slot only, measure first — no hysteresis yet. The averaging alone
removes the reported flip; `price_used_c`/`price_spot_c` are now logged so we can see if any
boundary oscillation remains before adding a deadband.

**Change — `agent/energy_agent.py`, one anchor:**
- `price_spot = grid.price_cents_kwh` (raw 5-min, kept for logging); `price = price_forecast[0]
  ["cents_kwh"]` when `PRICE_USE_30MIN_SLOT` and the forecast is non-empty, else `price_spot`.
- Everything downstream inherits it — no other call sites changed.
- Return dict + `computed_context` log gain `price_used_c` and `price_spot_c`.
- Kill-switch `PRICE_USE_30MIN_SLOT`.

**Tests:** 3 new (reproduces the 9¢-spot/11¢-slot EV flip → now stays Eco; empty-forecast fallback
to spot; kill-switch reverts to spot). **One pre-existing test** (`test_peak_sunny_low_soc_home_
load_deducted`) *relied on* a spot/forecast mismatch (spot 16 vs `flat(13)`) — exactly the artifact
the fix removes — so its forecast was made internally consistent (current slot 16, cheaper 13 ahead)
while preserving its home-load-deduction point. **221 decision + 16 optimizer + 11 build_models, all green.**

**Scope, honestly:** the HA automations (`battery_low_soc_emergency_charge`, negative-price) still
read the 5-min sensor directly, but their thresholds are coarse (20¢, 0¢) where noise matters far
less. Not yet deployed — same `git push` as Rules 30/31.

### Session 20 close-out — all three deployed

The "Not yet deployed" notes above are superseded: all three fixes are committed and pushed to
`main` (the Pi's 30-min agent cron pulls them; agent code, not HA config, so no
`deploy_ha_config.sh`).

- `624aa69` Rule 31 — gentle charge controller. **Live-confirmed same day** (2.2 kW / reserve 48%).
- `b18279d` Rule 30 revised — 12% overnight floor defense. Effective on the next low-SoC night.
- `28e1e47` Rule 32 — 30-min-slot price anchor. Effective next cycle.

**Test totals at close:** 221 decision + 16 optimizer + 11 build_models, all green. All three carry
kill-switches (`GENTLE_CHARGE_CONTROL`, `SURVIVAL_FLOOR_DEFENSE`, `PRICE_USE_30MIN_SLOT`).

**Through-line:** this morning's "why is it charging at 5 kW?" had two causes — the agent's fixed
reserve=85 (Rule 31) and the emergency automation's slam-then-fight (Rule 30 rev) — both fixed; Rule
32 removes the noisy 5-minute price that was flipping the charge/hold decision underneath it all.

**Watch next session:** (1) SoC should sit ~12–15% overnight and `battery_low_soc_emergency_charge`
should not fire at 07:00 (Rule 30 confirmation); (2) `price_used_c` vs `price_spot_c` in
`decisions.jsonl` for any residual boundary flips (would justify Rule 32 hysteresis); (3)
`model_params.json` self_consumption should stay ~1.67 (Rule 31 keeps measured power low).
**No HA config or automation changes this session** — `config/` untouched beyond the already-deployed
session-19 Sonos block; automation count remains 27 (15 active / 12 disabled).

---

## 2026-07-26 (session 21) — Live incident: expired API key → crash loop → stuck 5 kW autonomous charge; two control fixes

**What the user saw.** Mid-morning on a peak day: battery pinned at reserve=100%, grid-charging at
5 kW "for no good reason", the agent's own commentary saying it was *holding*, and the manual
override apparently doing nothing to stop it.

**Root cause — the `ANTHROPIC_API_KEY` had gone invalid (401).** The agent crashes at the LLM
*narrative* call (`energy_agent.py` ~line 2674) every 30-min cycle. Critically, the deterministic
executor (`_execute_deterministic_verdict`, ~2576) and the demand-window guard (~2521) both run
*before* that line, so **control kept running while all post-crash logging died** — `decisions.jsonl`,
dashboard helpers, HA notifications. That's why there was no 10:30 record and it looked frozen.

**The 10:00 charge itself was legitimate.** The battery had drained to 16% overnight (rode 11–18%
on `wait_for_cheap_go_hard` — prices never dropped below ~14¢), so at 10:00 `peak_deadline_autonomous`
correctly fired the 5 kW rescue to make 85% by 2:55pm.

**Why the key fix didn't take at first — cross-device drift.** The user updated the key in the
**Mac's** `agent/.env`, but the agent runs on the **Pi**, and `.env` is gitignored so it never
syncs (exactly the hazard in global CLAUDE.md). Fixed by copying just the `ANTHROPIC_API_KEY` line to
the Pi's `.env` (backup at `~/home-energy-agent/agent/.env.bak`), verified it authenticates, ran a
clean cycle. The Pi's HA and Tessie tokens were always valid — only Anthropic was broken.

**Why the charge wouldn't stop — two real control bugs.**
1. **A `hold` never reverts the mode.** The 10:50 verdict was `hold`/`peak_solar_will_cover`, but it
   inherited `mode=autonomous` from the 10:00 charge, and under firmware 26.18.3 autonomous
   grid-charges at ~5 kW *regardless of reserve*. The hold branch only managed reserve.
2. **The hold reserve-drop trusted a stale sensor.** `sensor.powerwall_backup_reserve` read **5%**
   while the true setpoint was ~57% (gateway sensor confirmed 57), so the `if reserve > 5` guard
   skipped the drop. The manual override made it worse — it *freezes* commands, so it locked in the
   charging state rather than stopping it.
   Diagnosis was empirical: forcing `set_reserve(5)` via Tessie did nothing (5 kW continued);
   forcing `set_mode(self_consumption)` dropped it 5 kW → 1.7 kW immediately. Mode was the driver.
   The 11:00 cron then correctly took over: solar had flipped to **poor (44% of forecast)**, so it
   fired `solar_sponge_floor` → gentle 1.7 kW self_consumption charge toward the peak target. Correct.

**Fixes implemented this session (all with kill-switches + tests, deterministic control path):**

- **Rule 33 — receding-horizon deadline escalation.** `energy_agent.py` deadline branch no longer
  jumps to autonomous the instant `fill_slow ≥ hours_remaining`. It escalates to autonomous only at
  the *fast* rate's point-of-no-return (`hours_remaining ≤ fill_fast + FAST_ESCALATE_BUFFER_H`,
  default **1.5h**); below that it leads with a gentle self_consumption charge
  (`peak_deadline_gentle_lead`) and re-evaluates each cycle. This is the user's "chase until at least
  noon, only go hard if actually behind." The buffer is the demand-charge safety margin. Kill-switch
  `DEADLINE_GENTLE_LEAD`. On today's 10:00/16% case this yields gentle-lead, not 5 kW.
- **Hold branch reverts autonomous + unconditional reserve drop.** A `hold` now commands
  `self_consumption` if the current mode isn't already that, and drops reserve to 5%
  unconditionally when it reverts (no longer trusting the lagging sensor). Steady-state holds still
  send nothing. This is the direct fix for "stuck in autonomous / override won't stop it."
- **`energy_rules.md`** updated: Rule 13 table + new Rule 33 block; Rule 31 gains the
  "hold reverts autonomous" note.

**Tests:** updated `test_peak_deferral_trap_selfcons` (now correctly gentle-leads at 11:30) and added
6 tests (3 for Rule 33 incl. kill-switch, 3 for the hold-branch revert). **Source of truth is the
script runner** `python3 test_decision.py` (`check()` doesn't raise, so pytest masks failing checks).
Totals: **222 decision + 16 optimizer + 11 build_models, 0 failures.**

**NOT done — flagged for next session (robustness, the user's Q3):**
- **Fault-isolate the LLM call** (highest value): wrap ~line 2674 in try/except so an expired key or
  Anthropic outage degrades to "no narrative" instead of crashing the agent and killing logging.
- **Liveness alerting**: heartbeat per successful cycle + external monitor (no cycle in ~40 min →
  alert; loud if stale going into the demand window).
- **Silent key-expiry**: startup key-health ping that notifies on 401; consider a non-expiring key.
- **Single source of truth for secrets** so a key update can't miss the Pi again.
- **Pi single-point-of-failure**: a coarse always-on fallback in the Tesla app (Time-Based Control)
  so a dead Pi can't cost a demand charge; UPS/auto-restart.

**Deploy:** committed + pushed to `main` (Pi's 30-min cron pulls agent code; no `deploy_ha_config.sh`
— no `config/` change). **Watch next low-SoC peak morning:** it should gentle-lead from ~10am and
only escalate to 5 kW near ~1pm if still behind; and a `hold` after any autonomous charge should
revert to self_consumption and stop within one cycle.

**Close-out verification.** Commit `a7a8c38` pushed and pulled on the Pi (`git rev-parse` confirms);
`python3 test_decision.py` on the Pi → **222 passed, 0 failed**; a live cycle ran clean on the
deployed code (no crash, key working). **Demand window outcome (peak day):** the day recovered to
SoC **81%** and at 17:21 the battery was covering the whole house load from storage — battery power
+920 W (discharging), grid ~0 W (**zero import**), reserve at 5%. No demand-charge risk. Rule 30's
12% floor held overnight and `battery_low_soc_emergency_charge` did not fire. Slider check: 0
violations, all 7 helpers in-band.

## 2026-07-28 (morning review — read-only)

`/morning` run against the **live Pi** (Mac's `decisions.jsonl`/`daily_energy.jsonl` are stale, end
07-Jun; analysis used `energypi.local` — 2,989 cycles, current to 09:00). No code changes.

- **Peak day (July); battery rode to ~10–12% overnight again** (3rd morning running). Rule 33
  gentle-lead is live: 09:00 fired `peak_deadline_gentle_lead` at SoC 10 / 10¢. Watching it reach
  85% by 2:55pm without an early 5 kW burst. 07:30 price spike to **34¢** met by `survival_floor_defend`
  (Rule 30) — emergency automation did **not** fire. The overnight `wait_for_cheap_go_hard` strategy
  leaving it near-empty on a peak day is the standing MEDIUM todo.
- **Three-way (last 48h, ~100 cycles):** LLM↔det 99/100 (tautological post-cutover), LLM↔opt 83/100,
  opt↔det **82/100**. All 14 divergences are LP-holds while rules charge. 07-27 solar over-delivered
  (LP hold defensible, cause c). **07-26 & 07-28 solar poor/unreliable yet LP still `mpc_hold`,
  `grid_charge_now=0`, SoC 10–16%, projecting 23–66 kWh import** — deferring all charging to the last
  feasible slot under flat winter prices with no margin; rules correctly charged (07-26 recovered to
  81%). LP still not a cutover candidate — needs the risk knob / conservative solar quantile, and a
  check that the demand-window penalty is landing in the horizon. Det stays authoritative.
- **Journal (07-27):** PASS, min SoC 53%, 87% by 3pm, net 83¢. Schema gaps flagged (not built):
  autonomous-mode event timing/energy, intraday forecast evolution, an EV block (EV unplugged 07-27
  so not relevant yesterday, but a standing gap). Weather not suggested (no sensors).
- **Architecture:** Layer-1 logger healthy (`observations` 2,486 rows, ~52 days; `price_forecasts` 94k).
  Models rebuilt nightly (`built_at 07-28`, 51 obs-days). `self_consumption` held ~1.67 kW — the 07-22
  5 kW regime did **not** sustain; Rule 31 gentle-charge is keeping measured power ~1.6 kW as designed,
  so the "watch for flip to 5 kW" item resolves as *no flip, Rule 31 working*. `autonomous` populated
  (5.0 kW → 4.05@80 / 0.97@90). In Phase 4; advancement blocked on LP quality, not data.
- **Slider drift: clean night #4** — 0 violations / 27 cycles, all 7 helpers in-band (logged in todo).
- **Secrets rotation (Tessie/HA/Solcast) still outstanding** — HIGH, user action.

### Rule 31 gentle-charge — confirmed working (user observation, 2026-07-28)

User confirms the reserve-offset controller is behaving as intended: setting reserve only a little
above current SoC makes the battery **slow-charge** rather than slamming 5 kW. Matches this morning's
model read — `self_consumption` holds ~1.67 kW across 0–50% SoC (Rule 31 chasing `reserve = SoC + 6`,
not the 26.18.3 5 kW pull). Good outcome. **Monitoring over the next week** to confirm the
cycle-average stays ~1.6–1.7 kW while the controller is active (the session-20 watch item: if
`build_models` ever reports it high, add a fill-time clamp so the deadline budget can't under-count
charging time).

### Survival-floor defense is price-blind — the LP got the spike right (2026-07-28)

User observed the battery hit ~10% and gently charged at 05:30, 07:30 and 09:00 — the correct
*pattern*, but a human would have looked forward, seen the 07:30 price spike (34¢ realised, forecast
**36¢** at 07:00), and pre-charged earlier to cross it without buying at the peak. Asked whether the LP
would do better.

**Answer from the shadow log: yes, and it did.** At the **07:00** cycle the LP fired
`mpc_charge_grid` (target 24%, 2.95 kW) — pre-charging across the spike it saw one slot ahead — while
the rule layer held (`wait_for_cheap_go_hard`) and then bought at the **34¢** peak at 07:30 via
`survival_floor_defend`. Root cause: **Rule 30 (`survival_floor_defend`) is reactive and price-blind**
— it tops up whenever SoC ≤ 12% regardless of the forward price, so it can (and did) buy at a spike.
The LP's cost-min-over-horizon naturally pre-charges before a spike.

Caveats logged: (1) the LP charged at 07:00/22¢, not 05:00/14¢, because its floor is 5% and it saw no
breach until ~08:00 — so the *human* strategy (higher buffer, buy at the genuinely cheapest pre-spike
slot) is marginally cheaper than the current LP; raising the LP floor / adding the `risk` knob would
close that. (2) The LP is not uniformly better — on 07-26 (flat prices, poor solar, peak day) it held
too long and would have missed the deadline. LP shines with a price signal, flounders on flat days.

Dollar impact this morning ~10¢ (≈0.8 kWh at 34¢ vs ~15¢) — minor, but scales with spike size.

**Two fix options (not yet actioned — user's call):**
(a) *Incremental* — make Rule 30 forward-price-aware: defend the floor by charging at the cheapest
    slot in the look-ahead before the projected breach; don't top up *at* a spike if the floor won't
    breach before a cheaper slot. Stays in the rule layer.
(b) *Structural* — hand survival/spike-timing to the LP (Phase 5 direction); the 07:00 charge shows it
    already solves this.

### Secrets single-source-of-truth — Pi is canonical (2026-07-28)

Robustness item #4. Root cause of the 2026-07-26 outage was two unsynced `.env` copies: the user
updated the **Mac's** `.env`, but the agent runs on the **Pi**, and `.env` is gitignored so it never
synced. Decision + docs (no live-system change):
- **The Pi's `~/home-energy-agent/agent/.env` is the single source of truth** for production secrets.
  Confirmed the Mac's `.env` holds only `ANTHROPIC_API_KEY` while the Pi's holds all five
  (`ANTHROPIC_API_KEY`, `HA_URL`, `HA_TOKEN`, `TESSIE_TOKEN`, `TESSIE_SITE_ID`).
- Added a **DEV-ONLY banner** to the Mac's `.env` (full-line `#` comments, no key value touched/echoed).
- Rewrote tracked **`agent/.env.example`** to state the Pi-canonical model + the two Tessie stores.
- Updated **CONTEXT.md** with a "Secrets — single source of truth is the Pi" block; corrected the
  Tessie section (token is inline in `configuration.yaml` *pending* the rotation, not yet migrated).
- Noted operational detail: Pi `secrets.yaml` is **root-owned** → `sudo nano` for the Tessie step.
Optional future nicety (deferred): a Pi helper to derive HA's `tessie_bearer` from `.env` so a Tessie
rotation is one edit, not two — not worth adding to today's live rotation path (peak day, root-owned file).

### All three live keys rotated + Tessie `!secret` migration deployed (2026-07-28)

Closed the security exposure from the 2026-07-26 scrub (keys were compromised in git history →
rotation is the real fix). User regenerated all three; verified live as we went:
- **HA long-lived token** — Pi `.env` `HA_TOKEN` (183 chars). Verified `GET /api/` → 200; old revoked.
  Method note: nano rendered blank over `ssh -t`, and `read -rsp` failed on the Mac's zsh — switched to
  a no-echo `read -rs` + stdin→python line-replace run **on the Pi** (secrets never touched chat).
  Also caught the user editing the **Mac's** `.env` (the 07-26 trap) — production `.env` is on the Pi.
- **Solcast key** — regenerated + reconfigured in HA. `sensor.solcast_pv_forecast_*` all fresh, same
  entity ids, `api_used` reset. Agent reads Solcast only via these sensors → done.
- **Tessie token** (tessie.com → Settings → Developer) — 32 chars, updated in **both** Pi stores:
  `agent/.env` `TESSIE_TOKEN` (raw) and root-owned `secrets.yaml` `tessie_bearer: "Bearer …"` (via
  `sudo -v` then `sudo python3` stdin replace). Migrated `configuration.yaml`'s 4 headers
  (2 `rest:` sensors + `powerwall_set_backup_reserve` + `powerwall_set_mode`) from inline `Bearer` to
  `!secret tessie_bearer` (0 inline tokens left), deployed with `./deploy_ha_config.sh`.
  **Gotcha logged:** the deploy's reload covers input_*/template/automation but **not** `rest:` /
  `rest_command:` — `sensor.tessie_powerwall_charge` read `unknown` until I called `rest.reload` +
  `rest_command.reload`. Then verified all three paths: agent token → Tessie `live_status` 200 (SoC 31.8);
  HA read → `tessie_powerwall_charge` = 32; HA write → `powerwall_set_backup_reserve(34)` no-op → 200
  (the exact call the 2:55pm safety automation makes), reserve unchanged. Zero config drift after deploy.

Repo working tree now has **no live secret anywhere**; the values still in git *history* are dead post-
rotation, so the history rewrite stays optional. Not committed/pushed yet (awaiting user go-ahead).

### Robustness #1 — LLM narrative call fault-isolated (2026-07-28)

Directly fixes the 2026-07-26 failure mode: an expired `ANTHROPIC_API_KEY` raised at
`client.messages.create` every cycle and, because `log_decision()` is called *by the LLM as a tool*,
the crash killed all post-crash logging (decisions.jsonl / dashboard / notifications) — control was
fine but the agent looked frozen. Change (`energy_agent.py`, control path untouched):
- Wrapped the whole LLM narrative `while` loop in try/except. On any failure the cycle degrades to the
  deterministic `_build_auto_summary` + `log_decision` fallback (same primitives the Phase-7 routine
  path uses), so the cycle still records itself instead of going dark. Prints a clear
  `LLM narrative call failed (Type: msg)` to stderr.
- **Double-write guard:** a `_llm_logged` flag is set when the LLM successfully calls `log_decision`
  during the loop; the fallback only fires if it hasn't, so a *later-turn* failure (after the narrative
  already logged) can't duplicate the JSONL row or re-fire notifications.
- **Scope-safe:** the fallback reads `_cycle_context.get("decision_context") or {}` rather than bare
  `_ctx` (which is assigned inside the shadow-context try and could be undefined if that block failed),
  so the safety-net itself can't NameError.
- New JSONL field **`llm_narrative_failed`** (default False) marks degraded cycles — feeds the
  liveness-alert / silent-key-expiry follow-ups (robustness #2/#3, still open).
Verified: `py_compile` OK, module imports clean, **222 decision tests pass** (0 fail),
`_build_auto_summary({})` returns valid strings on a sparse ctx. No dedicated unit test of the fallback
path yet (needs full-cycle mocking or a loop-extraction refactor) — deferred. Not deployed yet
(awaiting go-ahead; Pi cron pulls `main`).

### Robustness #2 (agent side) — liveness heartbeat / dead-man's-switch (2026-07-28)

The one failure mode nothing on the Pi can self-report is the Pi (or cron, or the whole process) dying —
HA can't alert about its own host being down. So the agent now pings an external dead-man's-switch each
cycle; the monitor alerts when the pings STOP. Monitor: **Healthchecks.io** (user's choice).
- `_send_heartbeat(suffix, body)` in `energy_agent.py`: POSTs `HEALTHCHECK_URL + suffix` (8s timeout),
  no-op if the env var is unset, wrapped so it can NEVER raise into the cycle. `requests` already imported.
- Entrypoint (`__main__`) wraps `run_agent`: on normal return → success ping (`ok`, or
  `degraded: llm_narrative_failed` when the LLM fallback fired this cycle); on exception → `/fail` ping
  then re-raise so the crash still surfaces in cron/logs. `--dry-run` never pings (manual test ≠ prod).
- **Cadence decision (user):** keep pinging every cycle (cheap, fine-grained last-seen); set the ALERT
  threshold on the Healthchecks check, not in code — recommended period 30 min / grace ~2 h (~4 missed
  cycles). Rationale: don't hair-trigger on a single missed 30-min cycle; a dead agent is an edge case.
- **Trade-off noted, deferred:** a relaxed grace can alert *after* the 2:55pm reserve reset. A tighter
  HA-side staleness check during the 3–9pm run-up ("loudly into the demand window") is the follow-on.
Verified: py_compile OK; `HEALTHCHECK_URL` unset → true no-op (no network); a bad URL is caught (prints
non-fatal warning, no raise); 222 decision tests pass. **User setup pending:** create the Healthchecks
check + add `HEALTHCHECK_URL` to the Pi's `agent/.env`. Not committed yet (awaiting go-ahead).

---

## 2026-07-29 — EV false-plugged bug fixed + `/morning` repointed at the Pi

**EV bug (user-reported):** the 10:00 cycle narrative said the EV was "plugged in at 74% SoC …
Zappi set to Fast (6.0¢ ≤ ultra-cheap 10¢)" while the car was neither connected nor charging
(user confirmed via HA sensors). Root-caused to `get_current_state()`:
`ev_plugged = ev_plug_state != "EV Disconnected"`. At 10:00 the **whole Zappi integration was
`unavailable`** (the decision record carries `ev_zappi_mode_before: 'unavailable'`), so the plug
sensor read `"unavailable"`, which is `!= "EV Disconnected"` → `ev_plugged = True`. The `ev_soc=74`
came from the Polestar (independent, fine), and the false plug state cascaded into a `set_zappi(Fast)`
action + misleading narrative. Confirmed live at ~10:30: plug sensor `EV Disconnected`, Polestar
`charger_connection_status=Disconnected` / `charging_status=Idle` — the bug only bites when the Zappi
drops offline. **Fix:** `ev_plugged = ev_plug_state in ("EV Connected", "Charging")` (fail-safe;
CONTEXT confirms those are the only two connected states). Unknown/unavailable ⇒ not plugged ⇒ the EV
verdict short-circuits to `ev_disconnected` (line ~1750) and issues no Zappi command. `py_compile` OK.
**Not deployed yet** — agent code, reaches the Pi via `git push` (30-min cron pull); stacked behind the
already-unpushed Rules 31/30/32/33 + robustness #1/#2. Suggested one deploy covers all.

**`/morning` command repointed at the Pi.** The command is run from the Mac but the agent's data
lives on `energypi.local`; the Mac's `decisions.jsonl` / `daily_energy.jsonl` are stale dev snapshots
(stop early June) and `energy_log.db` / `model_params.json` are gitignored/machine-local. Added a
"Data source" block instructing it to read those four files from the Pi over SSH, while keeping the
git-tracked doc files local. Also corrected the field-name note: the decision timestamp field is
**`ts`**, not `timestamp` (this cost a debugging round this morning).

**Morning brief (data live from Pi):** peak day, 4th consecutive low-overnight peak morning (rode
11–20%, `survival_floor_defend` at 06:30/08:30, Rule 30 floor held, emergency automation did not fire),
poor solar, gentle-leading to 85%. Det↔LP agreement 83.5% since the 07-22 clean restart (78.6% over the
last ~2.5d). Divergences separate cleanly into (a) the `survival_floor_defend`-buys-at-a-spike bug where
LP is right (07-28 07:30 charged at 34¢ vs LP pre-charge at 07:00) and (b) robust-MPC poor-solar days
where the rule layer's insurance charge is right (07-28 solar delivered 45% of forecast). Recommendation
unchanged: not ready for LP-to-control until the LP has a conservative solar quantile / risk knob; the
incremental win is making Rule 30 forward-price-aware.

---

## 2026-07-29 (PM) — Powerwall went inert on a peak day; full power-down fixed it; gateway IP drift broke HA

**Incident (peak demand-charge day).** Early afternoon the Powerwall stopped participating: at ~52% SoC
it sat **idle (battery_power ≈ 0), neither charging nor discharging, exporting surplus solar to grid**
(briefly at negative FIT), and was **unresponsive to mode/reserve commands from both Tessie *and* the
Tesla app**. This was NOT an agent/mode-logic problem — commands returned HTTP 200 at Tesla's cloud but
the battery never acted. Escalating reboots: Powerwall restart (no effect) → Gateway restart (no effect)
→ **full power-down of Powerwall + Gateway CLEARED it** (gateway `start_time` 14:26; came back grid-
charging at 5 kW in autonomous/reserve 100).

**Diagnosis red herrings (mine, corrected):** (1) I misread HA `last_updated` (UTC) against the Pi's
local clock and wrongly called all sensors "frozen since 03:43" — they were fresh. (2) `binary_sensor.
tesla_powerwall_2_connected_to_tesla=off` is a stuck/unreliable local sensor (Tessie was streaming live
data throughout) — do not trust it. Ground truth all afternoon was the **live Tessie cloud API** (changing
values, current timestamps, physics balanced).

**Root cause of the HA/console blackout — gateway DHCP drift.** After the full power-down the Tesla
Energy Gateway rejoined WiFi with a **new IP: 192.168.68.51** (was **.65**). HA's `tesla_powerwall`
integration is hardcoded to .65 → "Cannot connect to host 192.168.68.65:443" → all `sensor.
tesla_powerwall_2_*` went `unavailable`. Confirmed .51 is the gateway: `https://192.168.68.51/api/status`
→ 200, `device_type:teg`, DIN `1152100-14-J--…`, serial `TG1220430036SJ`, fw 26.18.3, MAC
**28:0f:eb:91:6d:f0** (Tesla OUI). The gateway's local API is healthy — HA was just pointed at the stale
IP. Auto-rediscovery didn't catch it (dual-homing: discovery broadcasts go out eth0, never reaching the
68.x WiFi side — the documented CONTEXT issue). **The .65 that still pinged is a *different* device
(MAC c4:e7:ae:…) that took the freed lease — that's what threw my earlier "not a DHCP drift" call.**

**Why the 2:55 demand-window reset failed (REAL BUG, root-caused from HA log).**
`automation.battery_reset_reserve_at_2_55pm_before_demand_window` **errored before setting reserve/mode**:
its notification data template does `{{ states('sensor.tesla_powerwall_2_charge') | int }}` (and a
`| int < 80` check) with **no default**, and that local sensor was `unavailable`, so `int('unavailable')`
raised → whole automation aborted. Same fragile pattern is used across **many** automations (most are
disabled/agent-handled, so they didn't fire; the active demand-window warnings and the **9pm
`battery_post_demand_window_restore`** are exposed to the same crash while the local integration is down).

**How the window was saved.** My Pi-side guardian (`/tmp/dw_backstop.py`) checked at 14:56:34, found
still autonomous/reserve 100, and applied **self_consumption + reserve 5** (the user's manual "stop" also
contributed). Confirmed at 15:02: self_consumption, reserve 5, **discharging, grid import 0**. Battery
entered the window at ~67% (≈8 kWh usable) — comfortably covers the peak-30-min metric. Also noted a
persistent **gateway command-lag** (~1–2 min between a Tessie command and the battery acting).

**Done today (user):** Deco **DHCP reservations** — gateway `28:0f:eb:91:6d:f0` → 192.168.68.51 (the
permanent fix), plus Mac Studio and Arlo hub. Manual override was ON for the window.

**QUEUED (after 9pm / next session — not yet done):**
1. **Repoint HA `tesla_powerwall` host .65 → .51.** No UI "Reconfigure" in this version → either
   Delete + Add device at 192.168.68.51 (+ gateway password), or edit the stored host + restart HA
   (preserves creds; needs write access to `.storage/core.config_entries` — may be root-owned).
2. **Harden the automation class (HIGH).** Switch `sensor.tesla_powerwall_2_charge` refs in notification
   templates to `sensor.tessie_powerwall_charge` with `| int(0)` defaults so an unavailable local sensor
   can never again crash the 2:55 reset (or the 9pm restore). Cloud Tessie sensor is the reliable source.
3. Overnight handled by turning **manual override OFF** — the agent runs off the Tessie SoC (unaffected by
   the dead local integration) and manages reserve-restore + overnight charging itself, so the flaky 9pm
   automation is moot. (Unrelated: `simonhome.ddns.net` No-IP redemption email is NOT part of this system —
   HA external access is Cloudflare `agent.sol.io`; the DDNS name was ad-hoc travel access, being let expire.)

**RESOLVED same session (~22:30).**
- **HA repoint DONE.** User set Deco DHCP reservations (gateway `28:0f:eb:91:6d:f0` → .51, + Mac Studio +
  Arlo) and re-added the `tesla_powerwall` integration at 192.168.68.51 via the UI. **Gateway `customer`
  login = last 5 chars of the label `PASSWORD` field** (physical label inside the gateway) — not the full
  label password (that's the WiFi/AP password) and not the serial. Actual value is in the user's password
  manager, deliberately NOT recorded here (global secrets rule). Local sensors back.
- **Automation hardening DONE + deployed.** Defaulted **every** bare `| int` (30) and `| float` (2) in
  `config/automations.yaml` → `int(0)`/`float(0)`, and switched demand-window notification SoC refs from
  the local `sensor.tesla_powerwall_2_charge` to cloud `sensor.tessie_powerwall_charge`. `deploy_ha_config.sh`
  validated + reloaded, **zero drift**. Proven via HA `/api/template`: a forced-unavailable sensor rendered
  `0% and below 80` instead of raising. The 2:55 reset's `set_mode`/`set_backup_reserve` already run before
  the (now crash-proof) notify, so the reset is fully robust. Follow-up (not urgent): move the two
  demand-window WARNING triggers off the local sensor to Tessie so they still fire if the gateway drops again.

## 2026-08-04 (evening — morning-ea review + SolarEdge feed stall investigation)

**Morning-ea brief (run 18:30, peak day, in demand window).** System healthy: agent cycling
normally, `energy_log.db` 2,843 obs + 109k price-forecast rows (updated 18:30), models rebuilt today
(`obs_days 58`, self_consumption still 1.67 kW — the 07-22/23 5 kW regime did NOT sustain, asymmetric
window absorbed it). **Both previously "pending git push" fixes are now DEPLOYED on the Pi** — Rule 35
`PEAK_EVE_RUNUP` (commit bbe86c1) and LP Family-A instrumentation `LOG_LP_INPUTS`/`exec_charge_derate`
(b794fa6, 176f39f). todo.md still flags these ⏳ pending — stale, correct next session.
- **det↔LP agreement**: 80% since the 07-22 clean restart (531/667), ~79% last 48h. All 10 recent
  divergences were today: morning DET-charge/LP-hold (survival_floor_defend at **15¢/18¢** — the
  price-blind class, recurred; + peak_deadline_gentle_lead, defensible peak-day hedge), afternoon
  reversed (12:00 & 14:30 LP wanted to charge more/cheaper at 6–11¢ while DET held at target_met/
  peak_solar_will_cover). Battery rode to **11% overnight again** — overnight-strategy item still live.
- Slider drift review: **clean**, 0 violations across 29 overnight cycles, all in-band.

**SolarEdge feed stall (user reported "data stuck").** Diagnosed to the **SolarEdge cloud/inverter
telemetry**, NOT HA and NOT the LAN (user confirmed inverter connected, no local errors).
- Evidence: `sensor.solaredge_current_power` tracked normally through 03 Aug (→0 at sunset), then
  recorded no change through all of 04 Aug daylight, and read a stale **1833 W (1.79 kW) after dark**
  while Solcast independently read 0. HA's SolarEdge entities are a **faithful mirror of the cloud** —
  they exactly match the mySolarEdge app: energy_today **8609 Wh = app's 8.61 kWh**, solar_power
  **1.79 kW = app's "1.79 now"**, and the app's own **"last updated 4.18 h ago"** (≈14:40 Sydney) is
  the real tell: the **inverter stopped uploading telemetry to the SolarEdge cloud mid-afternoon** and
  everything froze on that last snapshot. Distinct from the 2026-07-30 stall (there the *source* showed
  0; here the **energy channel stayed healthy while only the current-power channel froze**).
- Impact: cosmetic + agent solar-**accuracy** check unreliable while stuck (may over-charge from grid);
  control unaffected (forecasts on Solcast + SoC). ~1–2 kWh of late-afternoon generation likely
  unrecorded; 8.61 kWh is a normal winter day. **HA reload is pointless** (nothing fresher in the cloud).
- **Plan (user: "will review tomorrow"):** this "stopped mid-afternoon, frozen on last sample" pattern
  usually self-clears overnight when the inverter powers down and re-inits monitoring at dawn. Check the
  app mid-morning tomorrow — if current power tracks the sun and "last updated" reads minutes-ago, fixed.
  If still frozen through tomorrow's daylight, physical inverter AC restart (isolator off ~30 s, on) to
  rebuild the monitoring session; check comms S_OK.

## 2026-08-05 (morning — morning-ea brief + Amber key rotation closed)

**Morning-ea brief (peak day).** Agent healthy, cycling to 08:30; `energy_log.db` 2,871 obs rows +
110k PF rows, current. Models rebuilt today (`obs_days 59`, `self_consumption` still **1.67 kW** — the
07-22/23 5 kW regime never sustained). Both formerly-pending fixes (Rule 35, LP Family-A instrumentation)
confirmed deployed. **Battery rode low overnight again** — 11% @ 06:30, 15% @ 08:30 — and defended the
survival floor by charging `self_consumption` at **19–23¢** (the price-blind `survival_floor_defend`
class, live again). det↔LP agreement **78%** over last 100 cycles / **16/18 today**; both of today's
divergences were `survival_floor_defend` (DET charge @ 19–21¢) vs LP `mpc_hold` — **LP right** (buying
survival power at the morning peak). Slider drift: clean. Journal schema complete bar a suggested **EV
block** (data exists via Polestar + Zappi sensors). Minor: `data_logger.py` CLI health check needs
`venv/bin/python` (`pytz` missing from system python3).

**Amber key rotation — DONE (closes todo item 1a).** User rotated HA's Amber integration to a new token.
- **Verified before revoking the old one** (via HA API over SSH, `/tmp/amber_check.py` on the Pi):
  `sensor.1a_wigram_road_glebe_general_price` kept the **same entity id** (no `_2` suffix) and read
  **fresh — 0.5 min ago** (15¢ general, 8¢ feed-in, forecasts 0.5 min) on the new key. Successful
  sub-minute polling = new key valid (a bad key goes stale/unavailable, not fresh).
- **After revocation:** re-checked — still live, `general_price` 1.9 min ago, forecasts 0.9 min. Feed
  confirmed polling on the new token with the old one gone. **The last owed Amber rotation is closed.**
- **Key-placement clarified (recorded in todo):** the agent reads Amber prices from the **HA sensor**, so
  the live-feed token belongs in **HA's Amber integration**, *not* `agent/.env` (which has no Amber var).
  Only the **export-scripts** Amber token lives in a `.env` (`Amber Electric Data/.env` `AMBER_API_KEY`).
- **Convention established:** one Amber token **per consumer**, named by location (`home-assistant` vs
  export-scripts), not by function — Amber tokens are unscoped (all full read access), so separate tokens
  buy independent rotation + contained blast radius, not least-privilege. "Billing vs general" retired.
- **SolarEdge — still owed.** Current key now in `Amber Electric Data/.env` `SOLAREDGE_API_KEY` (scripts no
  longer error) but **not rotated** — user lacks portal admin access yet. Deferred; separate from the
  SolarEdge telemetry stall.

**Rule 36 — Quiet mode (item ① of the new work plan): mute notifications + pause LLM.** New
`input_boolean.agent_narrative_disable` ("Quiet mode"). Built in three passes as the real notification
surface revealed itself:
1. **LLM skip (commit 3c1175f).** Toggle ON → skip the paid LLM narrative call; log via the deterministic
   `_build_auto_summary` (fixed to render the verdict `action`, not a hardcoded "hold"). Control untouched
   (deterministic layer + demand guard run earlier). Inverted sense (default OFF = narrate); fails toward
   narrating. 227/25/11 tests pass. Config deployed, agent code pushed.
2. **Also mute the agent's own notifications (commit bebc393).** Gap found in use: `log_decision()` creates
   the `🔋 Battery` / `🚗 EV` persistent_notifications every cycle via fixed `notification_id` *regardless*
   of the LLM, so pausing the LLM alone left them firing — not what the user wanted. Now quiet mode also
   skips both `persistent_notification.create` calls and dismisses any on screen. Everything else (logbook,
   dashboard helpers, JSONL, heartbeat, shadow/optimizer fields) still writes. Relabelled the toggle.
3. **Also mute 6 informational HA automations (this commit).** Second surface found: the user's "Solar
   Underperforming vs Solcast" popup came from a Layer-3 automation, not the agent. ~24 automations fire
   their own notifications (none call the LLM → display-only, no API cost). Gated the 6 *enabled non-safety*
   ones with a `condition: template` (`!= 'on'`) placed **after** their control actions, so only the notify
   is skipped, never control; fails toward notifying. Safety/demand-window alerts and the 12
   `initial_state:false` (never-fire) automations left alone. Deployed to live HA (validated + reloaded,
   **zero drift**), pushed. See energy_rules Rule 36 for the gated/kept lists.

**Net:** Quiet mode ON = no LLM cost + no chatter (agent 🔋/🚗 + 6 informational automations), while all
control and every safety/demand-window alert keep working. Toggle currently OFF. Item ① complete.

**Item ⑦ — "Agent Active" status readout + manual-override relabel (afternoon).** User flagged the card
entry "Manual override (agent hands off)" as a confusing double-negative (ON = agent OFF) and suggested
flipping it to "Agent is Active". **Declined the flip on safety grounds** and did the safe equivalent:
`agent_manual_override` is OFF = agent active *on purpose* (a fresh/reset `input_boolean` defaults OFF, and
the overnight helper-reset gremlin must land on the SAFE state); an inverted `agent_active` would default
to agent-paused. Instead added a **read-only** `binary_sensor.agent_active` template (`configuration.yaml`,
`device_class: running`) with a `status` attribute for the positive readout, **expiry-aware** (mirrors
`_manual_override_active()`'s 12h auto-resume that doesn't clear the boolean). Deployed (template reloaded,
zero drift) + verified live: state `on`, status "Active — in control", override boolean off. Recommended
card pairs a `type: attribute` status row with the toggle relabelled "Manual override — ON pauses the
agent". energy_rules Rule 27 + todo ⑦ updated. Display-only — no code/control change. **Battery recovered
to ~79% by 14:00** (solar sponge) after the 11–15% overnight trough.

**⑦ superseded same afternoon — inverted BOTH toggles to "ON = on / OFF = off", default ON.** The user
found the status-sensor + double-negative toggle still confusing and asked for the clean version: two
plain switches where ON = active. Implemented properly (this was a control-path change — the Agent Control
switch gates whether the rule layer commands the battery):
- **`agent_manual_override` (ON=paused) → `input_boolean.agent_active`** ("Agent Control", ON=active).
  `_manual_override_active()` → `_agent_paused()`; reads OFF as paused; **fails safe toward active** (only
  an explicit `off` pauses — `unavailable`/404/error all = active); **12h auto-resume now writes the switch
  back ON** (`ha_service turn_on`) so the dashboard stays truthful. JSONL field `manual_override` kept
  (now = "was paused").
- **`agent_narrative_disable` (ON=quiet) → `input_boolean.agent_narrative`** ("Agent Narrative",
  ON=narrate). `_narrative_disabled()` reads OFF as quiet; 6 automation conditions flipped to `!= 'off'`.
- **Both `initial: on`** — defaults ON on creation AND forced ON after every HA restart. This is what makes
  ON=active *safe* as a default and **defuses the earlier objection** (that a fresh/gremlin-reset boolean
  defaults OFF, so OFF had to be the safe state): with `initial: on` + fail-safe-active + auto-resume, an
  accidental OFF self-heals.
- Removed the interim `binary_sensor.agent_active`. Updated `gap_experiment.py` (pause = turn agent_active
  OFF). Repointed the deploy-script verify list to `agent_active`. Rewrote `test_manual_override`
  (now covers `unavailable → active`): **228 decision + 25 + 11 pass**. Deployed (both toggles live, read
  `on`; zero drift), pushed. energy_rules Rule 27 + 36, CONTEXT, todo ⑦ all updated. **User to paste the
  new 2-toggle card.**

**SolarEdge telemetry stall RECURRED (~13:00 today) — now a daily pattern.** User reported the inverter
flatlined again at 1pm. Confirmed via HA API at 14:35: `sensor.solaredge_current_power` (2834 W) AND
`sensor.solaredge_energy_today` (4527 Wh) both frozen **95.6 min ago (~13:00)** — a *fuller* freeze than
yesterday (04 Aug ~14:40, only current-power froze; energy stayed live). **Isolated to the SolarEdge feed:**
every other source is fresh — `sensor.solar_power_w` (Powerwall solar CT) live at 1828 W (0.3 min ago),
Solcast `power_now` 2210 W (0.4 min). So **not HA, not the home network, not the Pi** (Solcast + Tessie,
both cloud, update fine) — the inverter→SolarEdge-cloud uplink or the SolarEdge cloud specifically. Pattern
is early-afternoon (yesterday 14:40, today 13:00) → likely the inverter's **monitoring comms module**
(possibly thermal at peak) or SolarEdge cloud. **Control impact negligible:** agent's real-time solar =
Powerwall CT (live), forecast = Solcast (live); SolarEdge only feeds the accuracy check, frozen on a *high*
value so it won't wrongly zero solar. Demand window unaffected (SoC + Solcast drive it). **Next (user):**
(1) mySolarEdge app "last updated" — if ~1pm, it's inverter→cloud (physical); (2) SetApp comms status
(S_OK); (3) physical inverter AC restart rebuilds the session but is a band-aid given the daily recurrence
— root cause is the monitoring uplink. Tracked for tomorrow.
- **CONFIRMED inverter→cloud (user checked mySolarEdge ~14:40):** app "last solar update" reads **12:45pm
  then stops** — the SolarEdge *cloud itself* has no data past 12:45, so the **inverter stopped uploading at
  12:45pm**. HA is mirroring a frozen cloud → an HA reload is pointless. **Inverter is still GENERATING
  normally** (Powerwall CT ~1.8 kW live) — only monitoring/reporting dropped, no solar energy lost. Root
  cause = the inverter's monitoring comms module (thermal hypothesis: consistent ~1pm timing = peak heat).
  **Tomorrow:** determine how the inverter connects to SolarEdge (ethernet / SolarEdge Wi-Fi module /
  cellular) — decides the fix; check SetApp Server Comm. / S_OK; consider inverter ventilation/sun exposure.

---

## 2026-08-06 — Rule 30 made price-aware; survival floor rescoped to ride-to-5% (item ②)

**Morning brief:** demand window passed all three of 08-03/04/05 (peak days; 3pm SoC 89–90%; cost
$0.37–$1.11) despite solar running 38–47% of forecast — the rule layer's insurance held. Agent
healthy (data logger 2,924 rows / 2 months). SolarEdge telemetry stall recurring ~1pm daily
(cosmetic — control uses Powerwall CT + Solcast). Slider-drift check clean.

**Two-way (det ↔ LP), last ~2 days:** 71 cycles with both verdicts, **55/71 (77%) agree**. The 16
divergences: (a) price-blind `survival_floor_defend` buying at morning spikes (06:30/08:00 08-05 at
21¢/19¢; 08:00 08-06 at 27¢) while the LP held — the real bug, fixed today; (b) `peak_deadline_
gentle_lead` charging while the LP held — robust-solar insurance, vindicated (solar underdelivered,
windows passed); (c) 14:00 08-05 `peak_solar_will_cover` HOLD vs LP `mpc_charge_grid` — det right,
solar covered to 90%.

**Item ② — `survival_floor_defend` forward-price fix (DONE — deployed + pushed, commit `7377bfe`).**

- **Root of the bug:** the 2026-07-25 revision defended a 12% floor by force-charging any low-SoC
  HOLD *at the current price*, to keep the battery off the emergency automation's 10% trigger. That
  reintroduced price-blindness — it bought survival insurance *at the spike*.
- **Decision (with the user):** battery health is not the constraint (Tesla BMS keeps a hidden
  buffer below app-0%; low SoC is the gentle end for NMC — high-SoC parking is the aging villain).
  The **5% physical reserve is the survival backstop** (Powerwall parks, grid covers the house).
  So **ride to 5%** while waiting for a cheaper slot — matching the LP.
- **Code (`energy_agent.py`):** Rule 30 block now defers. At a HOLD with SoC ≤ 12%, if
  `forward_min < price − SURVIVAL_DEFER_MARGIN_C` (1¢) it **keeps the HOLD** (rides toward 5%, buys
  the cheaper slot later); only when the current slot is already the cheapest ahead does it force
  the gentle `survival_floor_defend` top-up. New kill-switch `SURVIVAL_FLOOR_PRICE_AWARE` (reverts
  just the price-awareness); `SURVIVAL_FLOOR_DEFENSE` still disables the whole rule.
- **Config (`automations.yaml`):** `battery_low_soc_emergency_charge` trigger + condition lowered
  **10% → 5%** so it can't fight the deliberate ride-down (SoC parks at the 5% reserve and can't
  fall below it, so it fires only if the reserve itself fails). Dead-agent demand-charge role now
  covered by the Healthchecks alert + Tesla-app schedule (⑤); future gate on `sensor.agent_last_run`
  (⑧). `deploy_ha_config.sh --check`: the description + two `below:` values are the ONLY drift.
- **Tests:** 3 added (`_defers_to_cheaper_slot`, `_charges_when_no_cheaper_slot`,
  `_price_aware_killswitch`). **232 decision + 25 optimizer + 11 build_models pass, 0 fail.** The
  existing flat-price survival tests still pass (flat → nothing cheaper ahead → still charges).
- **energy_rules.md Rule 30** updated (appended a 2026-08-06 revision; history retained).
- **Went live (user go-ahead):** `./deploy_ha_config.sh` ran — automations reloaded, `--check` now
  reports **zero drift**; live verify SoC 14%, `agent_active` on. Then committed the 7 item-② files
  (code + config + docs) as `7377bfe` and pushed to `origin/main` (Pi pulls on its next 30-min cron
  ~09:30). Pre-existing unrelated tree changes (`ARCHITECTURE.md`, `SIMON - Terminal Commands`, the
  `.claude/commands` rename) were deliberately left uncommitted — not this session's work. Secret
  scan of the diff clean; local `main` was level with origin before the commit (not stale).
- **Watch (next low-SoC morning):** SoC should ride toward ~5% and charge at the cheap Solar Sponge
  slot, **not** at a morning spike; the emergency automation should stay silent; `decisions.jsonl`
  should show `survival_floor_defend` firing far less (a low-SoC HOLD keeping its base rule, e.g.
  `wait_for_cheap_go_hard`, = it correctly deferred). If the battery parks at 5% and then misses the
  peak-day 85%-by-2:55pm climb, confirm the peak-deadline branch is escalating (it protects the
  demand charge independently of Rule 30).
- **Not fixed by this (still open):** the same price-blind class in the overnight `nonpeak_*`
  escalations (MEDIUM item) — item ② covered `survival_floor_defend` specifically.
- **Also today:** the morning-brief point-5 journal review was logged into todo item ④ (EV block
  confirmed as the one real schema gap; weather/AC deferred until those sensors exist).

## 2026-08-08 (LP robustness — conservative solar quantile built + offline knob sweep)

Followed the morning brief's "unblock" thread (advance the shadow LP toward control by making it plan
against a conservative solar forecast). **Replay-first**, per the user — build the lever as a default-off
option + an offline sweep harness over logged cycles, measure, decide later. **Nothing enabled live.**

**Built (`agent/optimizer.py`, all default-off → live shadow unchanged):**
- **`OptParams.solar_quantile_k`** (default 0.0) — new *forecast-risk* knob, dedicated (user chose option
  1 over overloading `risk`). `_build_solar_series()` now applies the per-hour correction as a
  conservative quantile `max(ratio − k·uncertainty, 0)` (both from `model_params` `solar_correction`)
  instead of the mean `ratio`. Because the morning hours carry `uncertainty ≈ ratio` (09:00: 0.16/0.18)
  while midday is well-forecast (13:00: 0.72/0.26), k trims untrustworthy mornings hard and reliable
  midday gently — which the existing flat `risk` haircut structurally can't. k=0 is a verified no-op.
  Logged to `optimizer_context.inputs.solar_quantile_k` for replay.
- **9 tests** (`test_optimizer.py`, now **34 pass / 0 fail**): direct per-hour asymmetry check, an
  end-to-end solar-trusted hold→charge flip, k=0 no-op, non-negativity, and input logging.
- **`agent/replay_solar_quantile.py`** — offline harness: reconstructs `optimize_battery()` args from the
  logged per-slot inputs (logged since 08-01) and re-solves at a grid of (`solar_quantile_k`,
  `exec_charge_derate`), scoring against the deterministic layer with two *directional* counts —
  A = DET-charge/LP-hold (LP under-charges; split solar-trusted vs solar-zeroed) and B = DET-hold/LP-charge
  (LP over-charges).

**Sweep result (339 replayable cycles, 08-01→08-08, winter, solar 40–47% of forecast):**
- **Fidelity 100%** — baseline (k=0, derate=1.0) reproduces all 339 logged LP verdicts, so the
  reconstruction is faithful.
- **Baseline:** 79.4% DET-agreement; **A=58** (trusted 35 / zeroed 23), **B=12**.
- **`solar_quantile_k` barely moves anything:** k=0→2.0 shifts A_trusted only 35→33 while B creeps 12→16.
  **The conservative solar quantile is NOT the winter unblock** — in winter the mean ratio already yields
  tiny morning solar, so trimming it changes almost no decisions. Hypothesis: it's a *summer* lever (when
  trusted solar is large) — re-run this sweep on summer data before judging it. Good that we measured
  before enabling: this is the lever I'd have wrongly turned on from the brief's framing.
- **`exec_charge_derate` IS the winter lever** (matches the 07-31 replay): derate=0.5 → A=39 / agree 81.4%
  (B=24); **derate=0.3 → A=33 (zeroed 23→4) / agree 85.5% / B=16**. Combining both knobs adds nothing over
  the derate alone.

**Outcome context (added same session — `replay_solar_quantile.py --daily`, joins `daily_energy.jsonl`):**
per-day divergence counts beside each day's ACTUAL outcome. **All 8 days (08-01→08-07) passed the demand
window with large margin** — min SoC in the window 38–70%, peak import 0.02–0.21 kW, cost $0.23–$2.38,
solar 0.38–0.47 of forecast. Two things this reveals that DET-agreement hid:
- **DET's morning insurance charging was not needed on any of these days** — the battery always had 38%+
  to spare at the window's worst point. So the LP's tendency to *hold* (the A "under-charge" divergences)
  would very likely have been **safe and cheaper** here. On winter evidence the LP's holding instinct
  looks *right*; it may be **DET that over-insures**, not the LP that under-charges — the opposite of the
  morning brief's framing.
- **`derate=0.3` concentrates its extra charging on the days that needed it LEAST** — e.g. 08-06 (min SoC
  70%, cost $0.23) goes base 8/2 → der 1/5: it removes 7 under-charges but adds 3 over-charges on the
  easiest day. So the derate's headline "85.5% agreement" is buying insurance the outcomes show was wasted.
  **Do not enable derate=0.3** on this basis.

**The caveat that blocks any cutover call (load-bearing):** a per-cycle replay cannot validate the LP's
*forward trajectory*. These days passed because DET charged to ~83–95% by 3pm; had the LP held through the
mornings it might have arrived short (08-07 reached only 83% by 3pm even *with* DET charging + solar at
46%). The outcome scores DET, not the LP counterfactual. **The real validator is a full-day CLOSED-LOOP LP
simulation** — roll the LP forward feeding its own dispatch back into SoC, scored on "hit 85% by 2:55pm, at
what $." That's the next step (bigger piece) before trusting any lever.

**Decision this session: enable nothing.** Keep both knobs default-off. `solar_quantile_k` stays as the
probable *summer* lever (re-test when solar is trusted). The morning-brief command now runs this sweep
daily (with a spring/summer watch on the quantile) until a cutover lever is chosen. **Committed** the
infrastructure (knob + tests + harness + docs); Pi picks it up on its next cron. Pi live checkout was
untouched during analysis (ran from `/tmp/lp_test`).

## 2026-08-08 (live diagnosis → Rule 37 proposal: front-load the cheap floor at the hard rate)

User asked at ~10:28am why the battery (16%) was on a slow ~1.6 kW trickle when price was at its **6¢
daily floor (nothing cheaper ahead)** and solar was weak. Pulled the live cycles:
- 07:00–09:00 rode at the **5% reserve** (deliberate item-② ride-down), holding for the cheap morning slot
  (`wait_for_cheap_go_hard`, `go_hard_slot` ~8–9¢ a few hours out) — working as designed.
- 09:30 price hit 9¢ → `peak_charge_now` but **gentle** (Rule 31 chase, reserve `SoC+6`); climbed 5→16% by
  10:30 ≈ 1.5 kW.
- 10:30: rule `solar_sponge_floor`, `charge_rate_intent=gentle`, **`goal_3pm_soc=85` but the solar-only
  `projected_3pm_soc=17`**, `kwh_needed_85=5.2`, solar actuals 0.2–0.7 kW, `forecast_accuracy` bouncing
  "poor(40%)"→"good(75%)". So the agent *knew* grid charging was essential and solar wouldn't bail it out —
  and was still trickling the cheapest energy of the day.

**Root cause (rule-ordering + pacing):** `solar_sponge_floor` (Rule 14) pre-empts the deadline maths and
charges *gently to a 50% floor*; Rule 33 defers the 5 kW autonomous slam to the point-of-no-return (~1pm).
So escalation lands at "the latest possible moment" — exactly what the user saw. Gentle-lead's two reasons
to pace — *a cheaper slot may come* and *leave headroom for incoming solar* — are **both void** when price
is flat-cheap and solar is unreliable, so the trickle had no upside and two costs (passes up the cheapest
kWh; cuts the deadline close, forcing a late 5 kW slam).

**User's fix (good — decouples RATE from TARGET):** don't wait; **charge HARD (autonomous ~5 kW) to a
MIDDLE target (~50%), not 85%**, then pace the rest. Safe because the receding-horizon re-decides every
30 min — "hard to 50% now" self-limits (max ~2.5 kWh/~18% SoC per cycle) and reverts the moment SoC hits
~50%, solar turns reliable, or a cheaper slot appears. The 50% cap **preserves solar headroom** (honoured
by the target, not by crippling the rate); `reserve=100` keeps autonomous **export-safe**. Day-profile
becomes hard-front-load-to-~50% → gentle-lead-to-85%, replacing all-gentle-then-late-slam.

**Written up as the Rule 37 proposal in `todo.md`** (gating conditions, precedence, kill-switch
`FRONTLOAD_CHEAP_FLOOR`, tests, open decisions). **Not implemented — proposal awaiting user sign-off**;
energy_rules.md Rule 37 to be written on implementation. Note this is the deterministic-layer twin of the LP
work above: here the *rule* layer under-charges via pacing, while the LP `mpc_hold`s via plan-execution —
same "front-load when flat-price + weak-solar" gap seen from both sides.

**Design evolved same session (user's 2nd insight) — the TARGET should be solar-*after-3pm*-aware +
seasonal, not a fixed 85%** (todo Rule 37 updated to two coupled parts: (A) front-load rate/timing, (B)
seasonal target). The fixed "85% + top-15% headroom for solar" ignores solar TIMING: in winter solar peaks
~1pm and is gone by ~4pm while the demand window starts at 3pm, so the reserved headroom is for solar
already finished — wasted capacity (cheap midday kWh not banked = imported at ~20¢ that evening). **Surgical
formula change:** `battery_grid_charge_target` should use `expected_solar_after_15:00` instead of
`net_solar_remaining` (the total over-credits morning/midday solar, which helps you REACH the target, not
fill headroom). Winter → target ≈ practical_max (~95); summer → lower + real headroom. Composes with (A):
the >80% charge-rate taper makes a high winter target unreachable by 3pm from a midday start, so
front-loading buys the time. Layer-2 follow-on: a monthly solar-after-3pm model in `build_models.py`
(winter-only data so far). Demand-charge floor stays separate + inviolable.

**Live confirmation the same afternoon (traced 12:00→14:00):** the day played out exactly as diagnosed —
trickled 5→48% to 1pm (gentle sponge), **slammed autonomous 5 kW at 13:30** (56%→71% by 14:00 = the
predicted late slam), then at **14:00 / 71% fired `peak_solar_will_cover` (reserve→5), STOPPING the cheap
grid charge** to let ~2.68 kWh of *declining* solar limp toward the 85% target. In the 0.92h left it could
have kept filling toward ~95–100% on cheap grid+solar, but capped at the season-blind 85%. **Control isn't
"broken"** (71% is already ample demand-charge cover; solar-cover is cost-logical *for an 85% target*) — it
is optimising to the wrong, too-low *winter* target. A clean live instance of Rule 37(B).

**Narrative bug (user-flagged, narrative-only):** the 14:00 LLM summary opened *"Battery has reached 71% SoC
… well above the 85% demand-window target"* — 71 < 85, and the very next clause says solar is needed *to
reach* 85%, so the sentence contradicts itself. Structured data + control were correct; pure LLM slip in the
free-text narrative (no control impact). **Same class as the open 2026-07-31 "narrate-the-wrong-number"
item** — fold a narrative-accuracy guard into that fix (e.g. give the LLM the SoC-vs-target comparison
pre-computed, or assert consistency before writing).

## 2026-08-08 (Rule 37 Phase 1 — wired into the control path + tested; COMMITTED SHIPPED-OFF)

Decisions locked with the user (floor 85 / ceil 95 / autonomous / peak-only / live-solar, Phase-1-first).
Built the seasonal two-tier deadline target and wired it in. **Kill-switch `SEASONAL_DEADLINE_TARGET`;
default-safe.**

- **Pure helpers** (`_corrected_solar_after_hour`, `_deadline_target_pct`) + constants `DEMAND_FLOOR_PCT=85`,
  `PRACTICAL_MAX_PCT=95`, `RULE37_TOPUP_PRICE_CEIL=15`, `_RULE37_TOPUP_OVERRIDABLE`.
- **State plumbing:** `get_current_state()` now computes `solar.forecast_after_deadline_kwh` (corrected
  Solcast energy after 15:00, from `get_solar_forecast()` × `model_params` correction).
- **`compute_decision_context`:** computes `deadline_target` (85–95); the peak gate runs up to it
  (`soc < deadline_target`); a post-verdict **opportunistic top-up** overrides the "floor met/covered/on
  track" HOLDs (`peak_target_met`/`peak_solar_will_cover`/`peak_on_track`) → gentle self_consumption charge
  toward the target, **only** when `is_peak`, not in demand window, cheap, and `soc < target`. Logs
  `solar_after_deadline_kwh` + `deadline_target_pct`.
- **Two-tier safety (the whole point):** the deadline ESCALATION stays keyed to the 85 floor — the
  demand-charge guarantee is byte-identical to today.

**Two correctness fixes made *during* implementation (both caught by reading the tree, not by the tests):**
1. **Summer-guard:** the override is gated `deadline_target > DEMAND_FLOOR_PCT`, so in summer (target ==
   floor) it never fires and solar is left to cover — without this it would grid-charge toward a floor solar
   was about to fill. 2. **Absent → floor:** unknown post-3pm solar (empty/absent forecast, or kill-switch
   off) returns the fixed floor 85, not an aggressive 95 — so a Solcast-detail outage degrades to today's
   proven behaviour, and every existing test (which doesn't set the field) is unchanged.

**Tests: +6 wiring cases (16 Rule 37 total), full suite 247 passed / 0 failed, zero regressions** (run in a
full-checkout copy). The `winter+cheap → peak_opportunistic_topup` case reproduces today's 2pm/71% cycle and
confirms the fix. **Committed SHIPPED-OFF as `c2aefb4` + pushed; Pi pulled and verified inert** (import OK,
`SEASONAL_DEADLINE_TARGET=False`, live read gave `forecast_after_deadline_kwh=0.18 kWh` / `deadline_target_pct=85`
— winter thesis confirmed with real data). **To enable: flip `SEASONAL_DEADLINE_TARGET` → True + push on a
MORNING** (full day of runway). Pending: the pre-deploy replay of the last ~8 days —
caveat: historical `forecast_after_deadline_kwh` wasn't logged, so a retrospective replay needs a winter≈0
assumption (or the new logging + wait for data); today's case is already unit-proven. **Deferred to deploy
session:** aligning the `goal_3pm_soc` record field + the HA `battery_grid_charge_target` sensor to the
seasonal target (display/deploy only; control already uses the new target).

## 2026-08-08 (morning-ea brief + seasonal observation: solar-headroom sink)

Routine morning brief (peak day; agent healthy, data logger 3,020 obs, models rebuilt overnight
`obs_days: 62`; det↔LP 59/65 = 91% last 2 days, 80.3% since the 07-22 restart — divergences all the
robust-MPC solar class, no bugs; SolarEdge ~1pm telemetry stall still recurring, cosmetic).

**Discussion — why the peak-day target is 85% not 100%, and a seasonal caveat (user observation, worth
recording):** Walked through the four reasons the daytime `goal_3pm_soc` is 85% rather than 100% — (1)
the 3–9pm window only needs ~4–6 kWh so 85% (~11.5 kWh) already carries large margin (08-07 passed at
83%); (2) the top ~15% is deliberately reserved as **free-solar headroom** so the agent doesn't pay grid
for what the afternoon sun gives free (and doesn't risk the 10am–3pm export-penalty by having to dump the
overflow); (3) the `self_consumption` charge rate collapses above 80% (live model_params: 1.67 kW <70%,
0.96 at 80%, 0.72 at 90%), making the last 15% the slowest/most deadline-expensive to buy; (4) 100%
parking ages the NMC cells. Also clarified the "flat at 6am" the user saw is the **intended overnight
ride-down** toward the 5% survival floor (recharge cheaply at the next Solar Sponge), not a missed target
— with the standing caveat that the overnight-strategy todo is still open for peak-day eves where the
cheap morning slot never arrives.

**User's seasonal observation (the reason for this entry):** reason (2) — top-15% reserved for solar
headroom — is sound **in winter**, where solar is currently running only ~40–47% of forecast so that
headroom rarely fills. **In summer it inverts:** abundant solar will fill the battery early and then keep
generating, so the reserved headroom is consumed quickly and the site has a *surplus-solar-sink* problem,
not a shortfall problem. The overflow then has nowhere to go but export — into the 10am–3pm export penalty
and/or a low/negative FIT. **Proposed direction:** in summer, lean on the **EV as the overflow sink** —
plug in more frequently so surplus solar charges the car (Eco+/solar-only) once the battery is near full,
rather than exporting at a penalty.

- **This partly exists already:** **Rule 19 (EV Case 6 — Negative FIT Solar Dump)** already switches the
  EV to Eco+ when FIT < 0¢ AND battery ≥ 85% AND EV < 100%, absorbing surplus solar that would otherwise
  export at a negative price. The user's observation **generalises** it: in summer the trigger for
  EV-as-sink should arguably be *battery-near-full + surplus solar* (or export approaching the penalty
  threshold), not only *negative FIT* — i.e. Rule 19 is the winter/negative-price special case of a
  broader summer overflow strategy.
- **Not acted on now** (it's winter — solar-shortfall is the live regime; forcing EV plug-in has an
  exogenous cost since the car must be available). Logged as a forward-looking item in `todo.md` to
  revisit as the peak solar season approaches (Nov onward — note Nov–Mar are also demand-charge months, so
  the demand-window strategy still applies alongside the surplus-sink one). Depends on knowing plug-in
  state, which is exactly the **EV journal block (todo ④)** — so ④ is a prerequisite for measuring how
  often summer surplus actually has nowhere to go.

## 2026-08-09 (morning brief + today's misstep → Rule 37 Phase 2 seasonal-timing design)

Routine morning brief (peak day, August; agent healthy at 81% SoC/autonomous by 2pm, well-placed for the
3–9pm window; data logger 3,081 obs / 63 obs-days; **nightly model retrain confirmed running** —
`model_params.built_at 2026-08-09`, closing the old "cron the rebuild" item; det↔LP 58/77 = 75.3% last 2
days, all divergences the benign robust-MPC winter-solar class, no bugs; SolarEdge ~1pm stall still
recurring, cosmetic). ② survival-floor ride-down **validated live**: SoC rode to 5% at 07:30 and recharged
at the cheap sponge with no morning spike.

**User flagged today as a miss and asked for an assessment. Traced the full decision + forecast history.**

**What happened:** cloudy day (solar ~0.5× forecast). SoC rode to 5% at 07:30, then the agent **held / slow-
charged (`wait_for_cheap_go_hard` at spread 0.0, then `peak_deadline_gentle_lead` self_consumption ~1.67 kW)
through the cheap flat morning**, creeping 5%→47% by 13:00, then was **forced into an autonomous 5 kW slam
(`peak_deadline_autonomous`) 47%→81% in the single hour 13:00–14:00** — landing the bulk of the day's grid
import in an **18–20¢ price window**. Morning grid had been a flat **13–14¢**.

**Key correction to the framing (important — changes the fix):** the 18–20¢ spike was **NOT in the price
forecast until ~12:00**. Reconstructed the forecast-evolution from `price_forecast_6h` on every cycle: right
through 11:30 every cycle forecast the 12:30–14:00 deadline slots at **13–14¢** (flat). The spike entered the
forecast only at 12:00 (12:30 slot → 18) and 12:30 (13:00 slot → 18), ~30–60 min before it hit. **So this
was a late Amber forecast revision, not a spike the agent could have predicted** — "charge earlier because
waiting will cost more" isn't supported by the curve it held.

**The real, self-inflicted miss (endorses the user's instinct, different mechanism):** a **front-load /
insurance gap**, = the already-queued **Rule 37 Phase 2 (front-load rate)**. On a peak day, from 5% SoC, with
a *confirmed flat-cheap* morning, the robust move is to **bank the energy early at the known price** rather
than defer for a sub-2¢ prospective saving (spread was 0.0 most of 08:00–10:00 — nothing to wait for) and
leave a large refill concentrated in the last 2 h, exposed to exactly this kind of late revision. The shadow
LP made the *same* under-charge call (`grid_charge_now_kw=0` at 09:00), trusting the same flat forecast —
textbook cause-(b). Cost of the miss ≈ **~30¢ today** (the ~5.5 kWh slammed at ~19¢ vs ~13.5¢ if front-
loaded); small in dollars but **systematic on every cloudy low-overnight-SoC peak day**.

**User's design insight (the substance of the session) — make the front-load TIMING seasonal, not clock-
fixed.** Yesterday's Rule 37 made the target *level* seasonal (deadline SoC from post-3pm solar); today the
user proposed the target *timing* be seasonal too: aim for X% by **peak-solar time**, computed as a **rolling
average** of the daily solar peak over a trailing window (their example: ±10 days) so it tracks the season
automatically, instead of a hardcoded "late morning." **Grounded it in the logged data** (`observations.
solar_actual_kw`, already logged every cycle — no new data needed):

- Rolling **21-day**: argmax peak-solar **13:17** (sd 0.75 h), solar-weighted **centroid 12:58** (sd 0.71 h).
- Last **7 days**: argmax 13:13, centroid 12:41.
- → Stable to ±0.7 h and visibly season-dragging. **Measured peak is ~1pm, not the user's eyeballed "noon"**
  (~40 min early on centroid) — matters for the offset below. Feasible to emit nightly from `build_models.py`
  exactly like the charge-rate / solar-correction tables.

**Three guardrails identified (a naive "X% by peak-solar" breaks on all three):**
1. **Target the level *before* the peak, not *at* it** → front-load deadline = `peak_solar_time − onset_offset`
   (~1–1.5 h). Aiming *at* the peak grid-charges right through the productive solar ramp, eating the very
   headroom you wanted for free solar. (This is roughly where the "noon" intuition was pointing.)
2. **Timing ≠ delivery** — peak-solar *time* says when solar peaks, not whether it shows up. Today (cloudy)
   the battery still needed grid past 1pm. So: peak-solar-time sets the **deadline by which insurance must be
   banked**; a **separate live solar-delivery check** (forecast-accuracy + on-track generation) decides
   whether grid-charging may *stop*. The front-load win holds regardless of cloud — the energy just gets
   bought earlier and more evenly, dodging late spikes.
3. **DST is a step-change** — Sydney DST (early Oct) jumps peak-solar *clock* time ~1 h overnight; a trailing
   clock-average smears across it for ~2 weeks right at the season boundary. Compute the centroid in
   **standard/solar time and convert**, or make the window DST-aware.
- Also: prefer the **solar-weighted centroid over the argmax** — argmax is thrown by cloudy days (07-30 →
  15:30 on a 0.9 kW washout; centroid barely moved).

**Unifying point:** one rolling `peak_solar_time` anchors **both** halves of the daytime shape — front-load
cheap grid *before* it, back off grid + leave headroom *after* it (yesterday's summer surplus-sink). Same
seasonal number, opposite sides. This is the "rule-set that naturally adjusts to the seasons" the user is
after.

**Outcome:** written up as the **Rule 37 Phase 2 design** in `todo.md` (three guardrails as explicit sub-
items) with today as its motivating case. **Spec only — no code, no config, no rule shipped.** Rule 37
Phase 1 remains inert (`SEASONAL_DEADLINE_TARGET=False`); enable it on a morning first (today's runway was
already gone by brief time), prove it live, *then* build Phase 2 on this seasonal-timing anchor.

---

## 2026-08-14 — Aug 13 incident analysis: Rule 37 + Rule 38 bugs causing over-charge and negative-FIT export

### Incident summary

Two issues from Aug 13 identified from the Amber dashboard:

1. **Rule 38 over-insurance (9pm)** — battery at 65% SoC, insurance fired and charged to 80% at 17–19¢.
2. **Rule 37 over-topup (11am–1pm)** — battery hit 100% at ~1pm, exported 2.84 kWh at negative FIT (−1¢).

### Root cause analysis — Rule 38 (overnight insurance)

The overnight drain projection used `home_load_kw` (the 30-min rolling average), which at 21:00 was
**0.92 kW** (evening cooking). Extrapolated over 13 hours to sponge:

```
projected_soc = 65 - (0.92 × 13 / 13.5 × 100) = 65 - 88.6 = -23.6%
```

Far below the 15% margin. Target: `min(65 + (15 - (-24)), 85) = 85%`. Charged 65→80% (2.0 kWh at 18¢ =
~36¢).

**Actual overnight drain** (measured from decisions.jsonl): from 23:00 (SoC=80, after insurance stopped) to
05:30 (SoC=52) = 28% in 6.5h = **0.54 kW** average. The 0.92 kW evening load was a transient cooking spike,
not a sustained overnight rate.

Load trace from Aug 13 evening:
| Time  | home_load_kw | SoC |
|-------|-------------|-----|
| 21:00 | 0.92        | 65  |
| 21:30 | 0.82        | 68  |
| 22:00 | 2.08        | 74  |
| 22:30 | 1.44        | 77  |
| 23:00 | 0.69        | 80  |
| 23:30 | 0.58        | 78  |

**Realistic projection from 65%** (using measured 0.635 kW full-overnight average): would arrive at ~4% by
10am — insurance IS justified, but the target should be ~78%, not 85%.

### Root cause analysis — Rule 37 (opportunistic topup)

`_RULE37_TOPUP_OVERRIDABLE` includes `peak_solar_will_cover`, so the opportunistic topup overrides the
solar-coverage hold. The topup checks only `soc < deadline_target` without accounting for concurrent solar
production.

Aug 13 timeline:
- 10:30: SoC=41%, solar=~1.5kW, `peak_solar_will_cover` hold. Topup overrides → grid charges at 1.67 kW.
- 11:00: SoC=60%, solar=~2.5kW. Both grid (1.67 kW) and solar (2.5 kW) charging simultaneously = ~4+ kW
  into battery.
- 12:30: SoC=81%, solar still producing. Agent keeps charging — `soc < 86` (deadline_target).
- 13:00: SoC=88%. Agent fires `peak_target_met` and stops grid. But battery already above 85%.
- 13:30–14:00: Solar alone pushes 88→100%.
- 14:00–15:00: Battery full, solar exports 2.84 kWh at **negative FIT** (−1¢). Paid to give energy away.

The Phase 2 front-load had a solar gate (`_grid_kwh_needed >= 1.0`, forecast-based), but Phase 1 lacked
one entirely — it trusted `soc < deadline_target` without considering that solar was actively filling the
gap.

### Fixes applied

**Rule 38 — load cap.** Added `OVERNIGHT_INSURANCE_LOAD_CAP_KW = 0.65` (measured overnight average).
Projection now uses `min(home_load_kw, 0.65)`. Effect on Aug 13:
- Projected SoC: 65 − (0.65 × 13 / 13.5 × 100) = **12.1%** (vs −23.6% before)
- Target: round(65 + (15 − 12.1)) = **68%** (vs 85% before)
- Would charge 65→68% (0.4 kWh at 18¢ = 7¢) instead of 65→80% (2.0 kWh = 36¢)

**Rule 37 — solar gate.** Added a live-solar-production gate to Phase 1. Computes whether current solar
output (net of home load), projected over remaining hours to the demand deadline, would reach the deadline
target: `soc + max(solar_now − home_load_kw, 0) × hours_to_deadline / 13.5 × 100 ≥ deadline_target`. If
so, the topup is suppressed. Uses actual inverter output (not forecast) — self-correcting per cycle.

Effect on Aug 13: at 11:00, `60 + (1.9 × 3.9 / 13.5 × 100) = 115%` ≥ 86% → topup suppressed. Solar alone
would have reached ~86% by 2pm without overshooting to 100%. Export reduced from 2.84 kWh to near zero.

### Files changed
- `agent/energy_agent.py` — both fixes in `compute_decision_context()`
- `energy_rules.md` — Rule 37 solar gate and Rule 38 load cap documented

### Observations for future write-up
- The overnight insurance concept is sound but the implementation assumed the instantaneous load was
  representative of the overnight period. The 30-min rolling average amplifies transient events (cooking,
  oven, EV) that don't persist overnight.
- The opportunistic topup treated the demand floor as a gap to fill without considering that solar was
  already closing the gap. The solar gate adds "awareness" of concurrent production — a step toward the
  battery understanding that two sources are filling the same bucket.
- Both bugs share a pattern: **rules that project over hours using instantaneous measurements**. The load
  cap is a simple fix; a proper solution would use a time-of-day load model (evening/overnight/morning
  segments with learned rates). The solar gate is simpler — it checks actual production, not a projection.

## 2026-08-17

### Billing dashboard extended to Jan 2024
`billing_data.py` HISTORICAL_BILLS expanded from 7 months (Jan–Jul 2026) to 31 months (Jan 2024–Jul 2026)
using the `bill_comparison_36months.csv` + Dec 2025 PDF. Six months include a $75 NSW Energy Bill Relief
rebate in bill_total not reflected in export_credit (solar-only). export_kwh=0 for months before May 2025
(data available in PDFs but not yet transcribed). Deployed and verified: `sensor.billing_monthly_data` now
has 32 months (including current-month API estimate).

### GENTLE_LEAD_MARGIN fix (Rule 33 refinement)
At 08:00, SoC=5% on a peak day, `fill_slow_85` (6.8h) was 0.1h under `hours_to_2_55` (6.9h) — so the
`peak_deadline_gentle_lead` condition (`fill_slow_85 >= hours_to_2_55`) failed by 6 minutes. The tree fell
through to `wait_for_cheap_go_hard` which held for a 9¢ Solar Sponge slot — gaining nothing since
gentle_lead fired at 08:30 anyway. Fix: `GENTLE_LEAD_MARGIN_H = 1.0` widens the gentle_lead trigger to
`fill_slow_85 >= hours_to_2_55 - 1.0h`. When slow fill is within 1h of the deadline, start gentle charging
instead of holding for a marginally cheaper slot.

### Structured notifications (replacing LLM narrative)
Replaced the LLM prose notification with a structured template built directly from `computed_context` /
`computed_verdict` fields. Format: Rule · SoC→target · deadline · price/fwd/spread · fill times · solar ·
action · one-line synthesis. Every value is the exact number the rule tree used. Eliminates:
- Hallucinated numbers (07:30 today: LLM said "dropping to 11¢" when `forward_min` was 10¢)
- LLM API cost on charge/low-SoC cycles (~$0.02/cycle)
- Wall-of-text prose that buried key facts

Kill-switch: `STRUCTURED_NOTIFICATIONS = False`. `_RULE_SYNTHESIS` dict maps 29 rules to one-line
explanations. Sample output:
```
Rule: peak_frontload_cheap
SoC 16→89% (9.31 kWh) | 5.52h to 14:55
Price 9.7¢ | fwd min 8.0¢ | spread 2.3¢
Fill: slow 5.9h / fast 1.94h
Solar: -0.01 kW now | 7.18 kWh left (corrected)
Action: charge to 89% via autonomous
-> Cheap price — front-loading to seasonal target at 5 kW
```

## 2026-08-20 — Dispatch simulator: demand vs FIT financial model (first pass)

**Data acquisition complete.** Refreshed all three datasets needed for the counterfactual model:
- Amber usage data: 1,074,336 rows, May 2020 – Aug 19 2026 (`amber_usage_data_complete.csv`)
- SolarEdge daily generation: 3,010 days, Sept 2017 – Aug 2026 (`solaredge_generation.csv`)
- SolarEdge 15-min generation: 63,168 intervals, Nov 2024 – Aug 2026 (`solaredge_generation_15min.csv`)

**Built `dispatch_simulator.py`** — battery dispatch model at 30-min resolution comparing five
strategies over the 8 months with overlapping data (Dec 2025 – Aug 2026):
- A: Actual (from billing), B: Demand-only, C: Export-optimised, D: Balanced, E: Oracle (TODO)

**Key finding: the demand-focused strategy is correct.**

| Strategy | Total Cost (8 months) | vs Actual |
|---|---|---|
| A: Actual | $836.53 | baseline |
| B: Demand-only | $833.25 | −$3.29 |
| C: Export-optimised | $973.70 | +$137.17 |
| D: Balanced | $851.84 | +$15.30 |

Demand charges dominate: ~$100/month in peak months ($13.56/kW × ~7.5 kW peak). Even the best
export month (Jan 2026) earned only $46 in FIT. Unprotected demand windows (Strategy C) push
peak to 12.5 kW, adding ~$68/month in charges that FIT can never recoup. The balanced strategy
barely exports in winter because the battery absorbs all surplus preparing for the demand window.

January 2026 (non-peak month) confirmed the agent already exports when there's no demand window
to protect — it earned $46 in FIT that month. The question was whether to sacrifice demand
protection for more FIT, and the answer is decisively no.

**Model limitations (noted for v2):**
- House load estimated from energy balance (import + solar − export), includes battery flows
- April 2026 dropped due to SolarEdge monitoring gap (6 days data only)
- Strategy E (oracle/LP) not yet implemented
- No seasonal load variation modelling (uses flat profile)
- Battery efficiency modelled at 90% flat (doesn't capture SoC-dependent rates)

**Important caveat (user):** the Dec 2025 – Feb 2026 demand spikes partly reflect the EV (Polestar 4)
arriving without demand-window awareness — the agent had no automation control yet, so the EV charged
freely during 3–9pm peaks. Now that both battery and EV (Zappi) are within the automation environment,
demand peaks should be structurally lower. This means the model's demand-savings advantage is overstated
for the historical period; the FIT question should be revisited quarterly as the system matures and
particularly once a full summer season with automation runs (Nov 2026 – Feb 2027).

**Data refresh script:** `Amber Electric Data/refresh_data.py` — appends new Amber + SolarEdge data to
the existing CSVs. Run quarterly before re-running `dispatch_simulator.py`.

**Billing dashboard fix:** `sensor.billing_monthly_data` was unavailable because `billing_data.py` hadn't
been run since the last HA restart. Ran it manually (43 months of data, Jan 2023 – Jul 2026, state $132.97).
Added daily cron: `15 2 * * * ... billing_data.py` on the Pi. Sensor is ephemeral (REST API push), so the
cron ensures it's recreated after HA restarts.

**④ EV journal fields — DONE.** Added `ev` block to `log_daily_energy.py` on the Pi:
- `plugged` (bool), `soc_start_pct`, `soc_end_pct` (Polestar 4 SoC)
- `charge_kwh` (integrated Zappi power_charging over the day — measures total energy into charger
  from all sources: solar, battery, grid)
- `charge_demand_window_kwh` (same but 3–9pm only — the metric that matters for demand)
- `modes_used` (Zappi charge modes used during the day: Eco/Eco+/Fast/Off)

Sensors: `sensor.polestar_7853_battery_charge_level`, `..._zappi_..._plug_status`,
`..._zappi_..._power_charging`, `..._zappi_..._charge_mode`. Tested on 2026-08-19: plugged=true,
50→86%, 70.4 kWh total, 0.0 kWh in demand window, modes [Eco, Eco+, Fast].

## 2026-08-21

### Rule 37 Phase 2 removed

Removed `peak_frontload_cheap` — the post-processing override that upgraded gentle charges to
autonomous 5 kW when grid price was "cheap" (below `forward_min + spread`). Problem: the cheapness
test compared grid (~10¢) vs evening peak (~20¢) but ignored free solar arriving in 1–2 hours.
On Aug 20, it charged the battery from 11% to 86% by 10:30am at 5 kW, displacing what would have
been free solar fill. Phase 1 (`SEASONAL_DEADLINE_TARGET`) remains — it sets the seasonal target.
Rule 33 (gentle-lead) is the correct approach: start at ~1.7 kW self_consumption, escalate only
at point-of-no-return. Documented in `energy_rules.md` Rule 37.

### Repository made public

Prepared the repo for public release on GitHub (`OriginalNomad/home-energy-agent`):

**PII redaction** — removed or moved to env vars:
- Hardcoded Amber site ID, Tessie site ID, lat/long → env vars in `energy_agent.py`, `billing_data.py`, `push_virtual_sensors.py`
- Location references ("Glebe, Sydney") removed from CONTEXT.md, energy_rules.md, app footer, agent prompts
- Network topology (IPs, MACs, device names) extracted from ARCHITECTURE.md → gitignored `NETWORK.md`
- `energypi.local` → `$PI_HOST` throughout; `deploy_ha_config.sh` now requires `PI_HOST` to be set
- Absolute paths (`/Users/simonmonk/...`) → relative paths in docker-compose.yml, configuration.yaml, agent/README.md
- Personal references removed from app/CONTEXT.md, app/docs/homeassistant-context.md
- Gitignored private operational files: `NETWORK.md`, `PI_MIGRATION.md`, `energy_log.md`, `todo.md`, `Screen Shots/`
- `.env.example` updated with new env var placeholders

**Documentation added:**
- `README.md` — project description, three-layer architecture, file tree, setup guide, adaptation guide
- `LICENSE` — MIT, copyright Simon Monk 2026

**Bearer token scrubbed from git history.** GitGuardian flagged a Tessie bearer token from early
commits where `configuration.yaml` had a hardcoded `Authorization` header. Scrubbed with
`git filter-repo --replace-text`. Force-pushed rewritten history. Pi clone reset to match:
`git fetch origin && git reset --hard origin/main`.

### Tariff research: Ausgrid EA974/75 vs EA025

Investigated EA974/75 (recommended by someone as an alternative to EA116). These are **trial
tariffs** with extreme dynamic pricing: base rate ~16¢/kWh but event windows can swing from
−55¢ (negative — get paid to consume) to +110¢/kWh. Events are notified day-ahead. Trial period
ends 30 Jun 2027; may not continue. EA025 is the real no-demand alternative: standard TOU with
peak 32.52¢/kWh, no demand charge. Added to `todo.md` for November analysis — by then we'll have
a full summer's data to model EA025 vs EA116 properly with `dispatch_simulator.py`.
