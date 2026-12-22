import pandas as pd


def validate_dataset(df, dataset_name):
    """
    Validate a dataset before generating visualizations.
    Check missing values, duplicate rows and dataset size.
    """

    print(f"\nDataset: {dataset_name}")
    print("-" * 40)

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    print("Missing Values:", missing_values)
    print("Duplicate Rows:", duplicate_rows)

    if missing_values == 0 and duplicate_rows == 0:
        print("Basic validation passed.")
    else:
        print("Dataset requires further inspection.")

    return {
        "records": len(df),
        "columns": len(df.columns),
        "missing_values": missing_values,
        "duplicate_rows": duplicate_rows
    }
