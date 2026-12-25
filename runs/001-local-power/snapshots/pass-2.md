# Run 001-local-power — Local-first power generation
Pass: 2 (Stress & Stack complete)      Status: active
Time budget: <optional>

## Starting friction (raw, as given)
Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally.

## Objective (current, one sentence, no tool named)
Deliver reliable, affordable, locally generated electricity directly where it is consumed—without waiting for new long-distance transmission—deployable globally at scale within five years.

## Friction & who has it (observed; label + source)
- Grid-connected utilities, developers, and large loads: >2,500 GW stalled in global queues (*documented*, IEA Electricity 2026, `probes/p1-baseline-grid.md`).
- US project developers: 2,061 GW queued, 61-month median wait, 13% completion rate (*documented*, LBNL Queued Up 2026, `probes/p1-baseline-grid.md`).
- Underserved regions: ~715–730M lack electricity; grid-extension universal access slips past 2035 (*documented*, IEA WEO 2025 / Dec 2026, `probes/p1-baseline-grid.md`).
- Weak-grid homes and businesses suffer outages and pay for noisy backup generators (*proposed*).

## Necessity vs convention
| needed (necessary) | assumed (convention) | label |
|---|---|---|
| Electricity at point of use when load needs it | Central plants + multi-year HV transmission lines | proposed |
| Local supply-demand balance across weather/peaks | Continental synchronous AC grid as sole balancer | proposed |
| Safe electrical isolation and fault protection | Multi-year utility export studies before generating locally | proposed |
| Global deployment inside 5 years | Bespoke civil engineering and scarce HV transformers | proposed |
| Financing & maintenance usable in any economy | Utility rate-base monopoly financing and dispatch | proposed |

## Baseline (old way: time / cost / effort / dependencies; label + source)
- New HV transmission takes 5–15 years (7+ yr HV lines) vs 1–3 yr for loads (*documented*, IEA Electricity 2026).
- Keeping pace needs 25M km new + 15M km upgraded lines in 10 years (~6,800 km/day) (*documented*, IEA WEO 2026).
- US median interconnection wait hit 61 months in 2025; 75% of 2000–2020 capacity withdrew (*documented*, LBNL Queued Up 2026).
- Depends on multi-jurisdiction permitting, right-of-way, utility studies, and HV substation gear (*proposed*).

## Patterns & mechanisms (pattern — source field — why relevant)
- One-way check valve — plumbing — feeds local load without backfeeding or triggering upstream grid studies.
- Cellular autonomy — biology — generates and buffers energy inside self-contained units at point of use.
- Batch/nomadic load shifting — computing — shifts flexible thermal/batch loads into local supply peaks.
- Infrastructure symbiosis — industrial ecology — rides existing EV/solar factories, roofs, and retail channels.

## Edges checked (overlooked resources, people, seams, byproducts)
- Renters, apartments, and informal shops excluded from rooftop deeds, permits, and utility financing.
- Existing thermal mass (water heaters, cold storage, HVAC) as zero-battery local energy buffers.
- Commodity EV-scale LFP battery and PV factories already built at global scale.
- Parked EV fleets and local biogas/waste heat (parked as optional add-ons, not universal core).

## Candidates
| id | pattern | assumption challenged | what disappears / stacked functions | status | reason |
|---|---|---|---|---|---|
| S1 | Zero-export modular "Power-Block" (C1+C3+C5): packaged PV+LFP+non-export relay+thermal/batch load controller (C&I, clinics, campuses, homes) | Local power needs utility export studies, bespoke engineering, and 24/7 oversized batteries | Transmission wait, export queues, custom civil work disappear; stacks generation + check-valve + load shifting | active (probe) | Passes absurdity & gates; covers heavy/commercial loads; needs legal & cost probe |
| S2 | Plug-in appliance-grade self-power kit (C2+C3+C5): socket/DC-coupled PV+LFP unit with built-in UPS pass-through for renters & weak-grid users | Local power requires property ownership, licensed electricians, and utility permits | Homeowner gate, electrician bottleneck, separate UPS/diesel disappear; stacks generation + outage UPS + retail distribution | active (probe) | High global accessibility for excluded edge; needs legality & capacity-ceiling probe |

## Kills & parked (id — killed or parked — why — what it taught)
- C4 (Neighborhood micro-mesh) — killed — crossing property lines hits utility franchise/monopoly laws across rich grids, blocking <5-yr scale — stay behind the meter to avoid multi-year legislative fights.
- C3 (Standalone demand-follows-supply) — killed standalone — shifts load but generates zero power; cannot serve critical loads alone — fold into S1/S2 as a battery-shrinking stack.
- C5 (Standalone V2X fleets / biogas) — parked — excludes non-EV global majority; biogas is patchy and maintenance-heavy — extract commodity EV-battery/PV supply chain into S1/S2; keep biogas/V2X as local add-ons.
- C1 & C2 (Unstacked) — superseded — C1 alone excludes renters/small users; C2 alone misses C&I/industrial scale — stacked into complementary two-tier architecture (S1 + S2).

## Probes (probe — question — baseline — kill criterion — result — label — source)
- P1-obs — How slow is transmission/interconnection globally? — Assumed "slow" — N/A — 5–15 yr grid build, 61-mo US queue, >2,500 GW stalled, ~715–730M unserved — documented — `probes/p1-baseline-grid.md`
- P3-A — Do zero-export BTM (S1) and plug-in kits (S2) legally bypass multi-year queues in US, EU, and Global South? — 5–15 yr grid / 61-mo US queue — Kill S1 if >12-mo study in >2 of 3 regions; kill S2 if banned in both EU and US with no pathway — pending — proposed
- P3-B — Can 2025–2026 global PV/LFP capacity, costs, and switchgear deliver S1/S2 in <5 yrs at parity, and how bad are weather lulls? — $0.12–0.35/kWh grid; $0.30–0.60/kWh diesel; 5–15 yr grid — Kill if hard <1 TW/yr bottleneck, >50% over parity, or >24-mo switchgear wait — pending — proposed

## Yield per pass
- P1: Defined transmission-free 5-yr global objective, documented grid baseline (`probes/p1-baseline-grid.md`), sketched C1–C5.
- P2: Killed C4 (franchise gate) and standalone C3; parked standalone C5; stacked into S1 (Zero-export Power-Block) and S2 (Plug-in Self-Power Kit); defined falsifiable probes P3-A and P3-B.
- P3: —
- P4: —

## Whole-problem check (before stopping: each need in the starting friction — met / partly met / dropped — why)
—

## Open questions (max 5)
1. Which jurisdictions fast-track zero-export BTM systems (S1) vs still imposing multi-month utility studies?
2. Where are plug-in socket solar+battery kits (S2) legal today (EU, US states, Global South), and what wattage caps apply?
3. What are real 2025/2026 global PV, LFP battery, and inverter manufacturing capacities and installed costs?
4. Do medium-voltage switchgear or transformer lead times still bottleneck larger S1 commercial/industrial deployments?
5. How should multi-day winter/monsoon lulls and heavy 24/7 industrial loads be handled without central transmission?

## Content moments (pass — moment — type — label)
- P1 — World needs 6,800 km of new power lines every day for 10 years, yet HV lines take 7+ years to build — stat/hook — documented (IEA WEO 2026 / Electricity 2026)
- P1 — Only 13% of US grid-queued capacity (2000–2020) ever got built; median wait hit 61 months — stat/hook — documented (LBNL Queued Up 2026)
- P2 — Crossing one property line with a power wire triggers 100-year-old utility monopoly laws; staying behind the meter deletes the legal bottleneck — reframing — proposed

## Next (next pass + its one goal)
Pass 3 (Probe & Yield): run desk probes P3-A (zero-export & plug-in legality/speed) and P3-B (2025–2026 PV/LFP capacity, costs, switchgear lead times, lull handling) against real opened sources and revise or kill S1/S2.

<!-- Labels: documented (source named) / firsthand / proposed / desk-tested / field-tested. -->
<!-- Ledger budget: ~150 lines and ~1,200 words; one short sentence per bullet, one short clause per cell; details go to probes/. Never delete kills. The pass log stays outside this file. -->
