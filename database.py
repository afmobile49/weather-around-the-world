import sqlite3
import pandas as pd


RAW_CSV = "data/raw_weather.csv"
CLEAN_CSV = "data/clean_weather.csv"
DATABASE = "data/weather.db"


try:
    # Load both CSV files into Pandas DataFrames
    raw_df = pd.read_csv(RAW_CSV)
    clean_df = pd.read_csv(CLEAN_CSV)

    print(f"Raw data loaded: {len(raw_df)} rows")
    print(f"Clean data loaded: {len(clean_df)} rows")

    # Connect to the SQLite database
    with sqlite3.connect(DATABASE) as conn:

        # Store each CSV in a separate SQLite table
        raw_df.to_sql(
            "raw_weather",
            conn,
            if_exists="replace",
            index=False
        )

        clean_df.to_sql(
            "clean_weather",
            conn,
            if_exists="replace",
            index=False
        )

        print("\nData saved to SQLite successfully.")

        # Verify the data stored in each table
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM raw_weather")
        raw_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM clean_weather")
        clean_count = cursor.fetchone()[0]

        print(f"raw_weather table: {raw_count} rows")
        print(f"clean_weather table: {clean_count} rows")

except FileNotFoundError as e:
    print(f"File not found: {e}")

except sqlite3.Error as e:
    print(f"Database error: {e}")

except Exception as e:
    print(f"Error: {e}")
