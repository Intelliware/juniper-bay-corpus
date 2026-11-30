---
title: "Operational Greenhouse Gas Emissions"
id: operational-emissions
division: corporate
classification: internal
doc_type: calculation-methodology
owner: "Head of Sustainability"
version: "2.0"
effective: 2026-03-01
review: 2027-03-01
summary: "How Sustainability calculates Scope 1 and Scope 2 emissions (location-based and market-based), business travel emissions in Scope 3 and recalculates the base year."
systems: [esg-data, facilities]
policies: [sustainability-policy]
refers_to: [operational-emissions-parameters]
related: [sustainability-policy, sustainability-report-fy2026, corporate-sustainability-procedure, sop-emissions-data-collection, esg-data-system-overview]
---

# Operational Greenhouse Gas Emissions

## Purpose and scope

This methodology explains how Juniper Bay calculates the greenhouse gas emissions from its own operations: the offices, branches and data centres it owns or leases, and the travel its employees take for work. It does not cover financed emissions, which are calculated under a separate climate methodology. Sustainability publishes the results in the annual *Sustainability and Climate Report FY2026* and uses them to track progress against the targets approved under the *Sustainability and Climate Disclosure Policy*. Energy and travel data come from Bearings and from suppliers, and Greenwater holds the calculation.

## Formula

Emissions are in tonnes of carbon dioxide equivalent (tCO2e), combining the main greenhouse gases at their global warming potentials.

Step 1. Scope 1, direct emissions from fuels burned on site and from company vehicles:

```text
Scope 1 (tCO2e) = Σ over fuels (Quantity × Emission factor) ÷ 1,000
```

Step 2. Scope 2, location-based:

```text
Scope 2 location (tCO2e) = Σ over sites (Electricity kWh × Grid factor for the province) ÷ 1,000
```

Step 3. Scope 2, market-based:

```text
Scope 2 market (tCO2e) = [ Σ (Electricity kWh not covered by instruments × Residual mix or supplier factor)
                         + Σ (Electricity kWh covered by retired instruments × Instrument factor) ] ÷ 1,000
```

Step 4. Scope 3 category 6, business travel:

```text
Travel (tCO2e) = Σ over trips (Passenger-kilometres × Factor for the haul class) ÷ 1,000
```

Step 5. Base year recalculation and target path:

```text
Change ratio = Structural change in base-year emissions ÷ Base-year emissions
Recalculate the base year if Change ratio ≥ recalculation threshold
Target for year t = Base-year emissions × (1 − Reduction percentage for year t)
```

## Variables

| Symbol | Meaning | Units | Source |
|---|---|---|---|
| Quantity | Fuel burned, from meters and supplier bills | cubic metres, litres | Bearings, supplier invoices |
| Electricity | Purchased electricity by site | kWh | Bearings meter data and supplier bills |
| Emission factor | Kilograms of CO2e per unit of fuel | kg per unit | Parameter schedule |
| Grid factor | Kilograms of CO2e per kWh for the provincial grid | kg per kWh | Parameter schedule |
| Residual mix or supplier factor | Factor for electricity not matched to instruments | kg per kWh | Parameter schedule |
| Haul class | Short, medium or long trip, by distance flown | class | Travel booking data |
| Reduction percentage | Cut against the base year, by year | percent | Parameter schedule, set by the Board |

## Conventions

- The reporting year is the fiscal year ending 31 October. Utility bills that straddle the year end are apportioned by days.
- The organisational boundary follows operational control: the bank reports all emissions from sites it operates, including leased space where it controls the energy use. Space shared with tenants is apportioned by floor area.
- Where a meter reading or bill is missing, the site is estimated from the same months of the prior year, adjusted for degree days, and marked as an estimate. Estimates above one tenth of the total are disclosed.
- Both Scope 2 methods are always reported. Market-based emissions use only instruments that meet the quality criteria in the policy and are retired in the reporting year.
- Emission factors are those published in the national inventory report edition set for the year by Sustainability. Factors are not changed mid-year, and prior years are not restated for factor changes unless the change exceeds the recalculation threshold.
- Business travel excludes commuting, which is outside this method. Flights are classified by great-circle distance with an uplift for routing built into the haul factor.
- Results are rounded to one decimal place in tonnes and shown to the nearest tonne in public reports.
- Refrigerant leaks are included in Scope 1 when service records show the quantity topped up.

## Worked example

Illustrative values, not current parameters. A site burns 410,000 m³ of natural gas at an illustrative 1.90 kg CO2e per m³, and uses 6,200,000 kWh of electricity at an illustrative grid factor of 0.040 kg per kWh. The bank retires certificates covering 3,000,000 kWh, with an illustrative instrument factor of zero, and the illustrative residual mix factor is 0.050 kg per kWh.

1. Scope 1 = 410,000 × 1.90 ÷ 1,000 = 779.0 tCO2e.
2. Scope 2 location = 6,200,000 × 0.040 ÷ 1,000 = 248.0 tCO2e.
3. Scope 2 market = (3,200,000 × 0.050 + 3,000,000 × 0) ÷ 1,000 = 160.0 tCO2e.
4. Scope 1 plus Scope 2 location = 1,027.0 tCO2e; market-based = 939.0 tCO2e.
5. Business travel of 1,200,000 passenger-kilometres at an illustrative 0.150 kg per passenger-kilometre = 180.0 tCO2e.
6. If the base year is 21,000 tCO2e and the sale of a building removes 1,300 tCO2e from it, the change ratio is 6.19 percent. With an illustrative threshold of 5 percent the base year is recalculated to 19,700 tCO2e.

## Parameters

The calibrated parameters are the emission factors used for natural gas, the provincial grid and residual mix, and air travel, the base-year emissions, the recalculation threshold and the reduction trajectory. Current values are in the *Operational Greenhouse Gas Emissions: Parameter Schedule*. The interim target for FY2027 is in the strategy documents; this method only supplies the calculation.

## Controls and governance

- The Head of Sustainability owns the method; the Board approves targets and the Audit Committee receives assurance reports.
- Data is collected under the *Emissions Data Collection* procedure and checked for completeness against Bearings' site list.
- Greenwater reconciles emissions to energy data. Year-on-year swings above ten percent at a site are explained before sign-off.
- External limited assurance covers the published results, and Internal Audit reviews the data flows from time to time.

## Regulatory basis

OSFI Guideline B-15 on climate risk management expects federally regulated institutions to disclose climate-related information and to describe how the data is produced. The calculation follows the Greenhouse Gas Protocol's corporate standard, and disclosure aligns with the Canadian Sustainability Standards Board's standards.

## Related documents

*Sustainability and Climate Disclosure Policy*; *Sustainability and Climate Report FY2026*; *Quarterly Greenwater Data Collection and Sign-off Procedure*; *Emissions Data Collection* procedure; *Greenwater System Overview*.
