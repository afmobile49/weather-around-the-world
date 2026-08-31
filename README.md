# Weather Around The World

This project is my second Code the Dream Python capstone project.

The goal of the project is to collect weather forecast data from cities around the world, clean and prepare the data with pandas, store the data in SQLite, and later analyze and visualize the data.

## Data Source

Weather data is collected from the World Meteorological Organization (WMO) World Weather Information Service (WWIS).

Source:

https://worldweather.wmo.int/

## Current Progress

This week I completed the initial database portion of the project, building on the existing web scraping and data cleaning work.

The scraper:

- Uses Selenium to retrieve live weather data.
- Collects forecasts for 10 cities around the world.
- Extracts weather conditions, temperatures, forecast dates, locations, and source URLs.
- Prevents duplicate City/Date records.
- Saves the original scraped data to `data/raw_weather.csv`.

The cleaning script:

- Loads the raw weather CSV with pandas.
- Removes leading and trailing whitespace.
- Converts date columns to datetime values.
- Converts temperature fields to numeric values.
- Checks and removes duplicate records.
- Checks for missing essential fields.
- Preserves missing minimum temperatures rather than creating artificial values.
- Adds a `Temperature_Range_C` column.
- Sorts the data by city and forecast date.
- Saves the cleaned data to `data/clean_weather.csv`.

The database script:

- Loads both the raw and cleaned weather CSV files with pandas.
- Creates a SQLite database at `data/weather.db`.
- Stores the raw data in a `raw_weather` table.
- Stores the cleaned and transformed data in a `clean_weather` table.
- Replaces existing tables when the script is rerun to prevent duplicate data.
- Verifies the number of rows stored in each table.

## Dataset

The current dataset contains:

- 64 forecast records
- 10 cities
- 0 duplicate City/Date records
- 15 columns in the raw dataset
- 16 columns in the cleaned dataset

The SQLite database currently contains:

- 64 rows in `raw_weather`
- 64 rows in `clean_weather`

The cities currently included are:

- Los Angeles
- New York City
- London
- Paris
- Tokyo
- Sydney
- Dubai
- Singapore
- Toronto
- Buenos Aires

## Files

- `scraper.py` - Retrieves live weather data using Selenium.
- `clean_data.py` - Cleans and transforms the weather data using pandas.
- `database.py` - Loads the weather CSV files and stores them in SQLite tables.
- `data/raw_weather.csv` - Original scraped weather data.
- `data/clean_weather.csv` - Cleaned weather data.
- `data/weather.db` - SQLite database containing the raw and cleaned weather tables.
- `cleaning_summary.txt` - Before and after cleaning summary.

## How to Run

First, go to the project folder:

```bash
cd weather-around-the-world
```

Run the scraper:

```bash
python scraper.py
```

Then clean the data:

```bash
python clean_data.py
```

Then load the CSV data into SQLite:

```bash
python database.py
```

This creates `data/weather.db` with two tables:

- `raw_weather`
- `clean_weather`

## Future Work

Future stages of the capstone will include:

- Additional SQL queries and database analysis
- Interactive visualizations
- A Streamlit dashboard
