import pandas as pd
from data.api.weather_api import get_weather_data
from functions.models import weather_comment

#LOADING RAW DATA 
def create_hourly_df(data):
    """s
    Extract selected hourly forecast data every 2 hours for 3 days.
    """
    forecast_days = data['forecast']['forecastday']
    records = []

    for day in forecast_days:
        for hour in day['hour']:
            hour_dt = pd.to_datetime(hour['time'])
            if hour_dt.hour % 2 == 0:  # Every second hour
                records.append({
                    # fetching the data per every second hour
                    "time": hour['time'],
                    "temp_c": hour['temp_c'],
                    "wind_kph": hour['wind_kph'],
                    "wind_dir": hour['wind_dir'],
                    "snow_cm": hour.get('snow_cm', hour.get('snow_mm', 0) / 10),  # fallback
                    "cloud": hour['cloud'],
                    "will_it_rain": hour['will_it_rain'],
                    "chance_of_rain": hour['chance_of_rain'],
                    "will_it_snow": hour['will_it_snow'],
                    "chance_of_snow": hour['chance_of_snow'],
                    "vis_km": hour['vis_km'],
                    "snow_cm": hour['snow_cm'],
                    "precip_mm": hour['precip_mm'],
                })

    df = pd.DataFrame(records)
    df["time"] = pd.to_datetime(df["time"])
    return df

# CLEANING DATA 
def cleaned_data_frame(df):

    df = df.copy() 

    if "wind_kph" in df.columns:
        df["wind_m_s"] = (df["wind_kph"] * (1000 / 3600)).round(1)

    df["weather"] = df.apply(weather_comment, axis=1)
    #df["hourly"] = df["time"].dt.strftime("%H:%M")

    return df


def load_weather_df():
    """Fetch → parse → clean, and return one dataframe."""
    data = get_weather_data()
    df = create_hourly_df(data)
    df = cleaned_data_frame(df)
    return df

