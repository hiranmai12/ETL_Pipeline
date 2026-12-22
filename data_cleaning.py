def clean_data(df, options):

    df = df.copy()

    stats = {
        "Duplicate Rows Removed": 0,
        "Blank Rows Removed": 0
    }

    # Trim spaces from text columns
    if options["trim_spaces"]:

        for col in df.columns:

            df[col] = df[col].apply(
                lambda x: x.strip()
                if isinstance(x, str) else x
            )

    # Convert text to title case
    if options["title_case"]:

        for col in df.columns:

            df[col] = df[col].apply(
                lambda x: x.title()
                if isinstance(x, str) else x
            )

    # Remove completely blank rows
    if options["remove_blank"]:

        before = len(df)

        df = df.dropna(how="all")

        stats["Blank Rows Removed"] = before - len(df)

    # Remove duplicate rows
    if options["remove_duplicates"]:

        before = len(df)

        df = df.drop_duplicates()

        stats["Duplicate Rows Removed"] = before - len(df)

    return df.reset_index(drop=True), stats