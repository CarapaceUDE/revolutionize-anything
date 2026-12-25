# Probe P3-B — 5-Year Global Supply Chain, Cost, Switchgear & Lull Economics

Desk-tested on 2026-12-25.

## Question, Baseline & Kill Criterion
- **Question**: Can 2025–2026 global PV/LFP manufacturing capacity, installed costs, and electrical equipment lead times deliver S1/S2 within 5 years at grid/diesel parity—and what do multi-day weather lulls do to economics?
- **Baseline**: Retail utility electricity ($0.12–$0.35/kWh US/EU); weak-grid backup diesel ($0.45–$0.50/kWh in Nigeria, Lebanon, Morocco); 5–15 yr transmission buildout.
- **Kill criterion**: Kill S1/S2 if (a) hard <1 TW/yr factory bottleneck, OR (b) solar+LFP cost exceeds local grid/diesel parity by >50%, OR (c) required switchgear/transformer lead times exceed 24 months.

## Opened Sources & Findings
1. **Battery Pack Prices — BloombergNEF 2026 Battery Price Survey (Dec 1, 2026, opened)** (`https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/`)
   - Global average battery pack rose 5% in 2026 to **$117/kWh**, but **LFP packs averaged $88/kWh** (cells **$58/kWh**) and stationary storage racks averaged **$89/kWh** (still the cheapest segment despite a 23% 2026 uptick).
   - Regional tariff divergence: China $88/kWh, India $121/kWh, Europe $130/kWh, North America **$145/kWh** (+16% YoY due to tariffs/localization).
2. **Global Manufacturing Capacity — BNEF (May 2026, excerpt) & IEA (Dec 2026, excerpt)** (`https://about.bnef.com/insights/clean-energy/global-clean-energy-trade-rebounds-to-479-billion-in-2025-despite-tariffs-and-geopolitical-turmoil-bloombergnef/`, `https://azgreenmagazine.com/iea-cop28-tripling-renewables-2026-update/`)
   - Global clean-tech manufacturing capacity already exceeds **200% of global demand** across the value chain; 693 GW of renewables added in 2025 alone.
3. **Solar + LFP Storage LCOS & Cycling Sensitivity — Earth Energy Log / Ember (Nov 2026, opened)** (`https://earthenergylog.com/articles/battery-storage-lcos-2026`)
   - Turnkey BESS capex outside US/China: **$125/kWh** ($75 equipment + $50 EPC/grid), yielding storage-only LCOS of **$65/MWh ($0.065/kWh)** at 80% daily cycle, 20-yr life, 90% RTE.
   - Adding $40/MWh ($0.04/kWh) solar charging yields **$107/MWh ($0.107/kWh)** dispatchable solar+LFP—well below weak-grid diesel (**$0.45–$0.50/kWh** in Nigeria/Lebanon/Morocco vs $0.08–$0.09/kWh on-site solar; `https://barouk.energy/market-context`) and below US/EU retail grid tariffs ($0.13–$0.35/kWh).
   - **Critical lull constraint**: Halving battery utilization (40% daily cycle instead of 80%) **doubles storage LCOS** from $62.7 to $125.4/MWh ($169.8/MWh with charging). Batteries cannot economically sit idle for rare multi-day winter/monsoon lulls.
4. **Transformer & Switchgear Lead Times — LoadAtlas / Wood Mackenzie / US DOE (Nov 2026, opened)** (`https://theloadatlas.com/guides/transformer-switchgear-lead-times/`)
   - Generator step-up transformers: **>160 weeks** (Q1 2026, Reuters/WoodMac).
   - Power transformers: **128 weeks** (~2.5 yrs, Q2 2025; +77% price since 2019; 30% supply deficit).
   - High-voltage circuit breakers: **125 weeks** (H2 2025).
   - Distribution transformers: **1–2+ years** (US DOE).
   - Medium-voltage switchgear: **44 weeks** (~10 mo average Q2 2025; critical data center gear **18–36 months** per WoodMac Apr 2026).

## Verdict & Design Revision
- **Supply chain & parity PASS** (>200% global factory capacity; $0.107/kWh turnkey solar+LFP beats diesel and retail grid).
- **MV/HV hardware FAILS the 24-month kill criterion for multi-MW S1!** Power transformers (128–160 wk) and MV data center gear (18–36 mo) force a **structural revision to S1**: keep S1 strictly at **low-voltage (≤480V / 400V 3-phase) modular building blocks behind existing site transformers** (scaling campuses via parallel LV blocks rather than new MV substations), and size LFP strictly for **daily cycling** with existing grid trickle or small local fuel/biogas backup for seasonal lulls.
