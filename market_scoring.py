from __future__ import annotations

import pandas as pd


CITY_WEIGHTS = {
    "ev_adoption_pct": 0.25,
    "population_mn": 0.15,
    "commercial_density_index": 0.20,
    "policy_support_score": 0.18,
    "expected_utilization_pct": 0.12,
    "electricity_cost_rs_kwh": 0.05,
    "competitor_presence_score": 0.05,
}


def _score_metric(series: pd.Series, lower_is_better: bool = False, min_value: float | None = None, max_value: float | None = None) -> pd.Series:
    """Convert raw metrics to 0-100 score basis."""
    min_v = series.min() if min_value is None else min_value
    max_v = series.max() if max_value is None else max_value
    span = max_v - min_v
    if span == 0:
        return pd.Series(50.0, index=series.index)

    if lower_is_better:
        scaled = (max_v - series) / span * 100
    else:
        scaled = (series - min_v) / span * 100
    return scaled.clip(0, 100)


def score_markets(city_data: pd.DataFrame) -> pd.DataFrame:
    """Rank cities by market attractiveness using weighted scoring."""
    df = city_data.copy()

    df["ev_adoption_score"] = _score_metric(df["ev_adoption_pct"], min_value=10, max_value=25)
    df["population_score"] = _score_metric(df["population_mn"], min_value=3, max_value=35)
    df["commercial_density_score"] = _score_metric(df["commercial_density_index"], min_value=50, max_value=100)
    df["policy_score"] = _score_metric(df["policy_support_score"], min_value=70, max_value=90)
    df["utilization_score"] = _score_metric(df["expected_utilization_pct"], min_value=55, max_value=80)
    df["electricity_cost_score"] = _score_metric(df["electricity_cost_rs_kwh"], lower_is_better=True, min_value=6.5, max_value=9.0)
    df["competitor_score"] = _score_metric(df["competitor_presence_score"], lower_is_better=True, min_value=2.0, max_value=5.0)

    df["market_attractiveness_score"] = (
        df["ev_adoption_score"] * 0.25
        + df["population_score"] * 0.15
        + df["commercial_density_score"] * 0.20
        + df["policy_score"] * 0.18
        + df["utilization_score"] * 0.12
        + df["electricity_cost_score"] * 0.05
        + df["competitor_score"] * 0.05
    )

    df["market_rank"] = df["market_attractiveness_score"].rank(method="dense", ascending=False).astype(int)
    return df.sort_values("market_attractiveness_score", ascending=False).reset_index(drop=True)
