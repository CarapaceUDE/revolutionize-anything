# Run 001-local-power — Local-first power generation
Pass: 3 (Probe & Yield complete)      Status: active
Time budget: <optional>

## Starting friction (raw, as given)
Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally.

## Objective (current, one sentence, no tool named)
Deliver reliable, affordable, locally generated electricity directly where it is consumed—without waiting for new long-distance transmission—deployable globally at scale within five years.

## Friction & who has it (observed; label + source)
- Utilities & large loads: >2,500 GW stalled in global queues (*documented*, IEA Electricity 2026, `probes/p1-baseline-grid.md`).
- US developers: 2,061 GW queued, 61-month median wait, 13% completion (*documented*, LBNL Queued Up 2026, `probes/p1-baseline-grid.md`).
- Underserved regions: ~715–730M lack electricity; grid access slips past 2035 (*documented*, IEA WEO 2025/2026, `probes/p1-baseline-grid.md`).
- Weak-grid firms/homes pay $0.45–$0.50/kWh for diesel backup vs $0.08–$0.09/kWh on-site solar (*documented*, Barouk Energy Dec 2026, `probes/p3-b-supply-cost-bottlenecks.md`).

## Necessity vs convention
| needed (necessary) | assumed (convention) | label |
|---|---|---|
| Point-of-use power when load needs it | Central plants + multi-year HV transmission | proposed |
| Daily supply-demand balance + lull backstop | Continental synchronous grid as sole balancer | proposed |
| Safe fault isolation at meter/panel | Multi-year utility export studies before generating | desk-tested |
| Global deployment inside 5 years | New MV/HV substations and 128–160 wk transformers | desk-tested |
| Broad access across rich & developing markets | Homeowner deeds, custom EPC, utility rate-base | proposed |

## Baseline (old way: time / cost / effort / dependencies; label + source)
- New HV transmission takes 5–15 yrs (7+ yr HV lines); world needs 25M km new lines in 10 yrs (~6,800 km/day) (*documented*, IEA 2026).
- US median interconnection wait hit 61 months; 75% of 2000–2020 capacity withdrew (*documented*, LBNL 2026).
- Power/step-up transformers take 128–160+ weeks; distribution transformers 1–2+ yrs; MV data-center gear 18–36 mo (*documented*, WoodMac/DOE 2025–2026, `probes/p3-b-supply-cost-bottlenecks.md`).
- Weak-grid diesel costs $0.45–$0.50/kWh; US/EU retail grid $0.13–$0.35/kWh (*documented*, `probes/p3-b-supply-cost-bottlenecks.md`).

## Patterns & mechanisms (pattern — source field — why relevant)
- One-way check valve — plumbing — feeds local load without backfeeding or triggering export studies.
- Cellular autonomy — biology — self-contained LV generation+buffer units behind existing transformers.
- Batch/nomadic load shifting — computing — shifts flexible thermal/batch loads into daily solar peaks.
- Infrastructure symbiosis — industrial ecology — rides >200% global PV/LFP capacity, existing roofs, and retail channels.

## Edges checked (overlooked resources, people, seams, byproducts)
- Renters, apartments, and informal shops excluded from rooftop deeds, permits, and utility financing.
- Existing building service transformers (already installed) as the boundary to avoid 128–160 wk transformer queues.
- Existing thermal mass (water heaters, cold storage, HVAC) as zero-battery local buffers.

## Candidates
| id | pattern | assumption challenged | what disappears / stacked functions | status | reason |
|---|---|---|---|---|---|
| S1-LV | Revised Zero-Export LV Power-Block (10–250 kW behind existing ≤480V building transformer): PV + daily-cycled LFP + UL 1741 PCS/32R or non-parallel transfer switch + thermal load controller; existing grid trickle or small fuel unit covers seasonal lulls | Local C&I/building power needs MV substations, export queues, or multi-day batteries | HV transmission, 61-mo queues, 128–160 wk transformers, and idle lull batteries disappear; stacks generation + check-valve + load shifting | active (revised) | Desk-tested P3-A/B: 0–20 day review, $0.107/kWh solar+LFP; LV pivot deletes transformer bottleneck; needs P4 check on LV share & soft costs |
| S2 | Plug-in Appliance-Grade Self-Power Kit (800–1,920W UL 3700 / balcony PV+LFP + UPS pass-through) for renters, apartments, weak-grid shops | Local power requires property deeds, licensed electricians, and utility permits | Homeowner gate, electrician bottleneck, permitting, and separate UPS disappear; stacks generation + outage UPS + retail channel | active (confirmed) | Desk-tested P3-A: legal in Germany (800VA) & 10 US states (1,200–1,920W, UL 3700); capped wattage confirms two-tier pairing with S1-LV |

## Kills & parked (id — killed or parked — why — what it taught)
- C4 (Neighborhood micro-mesh) — killed (P2) — crossing property lines hits utility franchise monopoly laws — stay behind the meter.
- C3 (Standalone load shifting) — killed standalone (P2) — generates zero power — fold into S1/S2.
- C5 (Standalone V2X/biogas) — parked (P2) — excludes non-EV majority; patchy — keep as local add-ons.
- S1-MV (Multi-MW medium-voltage Power-Block) — killed (P3) — hits 128–160 wk power transformer & 18–36 mo MV switchgear wall (`probes/p3-b-supply-cost-bottlenecks.md`) — stay ≤480V behind existing building transformers.

## Probes (probe — question — baseline — kill criterion — result — label — source)
- P1-obs — Transmission/queue baseline? — Assumed slow — N/A — 5–15 yr grid, 61-mo US queue, >2,500 GW stalled, ~715–730M unserved — documented — `probes/p1-baseline-grid.md`
- P3-A — Do zero-export (S1) & plug-in (S2) bypass multi-yr queues in US/EU/Global South? — 5–15 yr / 61-mo queue — Kill S1 if >12-mo study in >2 regions; kill S2 if banned in EU & US — S1: 0–20 bus. days (NY/MN/PG&E/Pakistan); S2: legal Germany 800VA + 10 US states 1,200–1,920W (UL 3700) — desk-tested (opened) — `probes/p3-a-regulatory-bypass.md`
- P3-B — Can 2026 PV/LFP capacity, costs & gear deliver S1/S2 in <5 yrs at parity? — $0.13–0.35 grid; $0.45–0.50 diesel — Kill if <1 TW/yr cap, >50% over parity, or >24-mo gear wait — >200% factory cap; LFP $88/kWh ($145 NA), solar+LFP $0.107/kWh; **BUT** power/GSU transformers 128–160 wk & halving cycles doubles LCOS — desk-tested (opened) — `probes/p3-b-supply-cost-bottlenecks.md`

## Yield per pass
- P1: Defined 5-yr global objective, documented grid baseline (`probes/p1-baseline-grid.md`), sketched C1–C5.
- P2: Killed C4 & standalone C3; parked C5; stacked into S1 & S2; set probes P3-A/B.
- P3: Desk-tested P3-A & P3-B (opened sources); confirmed S2; killed multi-MW MV version of S1 (128–160 wk transformer wall) and pivoted to LV-only S1-LV behind existing transformers + daily-cycling LFP with lull backstop.
- P4: —

## Whole-problem check (before stopping: each need in the starting friction — met / partly met / dropped — why)
— (Pending Pass 4 refinement check)

## Open questions (max 5)
1. What share of global electricity demand sits at LV building/C&I scale (S1-LV + S2) vs heavy MV/HV industrial & data-center loads?
2. Do US/EU installation soft costs (labor, permitting) or North American battery tariffs ($145 vs $88/kWh) break S1-LV parity without policy reform?
3. Are LV panelboards, transfer switches, and hybrid inverters free of the 44–160 wk MV/HV equipment bottleneck?
4. How do ultra-low-income off-grid households finance S2 without utility rate-base capital?

## Content moments (pass — moment — type — label)
- P1 — World needs 6,800 km of new power lines every day for 10 years, yet HV lines take 7+ years — stat/hook — documented (IEA 2026)
- P1 — Only 13% of US grid-queued capacity (2000–2020) got built; median wait hit 61 months — stat/hook — documented (LBNL 2026)
- P3 — Power transformers now take 128–160+ weeks; staying ≤480V behind existing building transformers deletes the 3-year hardware wall — insight — desk-tested (WoodMac/DOE 2026)
- P3 — 10 US states legalized plug-in balcony solar (1,200–1,920W) in 2025–2026 with UL 3700 — trend — documented (2026 trackers)

## Next (next pass + its one goal)
Pass 4 (Refine): run one small desk probe (P4-A) testing S1-LV's real addressable demand share (buildings vs heavy industry), LV soft-cost/equipment bottlenecks, and financing/tariff gaps; record Whole-problem check and converge to handoff.

<!-- Labels: documented (source named) / firsthand / proposed / desk-tested / field-tested. -->
<!-- Ledger budget: ~150 lines and ~1,200 words; one short sentence per bullet, one short clause per cell; details go to probes/. Never delete kills. The pass log stays outside this file. -->
