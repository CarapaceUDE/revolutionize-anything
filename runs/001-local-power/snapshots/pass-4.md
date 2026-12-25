# Run 001-local-power — Local-first power generation
Pass: 4 (Refine complete — Converged)      Status: converged (ready for handoff)
Time budget: <optional>

## Starting friction (raw, as given)
Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally.

## Objective (current, one sentence, no tool named)
Deliver reliable, affordable, locally generated electricity directly where consumed—without waiting for new long-distance transmission—deployable globally within five years.

## Friction & who has it (observed; label + source)
- Grid queues: >2,500 GW stalled globally (*documented*, IEA 2026, `probes/p1-baseline-grid.md`).
- US projects: 2,061 GW queued, 61-mo median wait, 13% built (*documented*, LBNL 2026, `probes/p1-baseline-grid.md`).
- Unserved: ~715–730M lack electricity; grid access slips past 2035 (*documented*, IEA 2025/2026, `probes/p1-baseline-grid.md`).
- Weak grids: diesel costs $0.45–$0.50/kWh vs $0.08–$0.09/kWh solar (*documented*, `probes/p3-b-supply-cost-bottlenecks.md`).

## Necessity vs convention
| needed (necessary) | assumed (convention) | label |
|---|---|---|
| Point-of-use power on demand | Central plants + HV transmission | proposed |
| Daily balance + lull backstop | Continental grid as sole balancer | desk-tested |
| Safe isolation at meter/panel | Multi-year utility export studies | desk-tested |
| Global deployment in <5 yrs | New MV/HV substations & transformers | desk-tested |
| Broad global accessibility | Deeds, bespoke EPC, 3x soft costs | desk-tested |

## Baseline (old way: time / cost / effort / dependencies; label + source)
- HV lines take 5–15 yrs (7+ yr HV); world needs 25M km in 10 yrs (~6,800 km/day) (*documented*, IEA 2026).
- US queue wait: 61 mo median; 75% withdrew (*documented*, LBNL 2026).
- Power/GSU transformers: 128–160+ wk; distribution: 1–2+ yr; MV data-center gear: 18–36 mo (*documented*, WoodMac/DOE 2026).
- Costs: diesel $0.45–$0.50/kWh; US/EU retail $0.13–$0.35/kWh; US home solar $2.53–$3.60/W vs Australia $0.82/W (*documented*, `probes/p4-a-lv-share-softcosts.md`).

## Patterns & mechanisms (pattern — source field — why relevant)
- One-way check valve — plumbing — feeds local load without export studies.
- Cellular autonomy — biology — modular ≤480V/≤1,200A blocks behind existing transformers.
- Batch load shifting — computing — moves thermal/batch loads into solar peaks.
- Infrastructure symbiosis — industrial ecology — rides >200% global PV/LFP capacity & retail channels.

## Edges checked (overlooked resources, people, seams, byproducts)
- Renters, apartments, and informal shops excluded from deeds, permits, and utility finance.
- Existing building service transformers as boundary avoiding 128–160 wk transformer queues.
- Existing thermal mass (water heaters, cold storage, HVAC) as zero-battery buffers.

## Candidates
| id | pattern | assumption challenged | what disappears / stacked functions | status | reason |
|---|---|---|---|---|---|
| S1-LV | Zero-Export LV Power-Block (10–250 kW, ≤480V/≤1,200A behind existing transformer): packaged PV + daily-cycled LFP + UL 1741 PCS/32R or transfer switch + thermal load controller; grid trickle/small fuel covers seasonal lulls | C&I/building power needs MV substations, export queues, or multi-day batteries | HV lines, 61-mo queues, 128–160 wk transformers, idle lull batteries disappear; stacks generation + check-valve + load shifting | survivor (desk-tested) | 0–20 day review, 14–19 wk LV panelboards, $0.107/kWh solar+LFP, >50% global demand in buildings |
| S2 | Plug-in Appliance Self-Power Kit (800–1,920W UL 3700 / balcony PV+LFP + UPS pass-through) for renters, apartments, weak-grid shops | Local power requires deeds, electricians, and utility permits | Homeowner gate, electrician bottleneck, 3x soft costs, separate UPS disappear; stacks generation + UPS + retail | survivor (desk-tested) | Legal Germany (800VA) & 10 US states (1,200–1,920W, UL 3700); deletes soft costs; pairs with S1-LV |

## Kills & parked (id — killed or parked — why — what it taught)
- C4 (Neighborhood mesh) — killed (P2) — property-line wires hit utility monopoly laws — stay behind meter.
- C3 (Standalone load shift) — killed standalone (P2) — generates zero power — fold into S1-LV/S2.
- C5 (Standalone V2X/biogas) — parked (P2) — excludes non-EV majority; patchy — keep as local add-ons.
- S1-MV (Multi-MW MV block) — killed (P3) — hits 128–160 wk transformer & 18–36 mo MV gear wall — stay ≤480V/≤1,200A behind existing transformers.

## Probes (probe — question — baseline — kill criterion — result — label — source)
- P1-obs — Transmission/queue baseline? — Assumed slow — N/A — 5–15 yr grid, 61-mo queue, >2,500 GW stalled, ~715–730M unserved — documented — `probes/p1-baseline-grid.md`
- P3-A — Do S1 & S2 bypass multi-yr queues? — 61-mo queue — Kill S1 if >12-mo study in >2 regions; kill S2 if banned in EU & US — S1: 0–20 bus. days (NY/MN/PG&E/Pakistan); S2: legal Germany 800VA + 10 US states 1,200–1,920W (UL 3700) — desk-tested (opened) — `probes/p3-a-regulatory-bypass.md`
- P3-B — Can 2026 PV/LFP & gear hit parity in <5 yrs? — $0.13–0.35 grid; $0.45–0.50 diesel — Kill if <1 TW cap, >50% over parity, or >24-mo gear — >200% cap; LFP $88/kWh ($145 NA), solar+LFP $0.107/kWh; **killed MV** (128–160 wk transformers); halving cycles doubles LCOS — desk-tested (opened) — `probes/p3-b-supply-cost-bottlenecks.md`
- P4-A — Do LV buildings cover >40% demand & avoid gear/soft-cost walls? — >40% share; <18-mo LV gear — Downgrade if <40% or >18-mo LV gear — Buildings >50% global electricity; LV panelboards 14–19 wk (>1,200A ~50 wk); US soft costs 3x Australia ($2.53–3.60 vs $0.82/W) — desk-tested (opened) — `probes/p4-a-lv-share-softcosts.md`

## Yield per pass
- P1: Defined 5-yr global objective, documented grid baseline (`probes/p1-baseline-grid.md`), sketched C1–C5.
- P2: Killed C4 & standalone C3; parked C5; stacked into S1 & S2; set probes P3-A/B.
- P3: Desk-tested P3-A/B; confirmed S2; killed S1-MV (128–160 wk transformers); pivoted to S1-LV + daily-cycling LFP.
- P4: Desk-tested P4-A; confirmed >50% building share & 14–19 wk LV panelboards; capped S1-LV ≤1,200A; ran Whole-problem check; converged.

## Whole-problem check (before stopping: each need in the starting friction — met / partly met / dropped — why)
- Bypass transmission bottleneck — **met** — S1-LV & S2 stay behind existing transformers/outlets, deleting HV lines, 61-mo queues, 128–160 wk transformers.
- Local-first generation — **met** — generates & daily-buffers at point of use across >50% of global electricity demand (buildings).
- Within 5 years — **met** — >200% global PV/LFP capacity, 14–19 wk LV panelboards, enacted zero-export & UL 3700 rules.
- Global scale (rich + developing) — **partly met** — beats diesel ($0.107 vs $0.45–0.50/kWh) & retail grids, but US tariffs ($145/kWh LFP), 3x soft costs, and PAYGo financing for ~715M unserved remain constraints.
- All loads & seasons (24/7 industry + lulls) — **partly met** — multi-day seasonal lulls need existing grid trickle or small local fuel/biogas backup; heavy >1 MW MV/HV industry only helped indirectly via freed headroom.

## Open questions (max 5)
1. How to cut US S1-LV soft costs from $2.53–$3.60/W toward Australia's $0.82/W via pre-wiring & instant permitting?
2. Which remaining US states and Global South bodies will adopt UL 3700 / IEC plug-in standards in 2027–2028?
3. What PAYGo/appliance-lease model unlocks S2 for ~715M unserved without upfront cash?
4. What is the lowest-cost clean fuel/thermal backstop for 5–15% seasonal lulls where no grid trickle exists?

## Content moments (pass — moment — type — label)
- P1 — World needs 6,800 km of new power lines every day for 10 years, yet HV lines take 7+ years — stat/hook — documented (IEA 2026)
- P1 — Only 13% of US queued capacity (2000–2020) got built; median wait hit 61 months — stat/hook — documented (LBNL 2026)
- P3 — Power transformers take 128–160+ wk; staying ≤480V/≤1,200A behind existing transformers shrinks gear wait to 14–19 wk — insight — desk-tested (WoodMac/Schneider 2026)
- P3 — 10 US states legalized plug-in balcony solar (1,200–1,920W) in 2025–2026 with UL 3700 — trend — documented (2026 trackers)
- P4 — US rooftop solar costs 3x Australia ($2.53–3.60 vs $0.82/W) from soft costs, not hardware — stat/hook — documented (BU/IEA 2025, LBNL 2026)

## Next (next pass + its one goal)
Handoff: package S1-LV + S2 into `handoff.md` and `content.md` using `prompts/handoff.md`.

<!-- Labels: documented (source named) / firsthand / proposed / desk-tested / field-tested. -->
<!-- Ledger budget: ~150 lines and ~1,200 words; one short sentence per bullet, one short clause per cell; details go to probes/. Never delete kills. The pass log stays outside this file. -->
