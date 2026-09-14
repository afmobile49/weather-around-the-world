"""Streamlit dashboard for the Weather Around The World capstone project."""

from pathlib import Path

import streamlit as st

from dashboard_data import (
    build_city_comparison,
    build_temperature_trend,
    build_weather_conditions,
    filter_weather,
    load_weather_data,
)


DATABASE = Path(__file__).resolve().parent / "data" / "weather.db"

st.set_page_config(page_title="Weather Around The World", layout="wide")
st.title("Weather Around The World")
st.write(
    "Explore forecast temperatures and weather conditions from cities around the world. "
    "Select cities and a forecast date range in the sidebar to update every chart."
)

try:
    weather_df = load_weather_data(DATABASE)
except Exception as exc:
    st.error(f"The weather database could not be loaded: {exc}")
    st.stop()

cities = sorted(weather_df["City"].dropna().unique().tolist())
min_date = weather_df["Forecast_Date"].min().date()
max_date = weather_df["Forecast_Date"].max().date()

st.sidebar.header("Filter Options")
selected_cities = st.sidebar.multiselect(
    "Select cities",
    options=cities,
    default=cities,
)
selected_dates = st.sidebar.date_input(
    "Select forecast date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = end_date = selected_dates

if not selected_cities:
    st.warning("Select at least one city to display the dashboard.")
    st.stop()

filtered_df = filter_weather(weather_df, selected_cities, start_date, end_date)
if filtered_df.empty:
    st.warning("No forecasts match the current filters.")
    st.stop()

metric1, metric2, metric3 = st.columns(3)
metric1.metric("Forecast records", f"{len(filtered_df):,}")
metric2.metric("Cities selected", filtered_df["City"].nunique())
metric3.metric("Highest max temperature", f"{filtered_df['Max_Temp_C'].max():.0f} °C")

st.subheader("Temperature trends")
st.caption("Maximum and minimum forecast temperatures for each selected city over time.")
st.plotly_chart(build_temperature_trend(filtered_df), width="stretch")

st.subheader("City comparison")
st.caption("Average maximum temperature over the selected forecast window.")
st.plotly_chart(build_city_comparison(filtered_df), width="stretch")

st.subheader("Weather conditions")
st.caption("How often each weather condition appears in the selected forecasts.")
st.plotly_chart(build_weather_conditions(filtered_df), width="stretch")

with st.expander("View filtered weather data"):
    st.dataframe(
        filtered_df[
            [
                "Country",
                "City",
                "Forecast_Date",
                "Weather",
                "Min_Temp_C",
                "Max_Temp_C",
                "Temperature_Range_C",
            ]
        ],
        width="stretch",
        hide_index=True,
    )
