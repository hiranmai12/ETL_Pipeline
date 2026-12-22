import pandas as pd
from pandas.api.types import is_numeric_dtype


def handle_missing_values(df, column, method, custom_value=None):

    df = df.copy()

    if column not in df.columns:
        raise ValueError("Selected column does not exist.")

    before = int(df[column].isna().sum())
    original_rows = len(df)

    if method in ["Mean", "Median", "Zero"]:

        if not is_numeric_dtype(df[column]):
            raise ValueError(
                "Mean, Median and Zero require a numeric column."
            )

    if method == "Mean":

        value = df[column].mean()

        if pd.isna(value):
            raise ValueError("Cannot calculate mean for an empty column.")

        df[column] = df[column].fillna(value)

    elif method == "Median":

        value = df[column].median()

        if pd.isna(value):
            raise ValueError("Cannot calculate median for an empty column.")

        df[column] = df[column].fillna(value)

    elif method == "Mode":

        mode = df[column].mode()

        if mode.empty:
            raise ValueError("Cannot calculate mode.")

        df[column] = df[column].fillna(mode.iloc[0])

    elif method == "Zero":

        df[column] = df[column].fillna(0)

    elif method == "Custom":

        if custom_value is None or custom_value == "":
            raise ValueError("Enter a custom value.")

        if is_numeric_dtype(df[column]):
            custom_value = float(custom_value)

        df[column] = df[column].fillna(custom_value)

    elif method == "Remove Rows":

        df = df.dropna(subset=[column])

    elif method == "Forward Fill":

        df[column] = df[column].ffill()

    elif method == "Backward Fill":

        df[column] = df[column].bfill()

    else:
        raise ValueError("Invalid missing value method.")

    after = int(df[column].isna().sum())

    rows_removed = original_rows - len(df)

    values_filled = 0

    if method != "Remove Rows":
        values_filled = before - after

    return df.reset_index(drop=True), {
        "Missing Values Filled": values_filled,
        "Missing Value Rows Removed": rows_removed
    }