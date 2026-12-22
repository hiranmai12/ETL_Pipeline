from sqlalchemy import create_engine, URL, text


def connect_database(host, port, database, username, password):

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=username,
        password=password,
        host=host,
        port=int(port),
        database=database
    )

    engine = create_engine(
        connection_url,
        connect_args={"connect_timeout": 5}
    )

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

    except Exception:
        engine.dispose()
        raise

    return engine


def load_to_database(df, engine, table_name, method="fail"):

    if df.empty:
        raise ValueError("No cleaned records available.")

    if not table_name.strip():
        raise ValueError("Enter a table name.")

    if method not in ["fail", "append", "replace"]:
        raise ValueError("Invalid loading method.")

    with engine.begin() as connection:

        df.to_sql(
            name=table_name.strip(),
            con=connection,
            if_exists=method,
            index=False
        )

    return len(df)