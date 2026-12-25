# Handoff — Local-first power generation
Status: converged   Passes run: 4   Evidence level: desk-tested

## Starting friction
Power grid transmission lines cannot keep up, and we need a local-first solution for power generation within 5 years globally.

## Real objective
Deliver reliable, affordable, locally generated electricity directly where consumed—without waiting for new long-distance transmission—deployable globally within five years.

## Whole-problem check
- **Bypass transmission bottleneck** — **met** — Both surviving tiers stay behind existing building transformers or wall outlets, deleting new HV lines, 61-month interconnection queues, and 128–160+ week power transformer waits (*desk-tested*, `probes/p3-a-regulatory-bypass.md`, `probes/p3-b-supply-cost-bottlenecks.md`).
- **Local-first power generation** — **met** — Generates and daily-buffers electricity directly at the point of use across buildings, which account for >50% of global final electricity demand (*documented*, IEA, `probes/p4-a-lv-share-softcosts.md`).
- **Deployable within 5 years** — **met** — Global clean-tech manufacturing already exceeds 200% of demand, LV panelboards ship in 14–19 weeks, and zero-export / plug-in legal pathways are already enacted in major markets (*desk-tested*, `probes/p3-a-regulatory-bypass.md`, `probes/p3-b-supply-cost-bottlenecks.md`, `probes/p4-a-lv-share-softcosts.md`).
- **Global scale (rich + developing)** — **partly met** — Daily-cycled solar+LFP ($0.107/kWh) beats weak-grid diesel ($0.45–$0.50/kWh) and retail grids ($0.13–$0.35/kWh), but North American battery tariffs ($145/kWh vs $88/kWh China), 3x US solar soft costs ($2.53–$3.60/W vs $0.82/W Australia), and upfront-cash financing gaps for ~715M unserved people remain real constraints (*desk-tested*, `probes/p3-b-supply-cost-bottlenecks.md`, `probes/p4-a-lv-share-softcosts.md`).
- **All loads & seasons (24/7 heavy industry + winter/monsoon lulls)** — **partly met** — Halving battery cycling doubles storage LCOS, so multi-day winter/monsoon lulls still require existing grid trickle or a small local fuel/biogas backstop; heavy >1 MW MV/HV industrial plants are only helped indirectly via freed transmission headroom (*desk-tested*, `probes/p3-b-supply-cost-bottlenecks.md`).

## The old way (baseline)
- **Transmission buildout time:** 5–15 years (7+ years for new HV lines) vs 1–3 years for loads; keeping pace requires 25M km of new lines + 15M km upgraded over 10 years (~6,800 km/day) (*documented*, IEA Electricity 2026 & WEO 2026, `probes/p1-baseline-grid.md`).
- **Interconnection queues:** >2,500 GW stalled globally; 2,061 GW queued in the US with a 61-month median wait (up from 22 months in 2008) and only 13% capacity completion for 2000–2020 requests (75% withdrawn) (*documented*, IEA 2026 & LBNL Queued Up 2026, `probes/p1-baseline-grid.md`).
- **Transformer & MV gear bottlenecks:** Generator step-up transformers >160 weeks (Q1 2026); power transformers 128 weeks (+77% price since 2019, 30% supply deficit); HV breakers 125 weeks; distribution transformers 1–2+ years; MV data-center electrical gear 18–36 months (*documented*, Wood Mackenzie / Reuters / US DOE, `probes/p3-b-supply-cost-bottlenecks.md`).
- **Cost & access baseline:** ~715–730M people still lack electricity (universal grid access slips past 2035); weak-grid firms/homes pay $0.45–$0.50/kWh for diesel backup; US/EU retail grid runs $0.13–$0.35/kWh; US residential rooftop solar costs $2.53–$3.60/W vs $0.82/W in Australia due to soft costs (*documented*, IEA 2025/2026, Barouk Energy 2026, BU/IEA 2025, LBNL 2026).

## What survived
A **two-tier behind-the-meter local-first architecture** that stays strictly on the low-voltage customer side of existing transformers and wall outlets (*desk-tested*):
1. **Tier 1 — Zero-Export Low-Voltage Power-Block (`S1-LV`, 10–250 kW, ≤480V / ≤1,200A):** Factory-packaged solar PV + daily-cycled LFP battery + certified zero-export power control system (UL 1741 PCS / Function 32R relay) or non-parallel transfer switch + smart thermal/batch load controller (water heating, HVAC pre-cooling, cold storage), installed behind an existing building service transformer. Multi-building campuses scale via parallel LV blocks rather than new MV substations. Existing grid wires (one-way trickle) or a small local fuel/biogas generator serve strictly as a 5–15% seasonal lull backstop.
   - **What disappears:** New HV transmission, 61-month export interconnection queues, 128–160 week power/GSU transformers, 18–36 month MV switchgear, bespoke civil substations, and oversized idle seasonal batteries.
   - **Stacked functions:** Merges local generation, one-way check-valve grid isolation, daily buffering, and thermal/batch load shifting into one modular package.
2. **Tier 2 — Plug-In Appliance-Grade Self-Power Kit (`S2`, 800–1,920W):** Standardized, safety-listed (UL 3700 / EU 800 VA) plug-in solar PV + LFP battery + UPS pass-through unit for renters, apartments, and weak-grid small shops—plugging into a standard wall outlet or directly powering high-draw appliances with no electrician, no utility permit, and no property deed.
   - **What disappears:** Homeowner/landlord deed gate, licensed electrician bottleneck, permitting bureaucracy, 3x soft-cost penalty, and separate UPS/diesel backup spend.
   - **Stacked functions:** Merges daytime generation, outage UPS backup, and retail consumer-electronics distribution in one box.

## Absurdity test
"After this, doing it the old way looks absurd because waiting 5+ years for a utility transmission study and 3 years for a substation transformer just to power a building or apartment with sunlight falling on its own roof or balcony is like building a cross-country aqueduct before installing a rain barrel."

## How to reproduce it
Only as detailed as desk-tested evidence supports (*proposed* workflow built on *desk-tested* rules/costs):
- **For a commercial building, clinic, school, warehouse, or village micro-hub (`S1-LV`):**
  1. Audit the existing building service transformer and main panel rating; size one or more modular blocks to **≤1,200A / ≤250 kW at ≤480V (or 400V 3-phase)** so no new MV transformer or >1,200A custom switchboard is required (*desk-tested*, `probes/p4-a-lv-share-softcosts.md`).
  2. Choose **non-parallel transfer-switch isolation** (where exempt from utility review, e.g., NY SIR) or **certified zero-export** (UL 1741 PCS / Function 32R reverse-power relay / CT-clamped hybrid inverter) to enter fast-track review (0–20 business days in NY/MN/PG&E; immediate behind-the-meter operation in Pakistan) (*desk-tested*, `probes/p3-a-regulatory-bypass.md`).
  3. Size LFP storage strictly for **~1 daily cycle (80% depth)** and pair with automated thermal/batch load shifting (pre-cooling, water heating, pumping during solar peak); keep the existing grid connection (one-way import only) or a small backup generator for multi-day seasonal lulls (*desk-tested*, `probes/p3-b-supply-cost-bottlenecks.md`).
  4. Indicative benchmark hardware/turnkey economics: LFP packs $88/kWh China / $130/kWh EU / $145/kWh NA; turnkey utility/C&I BESS ~$125/kWh outside US/China; daily-cycled solar+LFP ~$0.107/kWh vs $0.45–$0.50/kWh weak-grid diesel (*documented*, `probes/p3-b-supply-cost-bottlenecks.md`).
- **For a renter, apartment, household, or small shop (`S2`):**
  1. Check local plug-in allowance (Germany: 800 VA inverter / 2,000 Wp panels + online Marktstammdatenregister; 10 US states including UT, CO, CA, VA, NJ, MD, VT, ME: 1,200–1,920W with UL 3700 listing and no utility interconnection agreement) (*desk-tested*, `probes/p3-a-regulatory-bypass.md`).
  2. Mount panels on balcony/yard/roof, plug UL 3700/CE-certified inverter+LFP kit into a standard outlet (or run critical fridge/router/fan loads directly through the kit's UPS pass-through) (*proposed*).

## Evidence
- `probes/p1-baseline-grid.md` (*documented*, search excerpts read): IEA *Electricity 2026* (>2,500 GW stalled, 5–15 yr grid build), IEA *WEO 2026* (25M km new lines / 6,800 km/day), LBNL *Queued Up 2026* (2,061 GW US queue, 61-mo median wait, 13% completion), IEA *WEO 2025* & Dec 2026 update (~715–730M unserved).
- `probes/p3-a-regulatory-bypass.md` (*desk-tested*): SolarRoost non-export tariff compilation **opened** (PG&E Rule 21, NY SIR Oct 2026, MN M-MIP May 2026: 0–20 business days review; non-parallel excluded); Pakistan NEPRA 2026 rules, Germany 800 VA balcony solar, and 10 US plug-in solar state laws + UL 3700 (search excerpts read).
- `probes/p3-b-supply-cost-bottlenecks.md` (*desk-tested*): BNEF Dec 1, 2026 Battery Price Survey **opened** (LFP $88/kWh pack, $58/kWh cell, $89/kWh stationary rack; NA $145/kWh); Earth Energy Log / Ember LCOS analysis **opened** ($125/kWh turnkey BESS, $65/MWh storage-only, $107/MWh with $40/MWh solar; halving cycles doubles LCOS); LoadAtlas / WoodMac / DOE lead-time benchmark **opened** (GSU >160 wk, power transformers 128 wk, HV breakers 125 wk, MV switchgear 44 wk, data center gear 18–36 mo); BNEF May 2026 (>200% global factory capacity) and Barouk Energy Dec 2026 ($0.45–$0.50/kWh diesel vs $0.08–$0.09/kWh solar) (excerpts read).
- `probes/p4-a-lv-share-softcosts.md` (*desk-tested*): Open Factory / Schneider Electric Oct 2026 Lead Times Guide **opened** (LV I-Line panelboards 14–19 wk; custom >1,200A LV switchgear ~50 wk); IEA buildings commentary (>50% of global electricity demand in buildings) and BU/IEA 2025 + LBNL 2026 ($0.82/W Australia vs $2.53–$3.60/W US residential solar) (excerpts read).

## Gates
- **Safety:** **Pass** when using UL 1741 SB/PCS or Function 32R relays (`S1-LV`) and UL 3700 / anti-islanding microinverters (`S2`); must check dedicated branch circuit rules and local fire/LFP placement codes (*desk-tested*).
- **Legality:** **Pass** in jurisdictions with non-export fast tracks (US Rule 21/NY SIR/MN, EU, Pakistan) and plug-in statutes (Germany, 10 US states); **unknown/must check** in the remaining 40 US states and countries lacking plug-in or landlord/HOA protections (*desk-tested*).
- **Feasibility:** **Pass** for buildings/C&I ≤1,200A and residential/small-shop loads within 5 years (>200% factory capacity, 14–19 wk LV panelboards); **Fail** for multi-MW MV/HV installations requiring new power transformers (128–160 wk) or seasonal multi-day battery-only autonomy (*desk-tested*).

## What was killed or parked, and why
- **C4 (Neighborhood micro-mesh across property lines)** — *killed (P2)* — Crossing property lines triggers utility franchise/monopoly laws across rich grids, blocking <5-year deployment without multi-year legislation.
- **C3 (Standalone demand-follows-supply load shifting)** — *killed standalone (P2)* — Shifts load but generates zero power; folded into `S1-LV` and `S2` as a battery-shrinking layer.
- **C5 (Standalone V2X vehicle fleets / local biogas)** — *parked (P2)* — Excludes non-EV global majority and biogas is geographically patchy; kept as optional local add-ons while extracting commodity EV-battery/PV supply chains.
- **S1-MV (Multi-MW medium-voltage Power-Block)** — *killed (P3)* — Hits the 128–160+ week power/GSU transformer and 18–36 month MV switchgear bottleneck (`probes/p3-b-supply-cost-bottlenecks.md`); forced pivot to ≤480V / ≤1,200A LV blocks behind existing building transformers.

## Actionable path forward
*Written for someone who does not control the grid: a builder or installer, a commercial building owner, or a renter or advocate. The run was blank slate / global, so the path is split by vantage point. Every step is **proposed**.*

- **This week (days 1–7, cheapest proof)** *(proposed)*
  1. Name your vantage point: builder or installer, building owner, or renter or advocate. None of them needs the utility or a transmission project to move.
  2. Building owner or installer: read one real building's main panel and service transformer rating, and note whether it is at or under 480V and 1,200A. This tests the riskiest assumption, that local power can sit behind equipment the building already has.
  3. Renter or advocate: check whether plug-in solar is allowed where you live. The run found it allowed in Germany (800 VA) and in 10 US states (1,200–1,920W, UL 3700, no utility interconnection agreement); it is unknown in the other 40 US states (*desk-tested*, `probes/p3-a-regulatory-bypass.md`).
- **First 30 days (first real yield)** *(proposed)*
  1. Building owner or installer: line up one site behind an existing 480V or 400V transformer, such as a cold-storage warehouse or weak-grid clinic, and specify one 50–100 kW zero-export low-voltage block, using certified zero-export control or a non-parallel transfer switch.
  2. Renter: where plug-in solar is allowed, set up one listed kit on a balcony, yard, or roof and plug it into a standard outlet, or run fridge, router, and fan loads through its backup pass-through.
  3. Write down the baseline before starting: today's electricity or diesel cost per kWh, and the days the permit or utility review actually takes.
  - **Go:** the site stays at or under 480V and 1,200A and can use zero-export or a non-parallel switch, or the plug-in kit is listed and allowed locally.
  - **Kill:** the site needs a new medium-voltage transformer, medium-voltage switchgear, or an export interconnection, or local rules or the landlord block plug-in solar.
- **Days 31–90 (compound & spread)** *(proposed)*
  1. Run the 90-day pilot on the one 50–100 kW block and record permitting days, total installed cost per watt (tracking soft costs), daily battery cycle use, and the share of load shifted to thermal or batch uses.
  2. Package the measured results and publish the first Civilization Bug Report from this run's content pack.
  3. Give away the open single-line diagrams, zero-export and plug-in rule playbooks, load-shifting firmware, and sizing calculator. Offer for sale pre-wired certified blocks, retail plug-in kits, and pay-as-you-go or appliance-lease financing.
- **Entry wedge (when you don't own the whole system)** *(proposed)* — You don't need to own the grid or wait for new transmission. The opening is on the customer's side of a transformer or wall outlet that already exists.
  - **Builder / installer:** Offer zero-export low-voltage blocks behind transformers that buildings already have, sized at or under 480V and 1,200A so no new power transformer or custom switchboard is needed, and share the open diagrams.
  - **Commercial building owner:** Host one block on your own building service. You decide what happens on your side of the meter; zero-export keeps you out of the export interconnection queue.
  - **Renter / advocate:** Use a listed plug-in kit where it is legal, with no electrician, permit, or deed needed. Where it isn't legal yet, publish the bug report and ask for plug-in rules, without waiting on a utility.

## Give away vs. sell
- **Give away freely (*proposed*):** Open reference single-line diagrams for ≤250 kW zero-export LV Power-Blocks, state/country zero-export & UL 3700 regulatory playbooks, thermal load-shifting controller firmware, and daily-cycling sizing calculators.
- **Sell (*proposed*):** Pre-wired, UL-certified factory-skidded `S1-LV` hardware blocks (deleting US soft costs), turnkey UL 3700 `S2` retail kits, and PAYGo / appliance-leasing financing for weak-grid and off-grid markets.

## How it spreads without us
- **Who copies it (*proposed*):** Commercial facility managers stuck in utility queues, weak-grid factories/clinics replacing $0.45–$0.50/kWh diesel, solar installers pivoting from shrinking net-metering markets (e.g., Pakistan's 2026 net-billing shift), and renters buying retail UL 3700 kits.
- **What makes it easy to copy (*proposed*):** No utility franchise battles, no new transmission rights-of-way, off-the-shelf commodity PV/LFP supply chains, and immediate bill/diesel payback.
- **Where they gather (*proposed*):** Electrical contractor & solar installer networks, commercial real-estate/facility-management associations, weak-grid industrial chambers, and consumer-electronics/hardware retail channels.

## Open questions and next best probe
1. **First field test (nothing is field-tested yet):** Deploy one pre-wired 50–100 kW zero-export LV Power-Block (`S1-LV`) behind an existing 480V/400V commercial transformer (e.g., a cold-storage warehouse or weak-grid clinic) and measure actual permitting days, total installed $/W (tracking soft costs), daily LFP cycle utilization, and thermal load-shift share over 90 days (*proposed*).
2. **Soft-cost compression (partly met — global scale):** How close can factory pre-wiring + instant permitting bring US `S1-LV` installed costs to Australia's $0.82/W baseline?
3. **Unserved financing (partly met — global scale):** What mobile-money PAYGo or appliance-leasing unit economics let households among the ~715M unserved adopt `S2` with zero upfront cash?
4. **Seasonal lulls & heavy industry (partly met — all loads & seasons):** What is the lowest-cost clean fuel/thermal backstop for the 5–15% winter/monsoon lull where no grid trickle exists, and how much transmission headroom does building offloading free for >1 MW industrial loads?
