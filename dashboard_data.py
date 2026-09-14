"""Reusable data and chart helpers for the Weather Around The World dashboard."""

from pathlib import Path
import sqlite3
from typing import Iterable

import pandas as pd
import plotly.graph_objects as go


def load_weather_data(db_path: str | Path) -> pd.DataFrame:
    """Load the cleaned weather table from SQLite and normalize date columns."""
    with sqlite3.connect(Path(db_path)) as conn:
        df = pd.read_sql_query("SELECT * FROM clean_weather", conn)

    df["Forecast_Date"] = pd.to_datetime(df["Forecast_Date"], errors="coerce")
    if "Issue_Date" in df.columns:
        df["Issue_Date"] = pd.to_datetime(df["Issue_Date"], errors="coerce")
    return df


def filter_weather(
    df: pd.DataFrame,
    cities: Iterable[str],
    start_date,
    end_date,
) -> pd.DataFrame:
    """Return forecasts matching selected cities and an inclusive date range."""
    city_list = list(cities)
    start = pd.Timestamp(start_date)
    end = pd.Timestamp(end_date)

    mask = (
        df["City"].isin(city_list)
        & df["Forecast_Date"].between(start, end, inclusive="both")
    )
    return df.loc[mask].sort_values(["City", "Forecast_Date"]).copy()


def build_temperature_trend(df: pd.DataFrame) -> go.Figure:
    """Build max/min temperature trend lines for each selected city."""
    fig = go.Figure()
    for city in sorted(df["City"].dropna().unique()):
        city_df = df[df["City"] == city].sort_values("Forecast_Date")
        fig.add_trace(
            go.Scatter(
                x=city_df["Forecast_Date"],
                y=city_df["Max_Temp_C"],
                mode="lines+markers",
                name=f"{city}, Max_Temp_C",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=city_df["Forecast_Date"],
                y=city_df["Min_Temp_C"],
                mode="lines+markers",
                name=f"{city}, Min_Temp_C",
            )
        )

    fig.update_layout(
        title="Temperature Forecast by City",
        xaxis_title="Forecast Date",
        yaxis_title="Temperature (°C)",
        hovermode="x unified",
    )
    return fig


def build_city_comparison(df: pd.DataFrame) -> go.Figure:
    """Compare average maximum forecast temperature across selected cities."""
    summary = (
        df.groupby("City", as_index=False)["Max_Temp_C"]
        .mean()
        .sort_values("Max_Temp_C", ascending=False)
    )
    fig = go.Figure(
        data=[
            go.Bar(
                x=summary["City"],
                y=summary["Max_Temp_C"],
                hovertemplate="%{x}<br>Average max: %{y:.1f} °C<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        title="Average Maximum Temperature by City",
        xaxis_title="City",
        yaxis_title="Average Maximum Temperature (°C)",
    )
    return fig


def build_weather_conditions(df: pd.DataFrame) -> go.Figure:
    """Show the frequency of weather conditions after user filtering."""
    counts = df["Weather"].fillna("Unknown").value_counts().reset_index()
    counts.columns = ["Weather", "Count"]
    fig = go.Figure(
        data=[
            go.Bar(
                x=counts["Weather"],
                y=counts["Count"],
                hovertemplate="%{x}<br>Forecasts: %{y}<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        title="Weather Conditions in Selected Forecasts",
        xaxis_title="Weather Condition",
        yaxis_title="Number of Forecasts",
    )
    return fig
