# Weather Around The World - Data Cleaning
# Clean the raw WWIS weather data using pandas

import pandas as pd


# Load raw data
df = pd.read_csv("data/raw_weather.csv")


# -----------------------------
# BEFORE CLEANING
# -----------------------------

print("BEFORE CLEANING")
print("----------------")

print("Shape:", df.shape)

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nData types:")
print(df.dtypes)


before_rows = len(df)
before_duplicates = df.duplicated().sum()
before_missing_min_temp = df["Min_Temp_C"].isna().sum()


# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove leading/trailing spaces from text columns
text_columns = [
    "Country",
    "City",
    "Station",
    "Weather",
    "Source_URL"
]

for column in text_columns:
    df[column] = df[column].str.strip()


# Convert date columns to datetime
df["Issue_Date"] = pd.to_datetime(
    df["Issue_Date"],
    errors="coerce"
)

df["Forecast_Date"] = pd.to_datetime(
    df["Forecast_Date"],
    errors="coerce"
)


# Make sure temperature columns are numeric
temperature_columns = [
    "Min_Temp_C",
    "Max_Temp_C",
    "Min_Temp_F",
    "Max_Temp_F"
]

for column in temperature_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# Remove exact duplicate rows
df = df.drop_duplicates()


# Remove duplicate city/date forecasts if any appear
df = df.drop_duplicates(
    subset=["City_ID", "Forecast_Date"]
)


# Remove records missing essential information
df = df.dropna(
    subset=[
        "Country",
        "City",
        "Forecast_Date",
        "Weather",
        "Max_Temp_C"
    ]
)


# Add useful analysis column
df["Temperature_Range_C"] = (
    df["Max_Temp_C"] - df["Min_Temp_C"]
)


# Sort data for easier analysis
df = df.sort_values(
    by=["City", "Forecast_Date"]
)


# Reset row index
df = df.reset_index(drop=True)


# -----------------------------
# AFTER CLEANING
# -----------------------------

print("\n\nAFTER CLEANING")
print("----------------")

print("Shape:", df.shape)

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print(
    "\nDuplicate City/Date records:",
    df.duplicated(
        subset=["City_ID", "Forecast_Date"]
    ).sum()
)

print("\nData types:")
print(df.dtypes)


# -----------------------------
# SAVE CLEAN DATA
# -----------------------------

df.to_csv(
    "data/clean_weather.csv",
    index=False,
    encoding="utf-8"
)


# -----------------------------
# CLEANING SUMMARY
# -----------------------------

after_rows = len(df)

summary = f"""
Weather Around The World - Data Cleaning Summary

BEFORE CLEANING
Rows: {before_rows}
Duplicate rows: {before_duplicates}
Missing minimum temperatures: {before_missing_min_temp}

AFTER CLEANING
Rows: {after_rows}
Duplicate rows: {df.duplicated().sum()}
Duplicate City/Date records: {df.duplicated(subset=["City_ID", "Forecast_Date"]).sum()}
Missing minimum temperatures: {df["Min_Temp_C"].isna().sum()}

Cleaning actions:
- Removed leading and trailing whitespace from text columns.
- Converted date columns to datetime.
- Converted temperature columns to numeric values.
- Removed duplicate records.
- Removed records missing essential fields.
- Preserved missing minimum temperatures instead of inventing values.
- Added Temperature_Range_C for future analysis.
- Sorted records by city and forecast date.
"""


with open(
    "cleaning_summary.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(summary)


print("\nFiles created:")
print("data/clean_weather.csv")
print("cleaning_summary.txt")