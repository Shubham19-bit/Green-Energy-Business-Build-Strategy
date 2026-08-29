from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from generate_data import generate_city_market_data
from market_scoring import score_markets
from financial_model import build_financial_model
from scenario_analysis import build_scenarios, sensitivity_analysis


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def create_executive_summary(city_rankings, financial_model, scenarios, sensitivity_df):
    top_cities = financial_model.head(5)[["city", "market_rank", "market_attractiveness_score", "ebitda_lakh", "payback_years", "roi_pct"]]
    top_city = financial_model.iloc[0]
    best_scenario = scenarios.sort_values("total_ebitda_lakh", ascending=False).iloc[0]

    summary = [
        "# Green Energy Business Build Strategy - Executive Summary",
        "",
        "## Recommendation",
        f"The strongest market-entry opportunity is {top_city['city']} with a market attractiveness score of {top_city['market_attractiveness_score']:.1f}/100 and an EBITDA potential of Rs {top_city['ebitda_lakh']:.1f} lakh.",
        "",
        "## Strategy View",
        f"The {best_scenario['scenario']} scenario delivers the strongest total EBITDA of Rs {best_scenario['total_ebitda_lakh']:.1f} lakh while keeping payback within practical operating limits.",
        "",
        "## Top Prioritized Cities",
    ]

    for _, row in top_cities.iterrows():
        summary.append(
            f"- {row['city']}: Rank #{row['market_rank']}, EBITDA Rs {row['ebitda_lakh']:.1f} lakh, payback {row['payback_years']:.1f} years, ROI {row['roi_pct']:.1f}%"
        )

    summary.extend([
        "",
        "## Sensitivity Takeaways",
        "- Utilization has the highest impact on city-level profitability, since revenue scales directly with charging throughput.",
        "- Electricity cost becomes a key margin lever in lower-margin markets, particularly where pricing power is constrained.",
        "- Capex discipline is critical in early-stage rollouts; moderate capex reductions materially improve payback in lower-volume markets.",
        "",
        "## Conclusion",
        "A staged, city-prioritized rollout across high-scoring markets offers the best path to value creation while maintaining capital efficiency.",
    ])

    return "\n".join(summary) + "\n"


def save_outputs(city_data, rankings, financial_model, scenario_df, sensitivity_df):
    city_data.to_csv(OUTPUT_DIR / "city_market_data.csv", index=False)
    rankings.to_csv(OUTPUT_DIR / "city_rankings.csv", index=False)
    financial_model.to_csv(OUTPUT_DIR / "financial_model_results.csv", index=False)
    scenario_df.to_csv(OUTPUT_DIR / "scenario_comparison.csv", index=False)
    sensitivity_df.to_csv(OUTPUT_DIR / "sensitivity_analysis.csv", index=False)


def create_plot(financial_model):
    top_cities = financial_model.head(5)
    plt.figure(figsize=(10, 6))
    plt.bar(top_cities["city"], top_cities["roi_pct"], color="forestgreen")
    plt.title("Top 5 Cities by ROI Potential")
    plt.xlabel("City")
    plt.ylabel("ROI (%)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "roi_by_city.png", dpi=200)
    plt.close()


def main():
    city_data = generate_city_market_data()
    rankings = score_markets(city_data)
    financial_model = build_financial_model(rankings)
    scenarios = build_scenarios(financial_model)
    sensitivity_df = sensitivity_analysis(financial_model)

    save_outputs(city_data, rankings, financial_model, scenarios, sensitivity_df)
    executive_summary = create_executive_summary(rankings, financial_model, scenarios, sensitivity_df)
    (OUTPUT_DIR / "executive_summary.md").write_text(executive_summary, encoding="utf-8")
    create_plot(financial_model)

    print("\nGreen Energy Business Build Strategy complete\n")
    print("Top cities by market attractiveness:")
    print(rankings[["city", "market_attractiveness_score", "market_rank"]].to_string(index=False))
    print("\nScenario comparison:")
    print(scenarios.to_string(index=False))


if __name__ == "__main__":
    main()
