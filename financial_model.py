from __future__ import annotations

import pandas as pd


def build_financial_model(city_rankings: pd.DataFrame) -> pd.DataFrame:
    """Estimate capex, operating costs, revenue, EBITDA, payback, and ROI by city."""
    df = city_rankings.copy()

    df["charging_stations"] = (
        8 + (df["population_mn"] * 1.2) + (df["commercial_density_index"] * 0.18)
    ).round().astype(int)

    df["annual_kwh"] = (
        df["population_mn"]
        * 1600000
        * (df["ev_adoption_pct"] / 100)
        * (df["expected_utilization_pct"] / 100)
        * (1 + (df["commercial_density_index"] / 100))
    ).round(0)

    df["price_per_kwh_rs"] = (18.5 + (df["policy_support_score"] - 75) * 0.12).round(2)
    df["annual_revenue_lakh"] = (
        (df["annual_kwh"] * df["price_per_kwh_rs"]) / 100000
    ).round(1)

    df["capex_lakh"] = (
        df["charging_stations"] * 30 + df["population_mn"] * 150
    ).round(1)

    df["annual_opex_lakh"] = (
        df["capex_lakh"] * 0.08
        + (df["annual_kwh"] * df["electricity_cost_rs_kwh"]) / 100000
        * 1.2
    ).round(1)

    df["ebitda_lakh"] = (df["annual_revenue_lakh"] - df["annual_opex_lakh"]).round(1)
    df["payback_years"] = (df["capex_lakh"] / df["ebitda_lakh"].clip(lower=1)).round(2)
    df["roi_pct"] = ((df["ebitda_lakh"] / df["capex_lakh"]) * 100).round(1)

    return df.sort_values("market_attractiveness_score", ascending=False).reset_index(drop=True)
