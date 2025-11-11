import pandas as pd
from data.dataframe.weather_data import load_weather_df

today_date = pd.Timestamp.now().date()

df = load_weather_df()

def get_today_df(df):
    """
    Return a copy of rows for 'today' (or given date). 
    Respects timezone if 'time' is tz-aware.
    """
    today_date = pd.Timestamp.now().date()
    today_df = df[df['time'].dt.date == today_date]
    return today_df


today_df = get_today_df(df)              

print(today_df)

