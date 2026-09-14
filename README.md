# Weather Around The World

This project is my second Code the Dream Python capstone project.

The project collects weather forecast data from cities around the world, cleans and prepares the data with pandas, stores the cleaned data in SQLite, and presents the results in an interactive Streamlit dashboard.

## Data Source

Weather data is collected from the World Meteorological Organization (WMO) World Weather Information Service (WWIS).

Source:

https://worldweather.wmo.int/

## Current Progress

The project now includes the complete data pipeline and dashboard stage:

- Selenium web scraping
- Raw CSV storage
- Pandas data cleaning and transformation
- SQLite database storage
- Interactive Plotly visualizations
- Streamlit dashboard with city and forecast-date filters

The dashboard reads the existing `clean_weather` table from `data/weather.db`. It does not rerun the live scraper when the dashboard starts.

## Dashboard Features

The Streamlit dashboard provides three interactive visualizations:

1. **Temperature Forecast by City** — maximum and minimum temperatures over forecast dates.
2. **Average Maximum Temperature by City** — compares selected cities over the selected date range.
3. **Weather Conditions** — shows how often each weather condition appears in the filtered forecasts.

The sidebar allows users to choose one or more cities and a forecast date range. All charts and summary metrics respond to those filters. The filtered data can also be expanded and reviewed in a table.

## Dataset

The committed dataset contains:

- 64 forecast records
- 10 cities
- 0 duplicate City/Date records
- 15 columns in the raw dataset
- 16 columns in the cleaned dataset

The SQLite database contains:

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

## Project Files

- `scraper.py` - Retrieves live weather data using Selenium.
- `clean_data.py` - Cleans and transforms the weather data using pandas.
- `database.py` - Loads the weather CSV files into SQLite tables.
- `dashboard_data.py` - Loads, filters, and prepares data and Plotly figures for the dashboard.
- `streamlit_app.py` - Main Streamlit dashboard application.
- `data/raw_weather.csv` - Original scraped weather data.
- `data/clean_weather.csv` - Cleaned weather data.
- `data/weather.db` - SQLite database containing the raw and cleaned tables.
- `cleaning_summary.txt` - Before and after cleaning summary.
- `requirements.txt` - Python dependencies needed to reproduce the project.

## Setup

Clone the repository and go to the project directory:

```bash
git clone https://github.com/afmobile49/weather-around-the-world.git
cd weather-around-the-world
```

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run the Data Pipeline

The repository already contains the committed dataset and SQLite database. The following commands are only needed when intentionally rebuilding the data pipeline.

Run the scraper:

```bash
python scraper.py
```

Clean the data:

```bash
python clean_data.py
```

Load the CSV data into SQLite:

```bash
python database.py
```

## How to Run the Dashboard

Start Streamlit from the repository root:

```bash
streamlit run streamlit_app.py
```

Streamlit will open the dashboard in your browser. Use the sidebar to select cities and forecast dates.

## Dashboard Screenshot

A screenshot of the final deployed dashboard will be added after the Streamlit Community Cloud deployment is verified.

## Deployment

The final app is intended to be deployed with Streamlit Community Cloud using:

- Repository: `afmobile49/weather-around-the-world`
- Branch: the branch containing the final dashboard code
- Main file path: `streamlit_app.py`

After deployment, the public Streamlit URL will be stored in `service_urls.txt` as required by the course assignment.

## Dashboard Screenshot

![Weather Around The World Streamlit Dashboard](images/dashboard.png)
