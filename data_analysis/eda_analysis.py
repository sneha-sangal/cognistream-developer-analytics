"""
Initial exploratory data analysis for CogniStream cleaned datasets.

Run from the repository root:
    python data_analysis/eda_analysis.py

Expected input files in raw_data/:
    GitHub_Events_Cleaned.csv
    Jira_Issues_Cleaned.csv
    Slack_Messages_Cleaned.csv
    VSCode_Activity_Cleaned.csv

Outputs are written to analysis_outputs/. This script describes the supplied
synthetic test datasets; it does not measure real cognitive load or flow state.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw_data"
OUT = ROOT / "analysis_outputs"
OUT.mkdir(exist_ok=True)

FILES = {
    "github": "GitHub_Events_Cleaned.csv",
    "jira": "Jira_Issues_Cleaned.csv",
    "slack": "Slack_Messages_Cleaned.csv",
    "vscode": "VSCode_Activity_Cleaned.csv",
}


def load_dataset(name: str, filename: str) -> pd.DataFrame:
    path = RAW / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Place {filename} inside the repository's raw_data/ folder."
        )
    df = pd.read_csv(path)
    print(f"{name}: loaded {len(df):,} rows and {len(df.columns)} columns")
    return df


def dataset_quality(name: str, df: pd.DataFrame) -> dict:
    return {
        "Dataset": name,
        "Rows": len(df),
        "Columns": len(df.columns),
        "Unique_Developers": (
            df["Developer_ID"].nunique() if "Developer_ID" in df.columns else pd.NA
        ),
        "Missing_Cells": int(df.isna().sum().sum()),
        "Duplicate_Rows": int(df.duplicated().sum()),
        "Data_Sources": ", ".join(sorted(df["Data_Source"].dropna().astype(str).unique()))
        if "Data_Source" in df.columns else "Not available",
        "Data_Types": ", ".join(sorted(df["Data_Type"].dropna().astype(str).unique()))
        if "Data_Type" in df.columns else "Not available",
    }


def event_frequency(name: str, df: pd.DataFrame, event_col: str) -> pd.DataFrame:
    result = (
        df[event_col].fillna("Missing").value_counts(dropna=False)
        .rename_axis("Event_Type")
        .reset_index(name="Count")
    )
    result.insert(0, "Dataset", name)
    result["Percentage"] = (result["Count"] / max(len(df), 1) * 100).round(2)
    return result


def developer_activity(name: str, df: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
    work = df.copy()
    work[timestamp_col] = pd.to_datetime(work[timestamp_col], errors="coerce", utc=True)
    result = (
        work.groupby("Developer_ID", dropna=False)
        .agg(
            Activity_Records=("Developer_ID", "size"),
            First_Activity=(timestamp_col, "min"),
            Last_Activity=(timestamp_col, "max"),
            Active_Days=(timestamp_col, lambda s: s.dt.date.nunique()),
        )
        .reset_index()
    )
    result.insert(0, "Dataset", name)
    return result


def daily_activity(name: str, df: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
    work = df.copy()
    work[timestamp_col] = pd.to_datetime(work[timestamp_col], errors="coerce", utc=True)
    work = work.dropna(subset=[timestamp_col])
    result = (
        work.assign(Activity_Date=work[timestamp_col].dt.date)
        .groupby("Activity_Date")
        .size()
        .reset_index(name="Activity_Count")
    )
    result.insert(0, "Dataset", name)
    return result


def main() -> None:
    data = {name: load_dataset(name, filename) for name, filename in FILES.items()}

    quality = pd.DataFrame(
        [dataset_quality(name, df) for name, df in data.items()]
    )
    quality.to_csv(OUT / "dataset_quality_summary.csv", index=False)

    event_specs = {
        "github": ("Event_Type", "Timestamp"),
        "slack": ("Message_Type", "Timestamp"),
        "vscode": ("Event_Type", "Timestamp"),
    }
    frequencies = []
    developers = []
    daily = []

    for name, (event_col, timestamp_col) in event_specs.items():
        frequencies.append(event_frequency(name, data[name], event_col))
        developers.append(developer_activity(name, data[name], timestamp_col))
        daily.append(daily_activity(name, data[name], timestamp_col))

    jira = data["jira"].copy()
    jira["Created_Timestamp"] = pd.to_datetime(
        jira["Created_Timestamp"], errors="coerce", utc=True
    )
    jira_status = (
        jira.groupby(["Issue_Type", "Status"], dropna=False)
        .size()
        .reset_index(name="Issue_Count")
    )
    jira_status.to_csv(OUT / "jira_issue_type_status_summary.csv", index=False)

    pd.concat(frequencies, ignore_index=True).to_csv(
        OUT / "event_type_frequency.csv", index=False
    )
    pd.concat(developers, ignore_index=True).to_csv(
        OUT / "developer_activity_summary.csv", index=False
    )
    pd.concat(daily, ignore_index=True).to_csv(
        OUT / "daily_activity_summary.csv", index=False
    )

    if "Duration_Seconds" in data["vscode"].columns:
        session = (
            data["vscode"]
            .groupby(["Developer_ID", "Session_ID"], dropna=False)
            .agg(
                Event_Count=("Event_ID", "count"),
                Recorded_Duration_Seconds=("Duration_Seconds", "sum"),
                Distinct_Files=("File_Path", "nunique"),
                Context_Switch_Events=("Is_Context_Switch", "sum"),
            )
            .reset_index()
        )
        session.to_csv(OUT / "vscode_session_summary.csv", index=False)

    print("\nEDA complete. Summary CSV files saved in:", OUT)
    print("\nDataset quality overview:")
    print(quality.to_string(index=False))


if __name__ == "__main__":
    main()
