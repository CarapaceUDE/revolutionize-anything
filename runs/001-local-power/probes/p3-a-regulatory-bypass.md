# Probe P3-A — Regulatory & Speed Gate (Zero-Export S1 & Plug-In S2)

Desk-tested on 2026-12-25.

## Question, Baseline & Kill Criterion
- **Question**: Do zero-export behind-the-meter systems (S1) and plug-in balcony/socket kits (S2) legally bypass multi-year interconnection queues across US, EU, and Global South?
- **Baseline**: Traditional transmission/interconnection takes 5–15 years globally (IEA 2026) and 61 months median in the US (LBNL Queued Up 2026).
- **Kill criterion**: Kill S1 if zero-export BTM requires >12-month utility transmission study in >2 of 3 major regions (US, EU, Global South); kill S2 if plug-in micro-generation is banned or requires utility approval/electrician in both EU and US with no active standard/pathway.

## Opened Sources & Findings
1. **US Zero-Export Rulebooks — SolarRoost compilation of official tariffs (opened)** (`https://solarroost.com/guides/non-export-solar/`)
   - **PG&E Electric Rule 21** (CPUC tariff, effective Aug 29, 2025): Non-export systems go to Fast Track review (skipping 4 export engineering screens) using reverse-power relay, minimum-import relay, or certified Power Control System (UL 1741 PCS); notification-only pilot up to 30 kVA; first $5,000 of study fees waived for non-NEM solar ≤1 MW.
   - **New York SIR** (effective Oct 1, 2026): Up to 5 MW running in parallel uses Reverse Power (Function 32) + UL 1741 SB; ≤50 kW has $0 fee and 10-business-day completeness check. **Crucially, systems neither designed nor operating in parallel with the grid (transfer-switch / isolated load) are excluded from SIR altogether.**
   - **Minnesota M-MIP Non-Export Booklet #5** (May 2026): Up to 100 kW AC using UL 1741 SB/SC non-export setting, UL 1741 PCS / UL 3141, or 32R relay; 10-business-day receipt + 20-business-day review.
2. **Global South (Pakistan) — NEPRA Prosumer Regulations 2026 (searched/excerpts read)** (`https://www.powerpost.pk/guides/net-metering-pakistan`, `https://www.pricedata.pk/blog/nepra-net-billing-policy-pakistan-solar-roi`)
   - S.R.O. 251 (Feb 2026) cut export buyback to Rs. 11–13/kWh vs Rs. 45–56+/kWh retail import, pushing adopters toward self-consumption and zero-export CT-clamped hybrid inverters (which deploy immediately behind the meter without waiting for green meters). Even exporting ≤25 kW systems no longer need NEPRA concurrence (Aug 2026 S.R.O. 1330; DISCO review ~60–65 working days).
3. **EU/Germany Plug-In Balcony Solar & Zero-Export (searched/excerpts read)** (`https://actec.eu/en/guides/balcony-power-plant-rules`, `https://move.pv8.ai/rules/DE`)
   - Germany permits plug-in balcony solar up to **800 VA inverter / 2,000 Wp panels** with simple online registration (Marktstammdatenregister), no utility approval, and no electrician. Zero-export ("Nulleinspeisung") and limited-export connections are established grid-bypass paths.
4. **US Plug-In Balcony Solar — 10 States + UL 3700 (searched/excerpts read)** (`https://www.solargenreview.com/articles/plug-in-balcony-solar-us`, `https://balconysolaratlas.com/states/`, `https://wattporch.com/utah-plug-in-solar-law/`)
   - 10 US states have signed plug-in solar laws exempting certified kits from utility interconnection agreements, fees, and approval: Utah HB 340 (effective May 7, 2025, 1,200 W), Maryland, Vermont, Maine (effective July 2026, 1,200 W), Colorado HB26-1007 (effective Aug 2026 / Jan 2027, **1,920 W**), plus California SB 868, Virginia, and New Jersey (effective Jan–Mar 2027, 1,200 W).
   - **UL 3700** safety standard for plug-in solar is published; first UL 3700-certified microinverter (Hoymiles) announced July 2026.

## Verdict
- **S1 PASSES** (review shrinks from 61 months to 0–20 business days via zero-export PCS/32R or non-parallel transfer switch).
- **S2 PASSES** (legal in Germany/EU at 800 VA and 10 US states at 1,200–1,920 W with UL 3700 active; however, wattage caps confirm S2 cannot replace S1 for whole-building/C&I loads).
