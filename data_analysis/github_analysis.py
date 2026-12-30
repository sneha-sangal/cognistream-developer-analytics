"""
GitHub Events Exploratory Data Analysis
Dataset: GitHub_Events_Cleaned(2).csv (or any compatible cleaned GitHub events CSV)

Run:
    python github_analysis.py --input "GitHub_Events_Cleaned(2).csv"
    python github_analysis.py --input "path/to/file.csv" --output-dir "analysis_outputs/github"
"""

import argparse
from pathlib import Path
import pandas as pd


REQUIRED_COLUMNS = [
    "Event_ID", "Developer_ID", "Event_Type", "Repository",
    "Project_ID", "Timestamp", "Data_Source", "Data_Type"
]


def load_data(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Pass the correct file location using --input."
        )

    data = pd.read_csv(file_path)
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    data["Timestamp"] = pd.to_datetime(data["Timestamp"], errors="coerce")
    data["Date"] = data["Timestamp"].dt.date
    return data


def save_table(table: pd.DataFrame, output_dir: Path, filename: str) -> None:
    table.to_csv(output_dir / filename, index=True)


def run_analysis(data: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Event type distribution
    event_counts = data["Event_Type"].value_counts().rename("Event_Count").to_frame()
    event_counts["Percentage"] = event_counts["Event_Count"] / len(data) * 100
    save_table(event_counts, output_dir, "event_type_distribution.csv")

    # 2. Developer-wise activity
    developer_activity = (
        data.groupby("Developer_ID")
        .agg(
            Total_Events=("Event_ID", "count"),
            Active_Days=("Date", "nunique"),
            Repositories_Used=("Repository", "nunique"),
            Event_Types_Used=("Event_Type", "nunique"),
        )
        .sort_values("Total_Events", ascending=False)
    )
    save_table(developer_activity, output_dir, "developer_activity.csv")

    # 3. Repository-wise activity
    repository_activity = (
        data.groupby("Repository")
        .agg(
            Total_Events=("Event_ID", "count"),
            Developers=("Developer_ID", "nunique"),
            Event_Types=("Event_Type", "nunique"),
        )
        .sort_values("Total_Events", ascending=False)
    )
    repository_activity["Percentage"] = (
        repository_activity["Total_Events"] / len(data) * 100
    )
    save_table(repository_activity, output_dir, "repository_activity.csv")

    # 4. Daily activity trend
    valid_timestamp_data = data.dropna(subset=["Timestamp"])
    daily_activity = (
        valid_timestamp_data.groupby(valid_timestamp_data["Timestamp"].dt.date)
        .size()
        .rename("Total_Events")
        .to_frame()
    )
    daily_activity.index.name = "Date"
    save_table(daily_activity, output_dir, "daily_activity.csv")

    # 5. Time-based activity patterns
    # Hourly distribution helps identify when events are concentrated.
    hourly_activity = (
        valid_timestamp_data.groupby(valid_timestamp_data["Timestamp"].dt.hour)
        .size()
        .rename("Total_Events")
        .to_frame()
    )
    hourly_activity.index.name = "Hour"
    save_table(hourly_activity, output_dir, "hourly_activity.csv")

    # Weekday distribution is ordered Monday to Sunday for consistent charts.
    weekday_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]
    weekday_values = valid_timestamp_data["Timestamp"].dt.day_name()
    weekday_activity = weekday_values.value_counts().reindex(
        weekday_order, fill_value=0
    ).rename("Total_Events").to_frame()
    weekday_activity.index.name = "Weekday"
    save_table(weekday_activity, output_dir, "weekday_activity.csv")

    # 5. Repository x event type cross-tabulation
    repository_event = pd.crosstab(data["Repository"], data["Event_Type"])
    save_table(repository_event, output_dir, "repository_event_crosstab.csv")

    # 6. Developer x event type matrix for contribution-pattern comparisons
    developer_event = pd.crosstab(data["Developer_ID"], data["Event_Type"])
    save_table(developer_event, output_dir, "developer_event_crosstab.csv")

    # 7. Project x event type matrix for project-level activity mix
    project_event = pd.crosstab(data["Project_ID"], data["Event_Type"])
    save_table(project_event, output_dir, "project_event_crosstab.csv")

    # 8. Project-wise activity
    project_activity = (
        data.groupby("Project_ID")
        .agg(
            Total_Events=("Event_ID", "count"),
            Developers=("Developer_ID", "nunique"),
            Repositories=("Repository", "nunique"),
        )
        .sort_values("Total_Events", ascending=False)
    )
    save_table(project_activity, output_dir, "project_activity.csv")

    # 9. Descriptive statistics for developer event counts
    developer_counts = data.groupby("Developer_ID")["Event_ID"].count()
    developer_stats = developer_counts.describe().to_frame("Developer_Event_Count")
    developer_stats.to_csv(output_dir / "developer_activity_statistics.csv")

    # 10. Data quality checks
    quality = pd.DataFrame(
        {
            "Metric": [
                "Total rows",
                "Total columns",
                "Missing cells",
                "Duplicate rows",
                "Duplicate Event_ID values",
                "Invalid/missing timestamps",
                "Unique developers",
                "Unique repositories",
                "Unique projects",
                "Unique event types",
            ],
            "Value": [
                len(data),
                len(REQUIRED_COLUMNS),
                int(data[REQUIRED_COLUMNS].isna().sum().sum()),
                int(data.duplicated(subset=REQUIRED_COLUMNS).sum()),
                int(data["Event_ID"].duplicated().sum()),
                int(data["Timestamp"].isna().sum()),
                int(data["Developer_ID"].nunique()),
                int(data["Repository"].nunique()),
                int(data["Project_ID"].nunique()),
                int(data["Event_Type"].nunique()),
            ],
        }
    )
    quality.to_csv(output_dir / "data_quality_checks.csv", index=False)

    # 11. Dataset coverage and metadata
    valid_timestamps = data["Timestamp"].dropna()
    metadata = pd.DataFrame(
        {
            "Metric": [
                "Start timestamp",
                "End timestamp",
                "Data source values",
                "Data type values",
            ],
            "Value": [
                str(valid_timestamps.min()) if not valid_timestamps.empty else "N/A",
                str(valid_timestamps.max()) if not valid_timestamps.empty else "N/A",
                ", ".join(sorted(data["Data_Source"].dropna().astype(str).unique())),
                ", ".join(sorted(data["Data_Type"].dropna().astype(str).unique())),
            ],
        }
    )
    metadata.to_csv(output_dir / "dataset_coverage_metadata.csv", index=False)

    print(f"Analysis completed. Results saved in: {output_dir.resolve()}")
    print(f"Rows analysed: {len(data):,}")
    print(f"Unique developers: {data['Developer_ID'].nunique():,}")
    print(f"Unique repositories: {data['Repository'].nunique():,}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyse cleaned GitHub event data.")
    parser.add_argument(
        "--input",
        default="GitHub_Events_Cleaned(2).csv",
        help="Path to the cleaned GitHub events CSV file.",
    )
    parser.add_argument(
        "--output-dir",
        default="analysis_outputs/github",
        help="Directory where analysis CSV outputs will be saved.",
    )
    args = parser.parse_args()

    data = load_data(Path(args.input))
    run_analysis(data, Path(args.output_dir))


if __name__ == "__main__":
    main()
