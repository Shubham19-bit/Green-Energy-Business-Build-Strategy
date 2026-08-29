from __future__ import annotations

import pandas as pd


def build_scenarios(financial_results: pd.DataFrame) -> pd.DataFrame:
    """Compare conservative, balanced, and aggressive market-entry scenarios."""
    df = financial_results.copy()
    df["priority_flag"] = df["market_rank"].le(5)

    scenarios = {
        "Conservative expansion": {
            "city_threshold": 4,
            "market_multiplier": 0.82,
            "capex_multiplier": 0.85,
            "utilization_adjustment": 0.95,
        },
        "Balanced expansion": {
            "city_threshold": 6,
            "market_multiplier": 1.0,
            "capex_multiplier": 1.0,
            "utilization_adjustment": 1.0,
        },
        "Aggressive expansion": {
            "city_threshold": 8,
            "market_multiplier": 1.18,
            "capex_multiplier": 1.15,
            "utilization_adjustment": 1.08,
        },
    }

    rows = []
    for scenario, config in scenarios.items():
        selected = df[df["market_rank"] <= config["city_threshold"]].copy()
        selected["adjusted_revenue"] = selected["annual_revenue_lakh"] * config["market_multiplier"]
        selected["adjusted_opex"] = selected["annual_opex_lakh"] * config["market_multiplier"] * (1.1 - config["utilization_adjustment"] * 0.15)
        selected["adjusted_ebitda"] = selected["adjusted_revenue"] - selected["adjusted_opex"]
        selected["adjusted_capex"] = selected["capex_lakh"] * config["capex_multiplier"]
        selected["adjusted_payback"] = (selected["adjusted_capex"] / selected["adjusted_ebitda"].clip(lower=1)).round(2)
        selected["adjusted_roi"] = ((selected["adjusted_ebitda"] / selected["adjusted_capex"]) * 100).round(1)

        rows.append(
            {
                "scenario": scenario,
                "cities_selected": len(selected),
                "total_capex_lakh": round(selected["adjusted_capex"].sum(), 1),
                "total_revenue_lakh": round(selected["adjusted_revenue"].sum(), 1),
                "total_ebitda_lakh": round(selected["adjusted_ebitda"].sum(), 1),
                "avg_payback_years": round(selected["adjusted_payback"].mean(), 2),
                "avg_roi_pct": round(selected["adjusted_roi"].mean(), 1),
            }
        )

    return pd.DataFrame(rows)


def sensitivity_analysis(financial_results: pd.DataFrame) -> pd.DataFrame:
    """Test how utilization, power cost, charging tariff, and capex affect EBITDA."""
    base = financial_results.copy()
    scenarios = []

    for util_change in [0.85, 1.0, 1.15]:
        for power_cost_change in [0.9, 1.0, 1.15]:
            for price_change in [0.9, 1.0, 1.15]:
                for capex_change in [0.9, 1.0, 1.15]:
                    adjusted = base.copy()
                    adjusted["sensitivity_revenue"] = adjusted["annual_revenue_lakh"] * price_change * util_change
                    adjusted["sensitivity_opex"] = (
                        adjusted["annual_opex_lakh"] * power_cost_change * capex_change + adjusted["annual_opex_lakh"] * 0.10
                    )
                    adjusted["sensitivity_ebitda"] = adjusted["sensitivity_revenue"] - adjusted["sensitivity_opex"]
                    scenarios.append(
                        {
                            "utilization_multiplier": util_change,
                            "electricity_cost_multiplier": power_cost_change,
                            "price_multiplier": price_change,
                            "capex_multiplier": capex_change,
                            "avg_ebitda_lakh": round(adjusted["sensitivity_ebitda"].mean(), 1),
                            "city_with_highest_ebitda": adjusted.sort_values("sensitivity_ebitda", ascending=False)["city"].iloc[0],
                        }
                    )

    return pd.DataFrame(scenarios)
