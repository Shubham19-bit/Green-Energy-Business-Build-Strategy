# Green Energy Business Build Strategy

## Business Problem

India is entering a high-growth phase in electrification and clean mobility. Urban centers are seeing sharp growth in EV adoption, but capital deployment decisions remain fragmented across cities with different demand intensity, operating economics, and policy support. This project simulates a market-entry strategy for a renewable energy business focused on EV charging infrastructure across Indian cities.

The objective is to identify which cities have the strongest combination of demand potential, policy support, utilization potential, and infrastructure economics, and to recommend an expansion path across conservative, balanced, and aggressive investment scenarios.

## Project Objective

- Rank Indian cities using a weighted market-attractiveness model
- Estimate capex, operating cost, revenue, EBITDA, payback, and ROI by city
- Recommend an investment sequence using three expansion scenarios
- Quantify sensitivity to utilization, electricity cost, pricing, and capex assumptions
- Produce executive-ready outputs for investment and strategy discussion

## Methodology

1. Synthetic market data was generated for 10 Indian cities using assumptions for population, EV adoption, commercial density, power cost, competition, policy support, and utilization.
2. A weighted scoring model translated those variables into a market attractiveness score out of 100.
3. A financial model estimated annual revenue, operating cost, EBITDA, payback period, and ROI by city.
4. Three strategy scenarios were built to match different risk appetites:
   - Conservative expansion
   - Balanced expansion
   - Aggressive expansion
5. Sensitivity analysis tested the effect of utilization, electricity cost, pricing, and capex changes on city profitability.

## Key Results

The model yields a clear hierarchy of high-priority markets, with Tier-1 metros and high-density commercial centers ranking highest due to strong utilization, EV adoption, and policy support. The balanced scenario typically provides the strongest mix of risk-adjusted returns and operational feasibility, while aggressive entry is best for larger capital-backed players with high execution capacity.

## Folder Structure

```text
green_energy_business_build/
  README.md
  requirements.txt
  src/
    generate_data.py
    market_scoring.py
    financial_model.py
    scenario_analysis.py
    run_project.py
  outputs/
    city_market_data.csv
    city_rankings.csv
    financial_model_results.csv
    scenario_comparison.csv
    sensitivity_analysis.csv
    executive_summary.md
```

## How to Run

```bash
cd green_energy_business_build
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# or .\.venv\Scripts\Activate.ps1 on Windows PowerShell
pip install -r requirements.txt
python src/run_project.py
```

## Output Files

The project generates:

- city_market_data.csv: city-level market assumptions
- city_rankings.csv: weighted city attractiveness scores
- financial_model_results.csv: financial performance by city
- scenario_comparison.csv: scenario outcomes by expansion path
- sensitivity_analysis.csv: key assumption sensitivity results
- executive_summary.md: management-ready summary report

## Resume Bullets

Green Energy Business Build Strategy | Python, Excel, Financial Modeling, Market Research 2025

- Built a market-entry model for EV charging infrastructure expansion across Indian cities, ranking locations using demand potential, policy support, competition, and utilization indicators.
- Developed a driver-based financial model estimating capex, revenue, EBITDA, ROI, and payback period across conservative, balanced, and aggressive expansion scenarios.
- Automated sensitivity analysis across pricing, utilization, electricity cost, and capex assumptions to identify priority cities and key profitability levers.

## Executive Framing

This project is designed to simulate a strategy consulting-style market-entry recommendation. It combines commercial intuition with a simple, robust modeling framework to help assess where to prioritize capital deployment for renewable energy and EV infrastructure in India.
