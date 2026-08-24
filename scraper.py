# Weather Around The World - Web Scraping
# Data source: WMO World Weather Information Service (WWIS)

from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import json
import time


cities = {
    "Los Angeles": 269,
    "New York City": 278,
    "London": 32,
    "Paris": 194,
    "Tokyo": 183,
    "Sydney": 300,
    "Dubai": 1190,
    "Singapore": 234,
    "Toronto": 264,
    "Buenos Aires": 294
}


driver = webdriver.Chrome()

results = []
seen_records = set()


for city_label, city_id in cities.items():

    url = f"https://worldweather.wmo.int/en/json/{city_id}_en.json"

    print(f"Getting weather data for {city_label}...")

    driver.get(url)

    body = driver.find_element(By.TAG_NAME, "body").text

    city_json = json.loads(body)

    city = city_json["city"]

    country = city["member"]["memName"]

    forecast = city.get("forecast", {})

    issue_date = forecast.get("issueDate", "")

    forecast_days = forecast.get("forecastDay", [])

    if not forecast_days:
        print(f"No forecast data available for {city_label}. Skipping...")
        continue

    for day in forecast_days:

        forecast_date = day.get("forecastDate", "")

        # Avoid duplicate city/date records
        record_key = (city_id, forecast_date)

        if record_key in seen_records:
            continue

        seen_records.add(record_key)


        weather_record = {
            "Country": country,
            "City": city["cityName"],
            "City_ID": city["cityId"],
            "Latitude": city["cityLatitude"],
            "Longitude": city["cityLongitude"],
            "Station": city["stationName"],
            "Issue_Date": issue_date,
            "Forecast_Date": forecast_date,
            "Weather": day.get("weather", ""),
            "Min_Temp_C": day.get("minTemp", ""),
            "Max_Temp_C": day.get("maxTemp", ""),
            "Min_Temp_F": day.get("minTempF", ""),
            "Max_Temp_F": day.get("maxTempF", ""),
            "Weather_Icon": day.get("weatherIcon", ""),
            "Source_URL": url
        }

        results.append(weather_record)


    # Small delay between requests
    time.sleep(1)


driver.quit()


weather_df = pd.DataFrame(results)

weather_df.to_csv(
    "data/raw_weather.csv",
    index=False,
    encoding="utf-8"
)


print()
print("Scraping completed.")
print("Rows collected:", len(weather_df))
print("Cities collected:", weather_df["City"].nunique())
print()
print(weather_df.head())