"""
Statistical analysis of cleaned GitHub event data for CogniStream.

This script complements github_analysis.py by adding:
- Chi-square test of independence between repository and event type
- Cramer's V effect size
- Standardised residuals to identify cells contributing to the association
- IQR-based flags for unusually high/low developer event counts

Run from the repository root:
    python data_analysis/github_statistical_tests.py --input "GitHub_Events_Cleaned(2).csv"

Dependencies:
    pandas, scipy
"""

import argparse
from pathlib import Path

import pandas as pd
from scipy.stats import chi2_contingency


REQUIRED_COLUMNS = {"Event_ID", "Developer_ID", "Event_Type", "Repository"}


def load_data(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(
            f"Could not find dataset: {path}. Use --input to provide the CSV path."
        )

    data = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    return data


def repository_event_test(data: pd.DataFrame, output_dir: Path) -> None:
    table = pd.crosstab(data["Repository"], data["Event_Type"])
    if table.shape[0] < 2 or table.shape[1] < 2:
        raise ValueError(
            "The repository/event-type cross-tabulation needs at least "
            "two repositories and two event types."
        )

    chi2, p_value, degrees_freedom, expected = chi2_contingency(
        table, correction=False
    )
    expected_table = pd.DataFrame(
        expected, index=table.index, columns=table.columns
    )
    residuals = (table - expected_table) / expected_table.pow(0.5)

    n = int(table.to_numpy().sum())
    dimension = min(table.shape[0] - 1, table.shape[1] - 1)
    cramers_v = (chi2 / (n * dimension)) ** 0.5 if n and dimension else float("nan")

    result = pd.DataFrame(
        [
            {
                "Test": "Pearson chi-square test of independence",
                "Chi_Square_Statistic": chi2,
                "Degrees_of_Freedom": degrees_freedom,
                "P_Value": p_value,
                "Cramers_V": cramers_v,
                "Observations": n,
                "Expected_Cells_Below_5": int((expected < 5).sum()),
                "Total_Cells": int(expected.size),
                "Interpretation_At_0_05": (
                    "Evidence of association" if p_value < 0.05
                    else "Insufficient evidence of association"
                ),
                "Caution": (
                    "The dataset is synthetic; statistical association does not "
                    "establish causation or real-world developer behaviour."
                ),
            }
        ]
    )
    result.to_csv(output_dir / "repository_event_chi_square.csv", index=False)
    table.to_csv(output_dir / "repository_event_observed_counts.csv")
    expected_table.to_csv(output_dir / "repository_event_expected_counts.csv")
    residuals.to_csv(output_dir / "repository_event_standardized_residuals.csv")


def developer_activity_outliers(data: pd.DataFrame, output_dir: Path) -> None:
    counts = (
        data.groupby("Developer_ID")
        .size()
        .rename("Total_Events")
        .reset_index()
        .sort_values("Total_Events", ascending=False)
    )

    q1 = counts["Total_Events"].quantile(0.25)
    q3 = counts["Total_Events"].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    counts["IQR_Lower_Bound"] = lower_bound
    counts["IQR_Upper_Bound"] = upper_bound
    counts["Activity_Flag"] = "Within IQR bounds"
    counts.loc[counts["Total_Events"] < lower_bound, "Activity_Flag"] = (
        "Below IQR lower bound"
    )
    counts.loc[counts["Total_Events"] > upper_bound, "Activity_Flag"] = (
        "Above IQR upper bound"
    )
    counts.to_csv(output_dir / "developer_activity_outliers.csv", index=False)

    summary = counts["Total_Events"].describe().to_frame(
        "Developer_Event_Count"
    )
    summary.loc["skewness", "Developer_Event_Count"] = (
        counts["Total_Events"].skew()
    )
    summary.to_csv(output_dir / "developer_activity_distribution_summary.csv")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run statistical tests on cleaned GitHub event data."
    )
    parser.add_argument(
        "--input",
        default="GitHub_Events_Cleaned(2).csv",
        help="Path to the cleaned GitHub events CSV file.",
    )
    parser.add_argument(
        "--output-dir",
        default="analysis_outputs/github_statistical_tests",
        help="Directory for generated statistical-analysis CSV files.",
    )
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    data = load_data(Path(args.input))
    repository_event_test(data, output_dir)
    developer_activity_outliers(data, output_dir)

    print("GitHub statistical analysis completed.")
    print(f"Rows analysed: {len(data):,}")
    print(f"Developers: {data['Developer_ID'].nunique():,}")
    print(f"Repositories: {data['Repository'].nunique():,}")
    print(f"Outputs saved to: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
