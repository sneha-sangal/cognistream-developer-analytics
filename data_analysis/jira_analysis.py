"""
Jira issue analysis for CogniStream.

Run from the repository root:
    python data_analysis/jira_analysis.py --input "Jira_Issues_Cleaned.csv"

Dependencies: pandas
"""

import argparse
from pathlib import Path
import pandas as pd

REQUIRED = {
    "Issue_ID", "Developer_ID", "Project_ID", "Issue_Type",
    "Priority", "Status", "Created_Timestamp", "Resolved_Timestamp"
}


def load_data(path):
    if not path.is_file():
        raise FileNotFoundError(
            f"Jira dataset not found: {path}. Pass its location with --input."
        )
    df = pd.read_csv(path)
    missing = REQUIRED.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required Jira columns: {sorted(missing)}")

    df["Created_Timestamp"] = pd.to_datetime(
        df["Created_Timestamp"], errors="coerce"
    )
    df["Resolved_Timestamp"] = pd.to_datetime(
        df["Resolved_Timestamp"], errors="coerce"
    )
    df["Resolution_Days"] = (
        df["Resolved_Timestamp"] - df["Created_Timestamp"]
    ).dt.total_seconds() / 86400
    return df


def distribution(df, column, output_dir, filename):
    counts = (
        df[column].fillna("Missing").value_counts(dropna=False)
        .rename_axis(column).reset_index(name="Issue_Count")
    )
    counts["Percentage"] = (counts["Issue_Count"] / len(df) * 100).round(2)
    counts.to_csv(output_dir / filename, index=False)


def analyse(df, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)

    # Overall issue composition
    for column in ["Status", "Issue_Type", "Priority", "Project_ID"]:
        distribution(
            df, column, output_dir,
            column.lower() + "_distribution.csv"
        )

    # Cross-tabulations for dashboard comparisons
    pd.crosstab(df["Issue_Type"], df["Status"]).to_csv(
        output_dir / "issue_type_by_status.csv"
    )
    pd.crosstab(df["Priority"], df["Status"]).to_csv(
        output_dir / "priority_by_status.csv"
    )
    pd.crosstab(df["Project_ID"], df["Status"]).to_csv(
        output_dir / "project_status_matrix.csv"
    )

    # Developer workload and status mix
    developer = (
        df.groupby("Developer_ID", dropna=False)
        .agg(
            Total_Issues=("Issue_ID", "count"),
            Projects_Involved=("Project_ID", "nunique"),
            Issue_Types=("Issue_Type", "nunique"),
            Resolved_Issues=("Resolved_Timestamp", "count"),
        )
        .sort_values("Total_Issues", ascending=False)
    )
    developer["Resolution_Rate_Percent"] = (
        developer["Resolved_Issues"] / developer["Total_Issues"] * 100
    ).round(2)
    developer.to_csv(output_dir / "developer_issue_summary.csv")

    # Resolution-time analysis; negative durations are flagged, not summarised.
    valid_resolution = df.loc[
        df["Resolution_Days"].notna() & (df["Resolution_Days"] >= 0)
    ].copy()
    resolution_summary = (
        valid_resolution.groupby(["Issue_Type", "Priority"], dropna=False)
        ["Resolution_Days"].agg(
            Issue_Count="count", Mean_Days="mean",
            Median_Days="median", Std_Days="std",
            Minimum_Days="min", Maximum_Days="max"
        ).reset_index()
    )
    resolution_summary.to_csv(
        output_dir / "resolution_time_by_type_priority.csv", index=False
    )
    valid_resolution[[
        "Issue_ID", "Developer_ID", "Project_ID", "Issue_Type",
        "Priority", "Resolution_Days"
    ]].to_csv(output_dir / "resolved_issue_durations.csv", index=False)

    # Monthly creation trend
    created = df.dropna(subset=["Created_Timestamp"]).copy()
    created["Created_Month"] = (
        created["Created_Timestamp"].dt.to_period("M").astype(str)
    )
    created.groupby("Created_Month").size().rename(
        "Issues_Created"
    ).reset_index().to_csv(
        output_dir / "monthly_issue_creation_trend.csv", index=False
    )

    # Data-quality checks
    quality = pd.DataFrame([
        ("Total rows", len(df)),
        ("Missing cells", int(df[list(REQUIRED)].isna().sum().sum())),
        ("Duplicate rows", int(df.duplicated().sum())),
        ("Duplicate Issue_ID values", int(df["Issue_ID"].duplicated().sum())),
        ("Invalid creation timestamps", int(df["Created_Timestamp"].isna().sum())),
        ("Missing resolution timestamps", int(df["Resolved_Timestamp"].isna().sum())),
        ("Negative resolution durations", int((df["Resolution_Days"] < 0).sum())),
        ("Unique developers", int(df["Developer_ID"].nunique())),
        ("Unique projects", int(df["Project_ID"].nunique())),
    ], columns=["Metric", "Value"])
    quality.to_csv(output_dir / "jira_data_quality_checks.csv", index=False)

    print(f"Jira analysis complete: {len(df):,} issues analysed.")
    print(f"Outputs saved to: {output_dir.resolve()}")


def main():
    parser = argparse.ArgumentParser(
        description="Analyse cleaned CogniStream Jira issue data."
    )
    parser.add_argument(
        "--input", default="Jira_Issues_Cleaned.csv",
        help="Path to the cleaned Jira CSV."
    )
    parser.add_argument(
        "--output-dir", default="analysis_outputs/jira",
        help="Directory for generated analysis tables."
    )
    args = parser.parse_args()
    data = load_data(Path(args.input))
    analyse(data, Path(args.output_dir))


if __name__ == "__main__":
    main()
