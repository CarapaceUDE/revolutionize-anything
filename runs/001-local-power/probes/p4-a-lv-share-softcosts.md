# Probe P4-A — LV Addressable Share, LV Gear Lead Times & Soft-Cost Gap

Desk-tested on 2026-12-25.

## Question, Baseline & Kill Criterion
- **Question**: (1) What share of global electricity demand sits at building/LV scale (S1-LV + S2) vs heavy industry? (2) Do LV panelboards/switchboards avoid the 44–160 wk MV/HV bottleneck? (3) How big is the soft-cost penalty across markets?
- **Baseline**: S1-LV + S2 must address >40% of global electricity demand and avoid >18-month LV gear waits; otherwise downgrade to a niche residential patch.
- **Kill criterion**: Downgrade S1-LV + S2 to niche if (a) buildings/LV loads are <40% of global electricity demand, OR (b) LV panelboards/inverters have >18-month global lead times.

## Opened Sources & Findings
1. **Global Electricity Share of Buildings — IEA (excerpt/documented)** (`https://www.iea.org/commentaries/more-efficient-and-flexible-buildings-are-key-to-clean-energy-transitions`)
   - Buildings (residential + commercial) account for **more than half (>50%) of global final electricity demand** (and ~30% of final energy consumption). Moving building loads to local-first LV generation directly addresses the majority of global electricity demand and frees existing transmission headroom for heavy industry.
2. **LV Panelboard & Switchboard Lead Times — Open Factory / Schneider Electric Lead Times Guide (Oct 2, 2026, opened)** (`https://open-factory.com/lead-times/power-panelboard/`)
   - Assembled LV power panelboards (Schneider I-Line): **14 to 19 weeks** (~3.5–4.5 months)—roughly **8x faster** than 128–160+ week power/GSU transformers.
   - Note: Large custom LV switchgear (>1,200A) still runs ~50 weeks per Open Factory's Lead-Time Monitor, confirming S1-LV must stay at **≤1,200A / ≤250 kW standardized modular panelboard blocks** rather than bespoke high-amp switchboards.
3. **International Soft-Cost Gap — Boston University / IEA (July 2025) & LBNL Distributed Solar & Storage 2026 Update (Aug 2026, excerpts)** (`https://www.bu.edu/eci/files/2025/07/Intnatl-Cost-Comparisons-final.pdf`, `https://emp.lbl.gov/sites/default/files/2026-08/Distributed%20Solar%20%26%20Storage-2026%20Data%20Update_FINAL.pdf`, `https://earthenergylog.com/articles/solar-panel-price-forecast-2026-2030`)
   - Residential solar installed cost: **$0.82/W in Australia** vs **$2.53–$3.60/W in the US** (3x higher), driven primarily by soft costs (customer acquisition, permitting, interconnection, custom labor, financing fees).
   - Confirms why pre-wired factory-packaged S1-LV blocks and zero-permit UL 3700 plug-in S2 kits are essential to delete soft costs in high-wage markets.

## Verdict
- **PASSES both kill criteria** (>50% global electricity share; 14–19 wk LV panelboard lead times).
- **Refinement**: Cap S1-LV blocks at **≤1,200A / ≤250 kW** (panelboard class, not >1,200A custom LV switchgear) and prioritize factory-packaged + plug-in formats to crush the 3x US soft-cost gap.
