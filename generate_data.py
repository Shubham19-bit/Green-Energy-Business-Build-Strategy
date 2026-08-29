from __future__ import annotations

import pandas as pd


def generate_city_market_data() -> pd.DataFrame:
    """Create synthetic market data for EV charging business expansion in India."""
    data = [
        {
            "city": "Delhi",
            "population_mn": 32.9,
            "ev_adoption_pct": 18.5,
            "commercial_density_index": 92,
            "electricity_cost_rs_kwh": 8.2,
            "competitor_presence_score": 4.5,
            "policy_support_score": 86,
            "expected_utilization_pct": 74,
        },
        {
            "city": "Mumbai",
            "population_mn": 21.6,
            "ev_adoption_pct": 17.8,
            "commercial_density_index": 95,
            "electricity_cost_rs_kwh": 8.7,
            "competitor_presence_score": 4.7,
            "policy_support_score": 84,
            "expected_utilization_pct": 72,
        },
        {
            "city": "Bengaluru",
            "population_mn": 13.6,
            "ev_adoption_pct": 20.4,
            "commercial_density_index": 90,
            "electricity_cost_rs_kwh": 8.4,
            "competitor_presence_score": 3.8,
            "policy_support_score": 88,
            "expected_utilization_pct": 76,
        },
        {
            "city": "Hyderabad",
            "population_mn": 10.8,
            "ev_adoption_pct": 16.9,
            "commercial_density_index": 77,
            "electricity_cost_rs_kwh": 7.8,
            "competitor_presence_score": 3.5,
            "policy_support_score": 82,
            "expected_utilization_pct": 70,
        },
        {
            "city": "Chennai",
            "population_mn": 11.4,
            "ev_adoption_pct": 16.2,
            "commercial_density_index": 80,
            "electricity_cost_rs_kwh": 7.9,
            "competitor_presence_score": 3.7,
            "policy_support_score": 81,
            "expected_utilization_pct": 68,
        },
        {
            "city": "Ahmedabad",
            "population_mn": 8.9,
            "ev_adoption_pct": 14.5,
            "commercial_density_index": 74,
            "electricity_cost_rs_kwh": 7.1,
            "competitor_presence_score": 3.1,
            "policy_support_score": 78,
            "expected_utilization_pct": 67,
        },
        {
            "city": "Pune",
            "population_mn": 7.5,
            "ev_adoption_pct": 17.6,
            "commercial_density_index": 83,
            "electricity_cost_rs_kwh": 7.5,
            "competitor_presence_score": 3.4,
            "policy_support_score": 85,
            "expected_utilization_pct": 73,
        },
        {
            "city": "Kolkata",
            "population_mn": 15.1,
            "ev_adoption_pct": 12.8,
            "commercial_density_index": 70,
            "electricity_cost_rs_kwh": 7.2,
            "competitor_presence_score": 2.8,
            "policy_support_score": 74,
            "expected_utilization_pct": 62,
        },
        {
            "city": "Jaipur",
            "population_mn": 4.1,
            "ev_adoption_pct": 13.9,
            "commercial_density_index": 65,
            "electricity_cost_rs_kwh": 7.4,
            "competitor_presence_score": 2.6,
            "policy_support_score": 79,
            "expected_utilization_pct": 64,
        },
        {
            "city": "Lucknow",
            "population_mn": 3.8,
            "ev_adoption_pct": 11.7,
            "commercial_density_index": 60,
            "electricity_cost_rs_kwh": 6.9,
            "competitor_presence_score": 2.4,
            "policy_support_score": 76,
            "expected_utilization_pct": 60,
        },
    ]
    df = pd.DataFrame(data)
    df["city_rank"] = range(1, len(df) + 1)
    return df
