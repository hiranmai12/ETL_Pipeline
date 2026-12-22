import pandas as pd


def generate_quality_report(original_df, cleaned_df, stats):

    original_rows = len(original_df)
    cleaned_rows = len(cleaned_df)

    retention = (
        cleaned_rows / original_rows * 100
        if original_rows else 0
    )

    report = {

        "Original Rows": original_rows,

        "Cleaned Rows": cleaned_rows,

        "Total Rows Removed": original_rows - cleaned_rows,

        "Total Columns": len(cleaned_df.columns),

        "Duplicate Rows Removed":
            stats.get("Duplicate Rows Removed", 0),

        "Blank Rows Removed":
            stats.get("Blank Rows Removed", 0),

        "Missing Value Rows Removed":
            stats.get("Missing Value Rows Removed", 0),

        "Missing Values Filled":
            stats.get("Missing Values Filled", 0),

        "Missing Values Before":
            int(original_df.isna().sum().sum()),

        "Missing Values After":
            int(cleaned_df.isna().sum().sum()),

        "Data Retention":
            f"{retention:.2f}%"
    }

    return report


def export_quality_report(report, original_df, cleaned_df, path):

    summary = pd.DataFrame(
        report.items(),
        columns=["Metric", "Value"]
    )

    column_report = pd.DataFrame({

        "Column": original_df.columns,

        "Missing Before":
            original_df.isna().sum().values,

        "Missing After":
            cleaned_df.isna().sum()
            .reindex(original_df.columns).values

    })

    with pd.ExcelWriter(path, engine="openpyxl") as writer:

        summary.to_excel(
            writer,
            sheet_name="Quality Summary",
            index=False
        )

        column_report.to_excel(
            writer,
            sheet_name="Column Analysis",
            index=False
        )