# Run 001-local-power — Local-first power generation
Pass: 1 (Survey & Pattern complete)      Status: active
Time budget: <optional>

## Starting friction (raw, as given)
Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally.

## Objective (current, one sentence, no tool named)
Deliver reliable, affordable, locally generated electricity directly where it is consumed—without waiting for new long-distance transmission—deployable globally at scale within five years.

## Friction & who has it (observed; label + source)
- Grid-connected utilities, developers, and large loads: >2,500 GW of generation, storage, and load stalled in global queues (*documented*, IEA Electricity 2026, `probes/p1-baseline-grid.md`).
- US project developers: 2,061 GW queued with median 61-month wait and 13% completion rate (*documented*, LBNL Queued Up 2026, `probes/p1-baseline-grid.md`).
- Global underserved populations: ~715–730M people still lack electricity, and universal access via grid extension slips past 2035 (*documented*, IEA WEO 2025 / Dec 2026, `probes/p1-baseline-grid.md`).
- Everyday households and businesses in weak-grid regions suffer outages and pay for noisy backup generators (*proposed*).

## Necessity vs convention
| needed (necessary) | assumed (convention) | label |
|---|---|---|
| Electricity at point of use when load needs it | Central plants + multi-year HV transmission lines | proposed |
| Local supply-demand balance across weather/peaks | Continental synchronous AC grid as sole balancer | proposed |
| Safe electrical isolation and fault protection | Multi-year utility export studies before generating locally | proposed |
| Global deployment inside 5 years | Bespoke civil engineering and scarce HV transformers | proposed |
| Financing & maintenance usable in any economy | Utility rate-base monopoly financing and dispatch | proposed |

## Baseline (old way: time / cost / effort / dependencies; label + source)
- New HV transmission takes 5–15 years (7+ years HV lines) vs 1–3 years for loads (*documented*, IEA Electricity 2026).
- Keeping pace requires 25M km new + 15M km upgraded lines in 10 years (~6,800 km/day) (*documented*, IEA WEO 2026).
- US median interconnection request to operation reached 61 months in 2025; 75% of 2000–2020 capacity withdrew (*documented*, LBNL Queued Up 2026).
- Depends on multi-jurisdiction permitting, right-of-way acquisition, utility studies, and HV substation gear (*proposed*).

## Patterns & mechanisms (pattern — source field — why relevant)
- One-way check valve — fluid/plumbing — lets local supply feed local load without backfeeding or triggering upstream grid studies.
- Cellular autonomy (ATP at point of use) — biology — generates and buffers energy inside small self-contained units instead of central transport.
- Batch/nomadic load shifting — computing & pastoralism — moves flexible demand to match local supply peaks instead of overbuilding wires for rare peaks.
- Local-area mesh pooling — computer networking — balances surplus across neighbors over short local links so traffic never hits congested backbones.
- Infrastructure symbiosis — industrial ecology — piggybacks local generation/storage onto already-built roofs, fleets, waste streams, and mass-manufacturing lines.

## Edges checked (overlooked resources, people, seams, byproducts)
- Idle mobility batteries (parked vehicles/two-wheelers) and existing mass-produced automotive/consumer-electronics factories.
- Existing thermal mass (water heaters, cold storage, buildings) as zero-battery energy storage.
- Renters, small shops, and informal settlements excluded from rooftop permitting and utility financing.
- Agricultural/municipal waste heat and biogas already co-located with rural and industrial loads.

## Candidates
| id | pattern | assumption challenged | what disappears / stacked functions | status | reason |
|---|---|---|---|---|---|
| C1 | Zero-export behind-the-meter local generation + buffering | Generating locally requires utility export permission and grid upgrades | Utility interconnection queue & HV transmission wait disappear | active | Pattern passes absurdity test; needs load-profile stress test |
| C2 | Plug-in cellular self-power for everyday loads (renter/small-user scale) | Local power requires licensed custom engineering, permits, and property ownership | Custom permitting, trenching, and homeowner gate disappear | active | High global accessibility; needs safety/legality & capacity stress test |
| C3 | Demand-follows-supply local thermal & batch load coupling | Local generation must mimic 24/7 firm grid power with huge batteries | Peak-sized wires and oversized chemical storage disappear | active | Deletes storage/wire overbuild; only covers shiftable loads alone |
| C4 | Neighborhood micro-mesh pooling across adjacent sites | Each site must balance alone or route surplus through utility substations | Upstream substation bottleneck & single-site overbuild disappear | active | Strong diversity gain; faces utility franchise/monopoly legal gate |
| C5 | Symbiotic piggyback on existing fleets, roofs, and waste streams | Local power needs brand-new dedicated supply chains and land | Dedicated land, new factories, and single-purpose battery capex disappear | active | Edge pattern; stacks mobility/waste with power; needs logistics check |

## Kills & parked (id — killed or parked — why — what it taught)
—

## Probes (probe — question — baseline — kill criterion — result — label — source)
- P1-obs — How slow is the transmission/interconnection baseline globally? — Assumed "slow" — N/A (observation) — 5–15 yr grid build, 61-mo US queue, >2,500 GW stalled, ~715–730M unserved — documented — `probes/p1-baseline-grid.md`

## Yield per pass
- P1: Defined transmission-free 5-year global objective, documented grid baseline (`probes/p1-baseline-grid.md`), and sketched 5 distinct candidate patterns (C1–C5).
- P2: —
- P3: —
- P4: —

## Whole-problem check (before stopping: each need in the starting friction — met / partly met / dropped — why)
—

## Open questions (max 5)
1. Which local-generation patterns legally bypass multi-year interconnection queues in major markets and developing regions?
2. Can plug-in/zero-export local generation scale to industrial/commercial loads or only residential/small loads?
3. What global manufacturing or component bottlenecks (inverters, cells, switchgear, transformers) constrain 5-year scale?
4. Where do utility franchise laws block neighbor-to-neighbor sharing (C4)?
5. How do seasonal/weather lulls (winter, monsoon) get covered without central transmission or expensive diesel?

## Content moments (pass — moment — type — label)
- P1 — World needs 6,800 km of new power lines every day for 10 years, yet HV lines take 7+ years to build — stat/hook — documented (IEA WEO 2026 / Electricity 2026)
- P1 — Only 13% of US grid-queued capacity (2000–2020) ever got built; median wait hit 61 months — stat/hook — documented (LBNL Queued Up 2026)

## Next (next pass + its one goal)
Pass 2 (Stress & Stack): attack C1–C5 against global 5-year reality, stack winning mechanisms, kill weak standalone patterns, and design 1–2 falsifiable desk probes with kill criteria.

<!-- Labels: documented (source named) / firsthand / proposed / desk-tested / field-tested. -->
<!-- Ledger budget: ~150 lines and ~1,200 words; one short sentence per bullet, one short clause per cell; details go to probes/. Never delete kills. The pass log stays outside this file. -->
